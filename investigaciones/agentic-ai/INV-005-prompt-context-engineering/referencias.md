# INV-005 — Referencias y matriz de afirmaciones

**Fecha de consulta:** 2026-12-29 (America/Lima). Fuentes de investigación documental; no resultados propios. En trabajos consultados por resumen, falta revisión metodológica integral. No trasladar resultados entre tareas, modelos o versiones.

| ID | Fuente | Tipo / estado | Hallazgo y límites |
|---|---|---|---|
| R01 | [Anthropic, Effective context engineering for AI agents (29-sep-2025)](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) | Guía técnica de proveedor | Distingue diseño de instrucciones de curación iterativa de información; recomienda considerar herramientas y estado. No benchmark causal universal. |
| R02 | [Schulhoff et al., The Prompt Report (2024), arXiv:2406.06608](https://arxiv.org/abs/2406.06608) | Revisión consultada por preprint | Taxonomía de prompting; terminología fragmentada. No prueba de superioridad de una técnica en toda tarea. |
| R03 | [Mei et al., A Survey of Context Engineering for Large Language Models (2025), arXiv:2507.13334](https://arxiv.org/abs/2507.13334) | Revisión consultada por preprint | Recuperación/generación, procesamiento, gestión y arquitecturas de contexto. No mide directamente la sustitución del prompting. |
| R04 | [Liu et al., Lost in the Middle (TACL 2024)](https://aclanthology.org/2024.tacl-1.9/) | Publicación académica, DOI 10.1162/tacl_a_00638 | Sensibilidad a la ubicación de información en QA multidocumento y recuperación clave-valor. No implica igual degradación en LLM actuales ni en toda tarea. |
| R05 | [Jiang et al., LLMLingua (EMNLP 2023)](https://aclanthology.org/2023.emnlp-main.825/) | Publicación académica, DOI 10.18653/v1/2023.emnlp-main.825 | Compresión con evaluación en cuatro datasets; no asumir tasas de compresión o ausencia de pérdida universales. |
| R06 | [Khattab et al., DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines (ICLR 2024)](https://openreview.net/notes/edits/attachment?id=wU1R77dqOm&name=pdf) | Publicación de conferencia | Compilación de módulos y optimización respecto de una métrica. Distinguir optimizar un prompt de rediseñar pipeline completo. |
| R07 | [Agrawal et al., GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning (ICLR 2026)](https://openreview.net/pdf/e2625111ac0503603448f773ff09555ec880422f.pdf) ([preprint](https://arxiv.org/abs/2507.19457)) | Publicación de conferencia verificada | Reflexión sobre trayectorias y búsqueda de variantes de prompt; resultados contra baselines específicos. No generalizar comparaciones ni equiparar con self-improvement del modelo. |
| R08 | [Lumer et al., Reflective Prompt Optimization of a Deep-Research Agent (8-oct-2026), arXiv:2610.12601](https://arxiv.org/abs/2610.12601) | Preprint, resumen consultado | Utilidad de temas separados, múltiples semillas y análisis del evaluador para medir transferencia. No extrapolar mecanismo causal sin revisión completa. |
| R09 | [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (NeurIPS 2020)](https://proceedings.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html) | Publicación de conferencia | Integra memoria paramétrica y recuperación externa; demuestra resultados en tareas delimitadas, no equivale a todas las variantes RAG actuales. |
| R10 | [McMillan, Structured Context Engineering for File-Native Agentic Systems, arXiv:2602.05447v2 (12-feb-2026)](https://arxiv.org/abs/2602.05447v2) | Preprint v2, resumen/metadatos | 9.649 experimentos, 11 modelos y generación SQL como proxy; elección de formato y arquitectura dependiente del modelo. Falta evaluación metodológica completa. |
| R11 | [OpenAI API: Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering) | Documentación dinámica de proveedor | Estrategias de instrucciones y formato; no evidencia de un ganador universal. |
| R12 | [Anthropic, Effective harnesses for long-running agents (2025)](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) | Guía técnica de proveedor | Separar inicialización y sesiones de trabajo con artefactos de progreso; no demuestra continuidad perfecta ante cualquier truncamiento. |

Fuentes complementarias internas: [INV-003 y VersionRAG](../INV-003-ai-context-platforms/README.md), [INV-001 y topologías dinámicas](../INV-001-arquitecturas-agenticas-adaptativas/README.md), [INV-004 y autoridad efímera](../INV-004-ai-agent-identity/README.md).

## Afirmaciones editoriales admitidas

- «Prompt Engineering no ha desaparecido; sigue siendo investigado y optimizado. Context Engineering amplía el problema de ingeniería para incluir información y estado de inferencia». Síntesis sustentada por R01–R12, no ley universal.
- No toda la ventana debe llenarse: hay resultados sobre posición y compresión, bajo modelos y datasets específicos.
- La analogía «El mejor prompt no salva al peor contexto» expresa el límite de la evidencia ausente, no que todo error del modelo sea contextual.
- No usar cifras de R05, R07 o R10 como resultados propios ni generalizar beneficios. Si se citan estadísticas, fijar versión, denominador y comparador.
