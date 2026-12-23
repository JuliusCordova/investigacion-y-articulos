# El contexto también vence — borrador LinkedIn

**Investigación:** INV-003. **Corte:** 2026-12-23. **Estado:** BORRADOR REVISABLE, no publicado.  
**Material recibido:** Carrusel · El contexto también vence.pdf, 16 láminas, SHA-256 99234f65b304a35ec0212e4ecdd6c1ed6b0f122e810ecb7117986ace7465b138 (identificador de la copia revisada; PDF no adjuntado al repo). El caso es sintético.

## Post

Tu agente puede citar una regla con precisión y tomar la decisión equivocada.

15 de octubre: ocurre un siniestro.
1 de noviembre: cambia la regla de cobertura.

El agente encuentra la versión más reciente. La cita. Recomienda cubrir el siniestro.

Pero esa regla no aplicaba cuando ocurrió el evento. Además, faltaba el informe pericial.

El fallo no estuvo en encontrar el documento, sino en determinar si correspondía utilizarlo.

En un estudio de 100 preguntas sobre documentación versionada, RAG básico alcanzó 58% de aciertos, GraphRAG 64% y VersionRAG 90%. Es un resultado de ese experimento, no una garantía para otros dominios.

Aquí cobra sentido una de las tendencias de Gartner para 2027: las AI Context Platforms.

No basta con darle más documentos al agente. Necesita conocer:

→ Qué significa la información para el negocio.
→ Qué regla aplica y desde cuándo.
→ Qué evidencia le falta.
→ Cuándo debe abstenerse de decidir.

El contexto también vence. Y una decisión bien citada no necesariamente es una decisión correcta.

Si una regla cambia hoy, ¿quién se asegura de que todos tus agentes utilicen la versión que corresponde?

#AgenticAI #DataGovernance #ContextEngineering #EnterpriseArchitecture

## Primer comentario

Las fuentes y los límites del análisis:

• VersionRAG (Huwiler, Stockinger y Fürst, 2025), versión 1: resultados de 100 preguntas y 34 documentos técnicos. https://arxiv.org/abs/2510.08109v1
• VersionRAG v2 (27/11/2026): amplía la evaluación a software y legislación; los resultados de la primera versión no deben mezclarse con los de la segunda. https://arxiv.org/abs/2510.08109v2
• Stale-Document Poisoning (Ahmed, Galke Poech y Röttger, 2026), preprint sobre evidencia auténtica pero desactualizada. https://arxiv.org/abs/2609.31342v1
• Gartner, tendencias estratégicas para 2027: https://www.gartner.com/en/newsroom/press-releases/2026-10-20-gartner-identifies-the-top-strategic-technology-trends-for-2027

Investigación INV-003, propuesta de arquitectura, contratos de contexto y protocolo para comparar las alternativas: https://github.com/JuliusCordova/investigacion-y-articulos/blob/main/investigaciones/agentic-ai/INV-003-ai-context-platforms/README.md

El caso del siniestro es ficticio. Los resultados citados son de los estudios externos; mis pruebas experimentales todavía están pendientes.

## Nota editorial anterior a publicación

- Lámina 6: fijar enlace a la v1 de VersionRAG y conservar tres autores; la v2 tiene cinco autores, corpus ampliados y métricas distintas.
- Lámina 8: preferir “47–50 de 50 transiciones correctas” (Llama-70B y Qwen-72B, condiciones explícitas) y no generalizar.
- Lámina 13: sustituir Genie Ontology por Unity Ontology (antes Genie Ontology), GA; Ontology Manager GA desde 2026-12-16. Importación/exportación y modelado interactivo: distinguir anuncio/futuro de disponibilidad efectiva. AWS Context GA 2026-12-01, ontologías en preview.
- No afirmar que una regla superada no puede aplicarse históricamente: la versión válida a la fecha efectiva del hecho puede seguir siendo relevante. La vigencia de negocio difiere del TTL de una copia de contexto.
- No marcar como publicado hasta disponer del enlace real de LinkedIn.
