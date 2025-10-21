import faiss
import numpy as np
import pickle
from pathlib import Path
from typing import List, Tuple
from sentence_transformers import SentenceTransformer
from config.settings import VECTOR_STORE_PATH, DOCS_PATH, CHUNK_SIZE

class VectorStore:
    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.index = None
        self.chunks = []
        VECTOR_STORE_PATH.parent.mkdir(parents=True, exist_ok=True)
        
    def load_documents(self) -> List[str]:
        """Carga todos los archivos .txt de la carpeta docs"""
        chunks = []
        for txt_file in DOCS_PATH.glob("*.txt"):
            with open(txt_file, 'r', encoding='utf-8') as f:
                content = f.read()
                # Dividir en chunks simples por palabras
                words = content.split()
                for i in range(0, len(words), CHUNK_SIZE):
                    chunk = ' '.join(words[i:i+CHUNK_SIZE])
                    if chunk.strip():
                        chunks.append(chunk)
        return chunks
    
    def build_index(self):
        """Construye el índice FAISS con los documentos"""
        print("Cargando documentos...")
        self.chunks = self.load_documents()
        
        if not self.chunks:
            print("No se encontraron documentos en la carpeta docs/")
            return
        
        print(f"Generando embeddings para {len(self.chunks)} chunks...")
        embeddings = self.model.encode(self.chunks, show_progress_bar=True)
        
        # Crear índice FAISS
        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(np.array(embeddings).astype('float32'))
        
        # Guardar índice y chunks
        faiss.write_index(self.index, str(VECTOR_STORE_PATH / "index.faiss"))
        with open(VECTOR_STORE_PATH / "chunks.pkl", 'wb') as f:
            pickle.dump(self.chunks, f)
        
        print(f"Índice construido y guardado con {len(self.chunks)} chunks")
    
    def load_index(self):
        """Carga el índice FAISS existente"""
        index_path = VECTOR_STORE_PATH / "index.faiss"
        chunks_path = VECTOR_STORE_PATH / "chunks.pkl"
        
        if not index_path.exists() or not chunks_path.exists():
            raise FileNotFoundError("Índice no encontrado. Ejecuta build_index() primero.")
        
        self.index = faiss.read_index(str(index_path))
        with open(chunks_path, 'rb') as f:
            self.chunks = pickle.load(f)
        
        print(f"Índice cargado con {len(self.chunks)} chunks")
    
    def search(self, query: str, top_k: int = 4) -> List[str]:
        """Busca los chunks más relevantes para una query"""
        if self.index is None:
            self.load_index()
        
        query_embedding = self.model.encode([query])
        distances, indices = self.index.search(
            np.array(query_embedding).astype('float32'), 
            top_k
        )
        
        results = [self.chunks[i] for i in indices[0]]
        return results
