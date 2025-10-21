# Proyecto: Agente local para generación de Historias de Usuario (HU)

**Descripción breve**
Servicio backend **completamente local** que, dado un `topic`, genera una Historia de Usuario estructurada en JSON usando un agente (Strands Agents) y un LLM local (Ollama). El agente usa una carpeta de `.txt` como fuente de contexto.

## Tabla de contenido

1. Objetivo y alcance
2. Arquitectura y componentes
3. Flujo técnico y detalles de implementación
4. Plantilla de prompt y ejemplo de respuesta
5. Despliegue, pruebas y consideraciones

# 1. Objetivo y alcance

* Recibir un `topic` vía API REST y devolver un JSON con la HU: `{"quien":null,"que":null,"para_que":null,"criterios_aceptacion":[],"prioridad":"media","suposiciones":[],"hu_texto_natural":null}`.
* Todo debe correr **localmente**: modelos con Ollama, índice vectorial local, servidor backend.
* No hay interfaz UI; solo backend y ficheros locales (.txt).

# 2. Arquitectura y componentes

* **Backend API**: FastAPI (o Flask) que expone `/generar_hu` (POST) aceptando `{ "topic": "..." }`.
* **Indexador / Vector store**: FAISS o Chroma local. Preprocesar `.txt` en fragmentos y generar embeddings.
* **Recuperación (RAG)**: consulta semántica por `topic` para obtener los fragmentos relevantes.
* **Agente (Strands Agents)**: orquesta herramientas (búsqueda, resumen, formateo) y llama a Ollama para generar la HU.
* **Ollama**: instancia local del LLM que atiende peticiones para inferencia.
* **Validación y post‑procesado**: verifica la estructura JSON y aplica reglas (ej. prioridad por defecto).

# 3. Flujo técnico y detalles de implementación

1. **Indexación inicial**: leer carpeta `docs/*.txt`; limpiar, segmentar (p. ej. 500 token chunks), generar embeddings y guardar en FAISS.
2. **API** recibe `topic` → **RAG**: convertir topic a embedding → buscar top-k fragmentos (k=3..6) → concatenar resumen corto de fragmentos.
3. **Agent prompt**: pasar `topic` + `fragmentos` al agente. El agente usa `@tool` para obtener fragmentos (opcional) y llama a Ollama.
4. **Inferencia**: Ollama genera respuesta textual; el agente intenta producir el JSON solicitado.
5. **Validación**: el backend parsea el texto a JSON; si falla, pedir al agente reintentar con instrucciones de validación.
6. **Respuesta**: devolver JSON validado al cliente.

**Recomendaciones técnicas**

* Usar embeddings ligeros para indexación si el modelo principal es pesado.
* Mantener logs de prompts y respuestas para debugging.
* Limitar tokens enviados a Ollama; pasar solo contexto relevante.

# 4. Plantilla de prompt y ejemplo

**Prompt (plantilla):**

```
Eres un agente que genera una Historia de Usuario (HU) a partir de un TOPIC y fragmentos de contexto.
Contexto relevante:
{FRAGMENTOS}
Topic: {TOPIC}
Instrucciones:
- Responde **solo** con un objeto JSON exactamente con estas claves: quien, que, para_que, criterios_aceptacion, prioridad, suposiciones, hu_texto_natural.
- Si no hay datos para un campo, usa null o [] según corresponda.
- Prioridad por defecto: "media".
- criterios_aceptacion: 2-5 items si es posible.

Devuelve únicamente el JSON.
```

**Ejemplo de salida esperada:**

```
{"quien":"usuario administrador","que":"poder crear usuarios","para_que":"gestionar acceso al sistema","criterios_aceptacion":["Formulario con nombre y email","Validación de email","Asignar rol"],"prioridad":"alta","suposiciones":["El sistema ya tiene tabla de roles"],"hu_texto_natural":"Como administrador, quiero crear usuarios para gestionar el acceso al sistema."}
```

# 5. Despliegue, pruebas y consideraciones

* **Despliegue local**:

  * Instalar Ollama y el modelo elegido; ejecutar `ollama serve`.
  * Iniciar FAISS/Chroma y procesar `docs/*.txt`.
  * Iniciar backend (p. ej. `uvicorn app:app --reload`).
* **Pruebas**:

  * Pruebas unitarias de indexación y RAG.
  * Pruebas de integración: llamada a `/generar_hu` con varios topics y ver salida JSON.
* **Consideraciones**:

  * Control de versiones de documentos: reindexar cuando haya cambios.
  * Configurar temperatura baja para más respuestas deterministas.
  * Manejar errores del LLM: reintentos limitados, fallback que devuelva campos mínimos.
  * Privacidad: todo queda local, controlar permisos de filesystem.

# NOTA IMPORTANTE:
- En el sistema actualmente esa instalado ollama en su version phi3:mini
- Debes utilizar venv para que todo lo que se descargue este en el entorno virtual y no en el sistema en general
- Ordernar los archivos generados en folders correspondientes
- Trata de hacer la api y el agente lo mas sencillo a nivel de codigo posible, evitar instalar dependencias innecesarias