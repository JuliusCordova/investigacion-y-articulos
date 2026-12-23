# El grafo solo no alcanza — post de video LinkedIn

**INV-003 · 2026-12-23 · BORRADOR REVISABLE (no publicado).**

**Material:** video recibido `el-grafo-solo-no-alcanza-voz-julio.mp4` (141,37 s); revisión visual de fotogramas y subtítulos. Casos ficticios. No se adjuntó el video al repositorio.

## Post

El grafo conoce las relaciones. ¿Pero sabe qué regla estaba vigente cuando ocurrió el hecho?

Imagina un agente que revisa un siniestro y encuentra la regla de cobertura más reciente. La cita correctamente y recomienda una decisión que no corresponde.

El problema no era encontrar información. Era recuperar la información válida para ese momento.

GraphRAG ayuda a entender cómo se conecta el conocimiento. Pero las relaciones, por sí solas, no resuelven la vigencia de las reglas.

En un estudio sobre documentación versionada, GraphRAG pasó del 58 % de aciertos del RAG básico al 64 %. Con VersionRAG, el resultado llegó al 90 %. No es una garantía universal, pero sí una señal interesante.

Aquí es donde las AI Context Platforms cobran sentido: significado, vigencia, autoridad y evidencia del contexto empresarial.

En el video explico por qué el grafo solo no alcanza y qué cambia cuando incorporamos versiones a nuestra arquitectura.

Si mañana cambia una política de tu empresa, ¿cómo sabrán tus agentes qué versión deben aplicar?

#GraphRAG #AgenticAI #ContextEngineering #DataGovernance

## Fuente para el primer comentario

VersionRAG v1 (Huwiler, Stockinger y Fürst, 2025), 100 preguntas sobre 34 documentos técnicos versionados. Los porcentajes corresponden a ese experimento externo; no son pruebas propias ni resultados generalizables. https://arxiv.org/abs/2510.08109v1

Investigación y protocolo: https://github.com/JuliusCordova/investigacion-y-articulos/blob/main/investigaciones/agentic-ai/INV-003-ai-context-platforms/README.md

**Nota editorial:** GraphRAG puede incorporar temporalidad y versiones; la distinción es entre un grafo sin modelado temporal suficiente y recuperación consciente de versiones, no una incompatibilidad entre ambos enfoques. La versión aplicable depende de la regla de negocio y la fecha efectiva, no siempre de la fecha más reciente. Las pruebas propias siguen pendientes.
