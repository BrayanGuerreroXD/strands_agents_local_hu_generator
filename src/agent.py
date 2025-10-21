import json
from strands import Agent
from strands.models.ollama import OllamaModel
from typing import List, Callable
from config.settings import OLLAMA_HOST, OLLAMA_MODEL

class HUAgent:
    def __init__(self, context_retriever: Callable = None):
        """
        Agente agnóstico al modelo LLM siguiendo prácticas de Strands Agents.
        
        Args:
            context_retriever: Función para obtener contexto (RAG)
        """
        self.context_retriever = context_retriever
        
        # Crear modelo Ollama explícitamente (arquitectura agnóstica)
        ollama_model = OllamaModel(
            model_id=OLLAMA_MODEL,
            host=OLLAMA_HOST
        )
        
        # Crear agente con el modelo Ollama
        # Esto hace al agente agnóstico: puedes cambiar el modelo fácilmente
        self.agent = Agent(
            name="HU Generator",
            model=ollama_model
        )
    
    def generate_hu(self, topic: str, context_fragments: List[str] = None) -> dict:
        """
        Genera una HU usando el agente agnóstico al LLM.
        
        Args:
            topic: El tema o funcionalidad deseada
            context_fragments: Fragmentos de contexto del RAG
            
        Returns:
            Historia de Usuario en formato dict
        """
        try:
            # Preparar contexto del RAG
            if context_fragments and len(context_fragments) > 0:
                context_text = "\n\n".join([
                    f"Fragmento {i+1}:\n{frag[:400]}" 
                    for i, frag in enumerate(context_fragments[:4])
                ])
            else:
                context_text = "No hay contexto disponible en la documentación."
            
            # Definir el schema de salida para structured_output
            # Según la documentación de Strands Agents
            from pydantic import BaseModel, Field
            
            class HistoriaUsuario(BaseModel):
                quien: str = Field(description="Rol específico del usuario (ej: administrador del sistema)")
                que: str = Field(description="Descripción clara de la funcionalidad a implementar")
                para_que: str = Field(description="Beneficio u objetivo que se busca alcanzar")
                criterios_aceptacion: List[str] = Field(description="Lista de 3-5 criterios específicos y verificables")
                prioridad: str = Field(description="Prioridad: alta, media o baja")
                suposiciones: List[str] = Field(description="Lista de suposiciones o precondiciones")
                hu_texto_natural: str = Field(description="Historia en formato: Como [quien], quiero [que] para [para_que]")
            
            # Prompt estructurado con contexto
            prompt = f"""Eres un experto en generar Historias de Usuario para proyectos de software.

CONTEXTO DE LA DOCUMENTACIÓN:
{context_text}

TOPIC: {topic}

INSTRUCCIONES:
Genera una Historia de Usuario completa y detallada basándote en el contexto proporcionado.

REGLAS:
1. Usa el contexto de la documentación para hacer la HU más específica y relevante
2. Genera entre 3-5 criterios de aceptación concretos y verificables
3. La prioridad debe ser "alta", "media" o "baja" (usa "media" si no estás seguro)
4. Agrega suposiciones relevantes basadas en el contexto técnico
5. La hu_texto_natural debe seguir el formato: "Como [quien], quiero [que] para [para_que]"
6. Sé específico y usa terminología del contexto proporcionado

Genera la Historia de Usuario ahora."""

            # Usar structured_output de Strands Agents
            # Este método maneja la comunicación con el LLM de forma agnóstica
            response = self.agent.structured_output(
                prompt=prompt,
                output_model=HistoriaUsuario
            )
            
            # Convertir Pydantic model a dict
            hu_dict = response.model_dump()
            
            print(f"[DEBUG] HU generada con éxito: {hu_dict.get('quien', 'N/A')}")
            
            # Validar y completar
            return self._validate_and_complete_hu(hu_dict)
            
        except Exception as e:
            print(f"[ERROR] Error generando HU con Strands Agent: {e}")
            import traceback
            traceback.print_exc()
            return self._default_hu(topic)
    
    def _validate_and_complete_hu(self, hu_data: dict) -> dict:
        """Valida y completa campos faltantes en la HU"""
        template = {
            "quien": None,
            "que": None,
            "para_que": None,
            "criterios_aceptacion": [],
            "prioridad": "media",
            "suposiciones": [],
            "hu_texto_natural": None
        }
        
        # Combinar con valores recibidos
        for key in template.keys():
            if key in hu_data:
                template[key] = hu_data[key]
        
        # Validar prioridad
        if template["prioridad"] not in ["alta", "media", "baja"]:
            template["prioridad"] = "media"
        
        return template
    
    def _default_hu(self, topic: str) -> dict:
        """Retorna una HU por defecto en caso de error"""
        return {
            "quien": None,
            "que": topic,
            "para_que": None,
            "criterios_aceptacion": [],
            "prioridad": "media",
            "suposiciones": [],
            "hu_texto_natural": f"Como usuario, quiero {topic} para mejorar el sistema."
        }
