from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from src.vector_store import VectorStore
from src.agent import HUAgent
from config.settings import TOP_K

app = FastAPI(title="HU Generator API", version="1.0.0")

# Inicializar componentes
vector_store = VectorStore()

# Cargar índice al iniciar
try:
    vector_store.load_index()
    print("✓ Índice vectorial cargado correctamente")
except FileNotFoundError:
    print("⚠ Índice no encontrado. Ejecuta el script de indexación primero.")

# Inicializar agente con función de recuperación de contexto
hu_agent = HUAgent(context_retriever=lambda query: vector_store.search(query, top_k=TOP_K))

class TopicRequest(BaseModel):
    topic: str

class HUResponse(BaseModel):
    quien: Optional[str] = None
    que: Optional[str] = None
    para_que: Optional[str] = None
    criterios_aceptacion: List[str] = []
    prioridad: str = "media"
    suposiciones: List[str] = []
    hu_texto_natural: Optional[str] = None

@app.get("/")
def root():
    return {
        "message": "HU Generator API",
        "version": "1.0.0",
        "endpoints": {
            "POST /generar_hu": "Genera una Historia de Usuario a partir de un topic"
        }
    }

@app.get("/health")
def health_check():
    """Verifica el estado del servicio"""
    status = {
        "api": "ok",
        "vector_store": "ok" if vector_store.index is not None else "not_loaded",
        "agent": "ok"
    }
    
    return status

@app.post("/generar_hu", response_model=HUResponse)
def generar_hu(request: TopicRequest):
    """
    Genera una Historia de Usuario a partir de un topic.
    
    Args:
        topic: El tema o descripción de la funcionalidad deseada
    
    Returns:
        HUResponse: Historia de Usuario estructurada en JSON
    """
    try:
        # Verificar que el índice esté cargado
        if vector_store.index is None:
            raise HTTPException(
                status_code=503,
                detail="Vector store no inicializado. Ejecuta la indexación primero."
            )
        
        # Buscar fragmentos relevantes
        context_fragments = vector_store.search(request.topic, top_k=TOP_K)
        
        # Generar HU con el agente (agnóstico al LLM)
        hu_data = hu_agent.generate_hu(request.topic, context_fragments)
        
        return HUResponse(**hu_data)
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error generando HU: {str(e)}"
        )

if __name__ == "__main__":
    import uvicorn
    from config.settings import API_HOST, API_PORT
    
    uvicorn.run(app, host=API_HOST, port=API_PORT)
