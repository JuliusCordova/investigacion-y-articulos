# Hoja de ruta de investigación

Corte 2026-12-22. Prioridades iniciales propuestas, no compromisos de calendario ni avances inventados.

| Prioridad | ID | Actividad | Estado | Condición de salida |
|---|---|---|---|---|
| P0 | INV-001 | Estado del arte inicial | Registrado | Afirmaciones y referencias trazables |
| P0 | INV-001 | Protocolo y estructura de evidencias | Propuesto | Revisión, versión congelada y criterios fijados |
| P1 | INV-001 | Revisar papers a texto completo, metodología y limitaciones | Pendiente | Matriz comparativa y notas por fuente |
| P1 | INV-001 | Definir contratos, policy gate y ciclo de vida | Pendiente | Especificación y tests negativos |
| P1 | INV-001 | Harness sintético, escenarios y evaluador | Pendiente | Dataset versionado y validación determinista |
| P2 | INV-001 | Comparar patrones A–F | Pendiente | Ejecuciones reproducibles, costos aprobados y evidencias |
| P2 | INV-001 | Síntesis y artículo técnico/ejecutivo | Pendiente | Texto revisado, fuentes y distinción entre resultados e hipótesis |
| P0 | INV-002 | Benchmark documental SDLC agéntico frente a Kiro | Registrado | Matriz, fuentes y límites trazables |
| P1 | INV-002 | Congelar protocolo, dataset sintético y rúbrica | Pendiente | Casos, modelos, entorno y presupuesto aprobados |
| P2 | INV-002 | Ejecutar piloto comparativo | Pendiente | Corridas, costos y resultados sanitizados; sin bypass de gates críticos |
| P2 | INV-002 | Síntesis y artículo de Agentic SDLC | Pendiente | Resultados revisados y distinción entre observaciones e hipótesis |
| P0 | INV-003 | Estado del arte de AI Context Platforms | Registrado | Definiciones, señales de mercado y fuentes trazables |
| P1 | INV-003 | Diseñar ontología mínima, context contract y corpus sintético | Pendiente | Artefactos versionados, pruebas de acceso/vigencia y criterios |
| P2 | INV-003 | Comparar RAG, GraphRAG y plataforma de contexto | Pendiente | Presupuesto aprobado, corridas reproducibles y medición |
| P1 | INV-003 | Revisar vigencia temporal y evidencias VersionRAG / Stale-Document Poisoning | Documentado; revisión integral pendiente | Fijar versiones, comprobar tablas del segundo preprint y explicitar límites |
| P1 | INV-003 | Microbenchmark de 20 preguntas de vigencia, conflicto, evidencia y permisos | Protocolo propuesto | Dataset sintético, gold labels y gates congelados; sin ejecución |
| P2 | INV-003 | Post «El contexto también vence» | Borrador en revisión | Corrección del carrusel y enlace real antes de marcar publicado |
| P2 | INV-003 | Post del video «El grafo solo no alcanza» | Borrador en revisión | Validación editorial y enlace real de publicación |
| P2 | INV-003 | Artículo sobre contexto como activo empresarial | Pendiente | Evidencia y propuesta diferenciadas |
| P1 | INV-003A | Comparativa Prompt vs Context Engineering (antecedente de INV-005) | Transferida a INV-005 el 2026-12-29; antecedente conservado | Seguimiento experimental y editorial bajo INV-005 |
| P0 | INV-004 | Estado del arte de AI Agent Identity, señales y arquitectura conceptual | Registrado | Fuentes, alcance, madurez y límites trazables |
| P1 | INV-004 | Modelo de amenaza, contrato y ciclo de identidad efímera | Documentado (v0.2) | Invariantes, boundaries de confianza, autorización y retiro verificable |
| P1 | INV-004 | Microbenchmark local A0/A/B/C (24 fixtures, 288 corridas) | Ejecutado en modelo simulado | Evidencia de efectos y cierre simulado; sin certificación de identidad |
| P1 | INV-004 | Aislamiento real de procesos de laboratorio, pruebas de posesión con bibliotecas mantenidas y revocación activa | Pendiente | Protocolo preregistrado, fronteras y evidencia independiente de efectos |
| P2 | INV-004 | Evaluación de interoperabilidad, SPIFFE, OAuth y plataformas cloud | Pendiente | Entorno y gasto aprobados; evidencias comparables y límites |
| P2 | INV-004 | Artículo «Tu agente tiene contrato, pero ¿tiene identidad?» | Pendiente | Revisión técnica, resultados externos y propios claramente separados |
| P2 | INV-004 | Post «El agente se apagó. Su acceso, no.» | Borrador en revisión | Validación final del carrusel y enlace real de publicación |
| P2 | INV-004 | Post del video «La segunda pregunta» | Borrador en revisión | Validación editorial y enlace real de publicación |
| P0 | INV-005 | Estado del arte y delimitación Prompt Engineering / Context Engineering | Registrado | [Investigación](../investigaciones/agentic-ai/INV-005-prompt-context-engineering/README.md) y referencias trazables |
| P0 | INV-005 | [Caso bancario aplicado: investigación de reclamos por cargos de tarjeta](../investigaciones/agentic-ai/INV-005-prompt-context-engineering/caso-bancario-reclamos-tarjeta.md) y 24 escenarios candidatos | Documentado; no ejecutado | Caso sintético, límites, datos y política ficticia, protocolo v0.2 |
| P0 | INV-005 | Microdemostración offline de suficiencia del contexto ([evidencia](../experimentos/INV-005/evidencias/INV005-MICRO-20261229-001/README.md)) | Ejecutada; 9/9 controles; 0 llamadas LLM | No mide desempeño de prompts/modelos ni sustituye benchmark |
| P0 | INV-005 | [Sensibilidad léxica y de límite de documentos](../experimentos/INV-005/evidencias/INV005-SENS-20261229-001/README.md) | Ejecutada: 7 configuraciones, 4/4 controles, 0 llamadas LLM | Negativos y script registrados; revisión exploratoria, no benchmark LLM |
| P1 | INV-005 | Construir corpus bancario sintético, gold labels y compiler de contexto; congelar protocolo | Pendiente | Fixtures y controles deterministas versionados, sin LLM pagado ni acceso bancario real |
| P1 | INV-005 | Benchmark factorial 2 × 2 bancario (24 tareas × 4 variantes × 3 repeticiones; 288 solicitudes propuestas por modelo) | Propuesto; sin ejecución | Presupuesto y modelo aprobados, inputs versionados, resultados y límites registrados |
| P2 | INV-005 | Evaluar extensiones de memoria, compresión, optimización de prompts y contextos en agentes dinámicos | Pendiente | Diseño separado, controles y evidencia reproducible |
| P2 | INV-005 | [Post «El prompt estaba bien. Los cargos no llegaron»](../articulos/INV-005-el-prompt-estaba-bien/post-linkedin.md) | Borrador en revisión | Corregir lámina 8, precisar condiciones de fuentes, verificar unidad McMillan y enlace real |
| P2 | INV-005 | Artículo: «El mejor prompt no salva al peor contexto» | Pendiente | Conclusiones revisadas, sin confundir hipótesis con resultados |
| P0 | INV-006 | [Estado del arte GPU-native, CORNDEX/SQream y candidatos](../investigaciones/agentic-ai/INV-006-gpu-native-agentic-data-platforms/README.md) | Registrado; revisión de madurez pendiente | Fuentes públicas, hipótesis y límites; aclarar continuidad, SILK y benchmark |
| P0 | INV-006 | [Caso bancario sintético](../investigaciones/agentic-ai/INV-006-gpu-native-agentic-data-platforms/caso-bancario-fraude.md) y [protocolo v0.1](../experimentos/INV-006/protocolo.md) | Propuesto; no ejecutado | Diseño y criterios revisados, versiones y fixture congelados |
| P1 | INV-006 | Generador, oráculo y baseline CPU offline | Pendiente | Datos sintéticos, consultas y evidencia reproducible; sin servicios pagados |
| P1 | INV-006 | Comparar GPU desacoplado vs integrado (RAPIDS y candidato comercial) | Pendiente | Hardware y licencia autorizados, equivalencia, medición de transferencia y tiempo, exactitud, pruebas de gobierno |
| P2 | INV-006 | Evaluar SILK heterogéneo y TCO; artículo técnico | Pendiente | Acceso aprobado, protocolo separado, evidencia y limitaciones revisadas |

## Radar de innovación y tendencias

- [Radar 2027 — corte 2026-12-22](radar-2027-2026-12-22.md): RSI y gobierno de mejoras, AI Context Platforms, AI Agent Identity, Disposable Applications, World Models y modelos cuantitativos. Ideas candidatas y fuentes; sin experimentos ejecutados.

## Líneas futuras (ideas, sin ID definitivo)
Skills y composición del contexto (extensión potencial de INV-005); Agent Contracts y PROXI; Agentic TRiSM; Agentic FinOps; data products para agentes; interoperabilidad MCP/A2A.

No realizar pruebas con datos de clientes o infraestructura pagada sin aprobación explícita para esa ejecución.
