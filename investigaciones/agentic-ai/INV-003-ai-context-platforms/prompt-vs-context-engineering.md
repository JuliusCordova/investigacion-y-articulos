# INV-003A — Prompt Engineering y Context Engineering: ¿sustitución o complementariedad?

**Corte:** 2026-12-29 (America/Lima). **Estado:** investigación documental y protocolo comparativo propuesto; sin ejecución. Subestudio de INV-003 (no nueva INV independiente).  
**Antecedente editorial propio:** «Prompt Engineering fue el inicio. Context Engineering puede definir quién escala la IA de verdad», 4-sep-2026. La investigación INV-003 de diciembre ya distingue ambas disciplinas; faltaba una comparación dedicada y un diseño que aislara variables.

## Pregunta y tesis
¿En qué condiciones mejorar las instrucciones aumenta la calidad, cuándo la fuente de mejora es el contexto disponible y cuándo ambos factores interactúan?

La escritura y evaluación de instrucciones sigue siendo necesaria. Context engineering añade selección, composición, mantenimiento y evaluación del estado informativo que recibe el modelo en cada llamada. La distinción de trabajo no es un consenso taxonómico absoluto: una plantilla de prompt puede incluir evidencia, ejemplos o recuperación; una estrategia de context engineering puede ajustar instrucciones. Proponemos separar operacionalmente los factores **I** (instrucciones y ejemplos de comportamiento) y **C** (ensamblado de evidencia y estado de tarea) para medir su contribución, sin afirmar que son independientes por definición.

| Dimensión | Prompt Engineering (I) | Context Engineering (C) |
|---|---|---|
| Pregunta | ¿Cómo debe responder o proceder? | ¿Qué debe conocer en esta llamada? |
| Diseño | Objetivo, instrucciones, ejemplos, formato, criterios de abstención | Datos, semántica, evidencia, recuperación, herramientas, memoria, estado y presupuesto |
| Evolución | Versionado de prompts, evaluación y ajustes por fallos | Ensamblado por necesidad, actualización, invalidación, selección y compactación |
| Fallo típico | Ambigüedad, salida incorrecta, criterio no definido | Ausencia, información obsoleta o contradictoria, ruido, pérdida de estado |
| Evidencia | Pruebas de comportamiento y conformidad de salida | Cobertura de evidencia, relevancia, vigencia, procedencia, tokens, latencia |
| Límite | No garantiza conocimiento correcto ni autorización | No garantiza comprensión, buen razonamiento ni autorización de acciones |

No sustituir data products ni el modelo semántico por un prompt largo. No considerar un RAG bien diseñado como simple prompt-only. AI Context Platforms suministran productos de contexto y controles reutilizables; context engineering es la práctica de diseñar la entrada y su evolución durante ejecución. Un harness coordina el runtime; PROXI verifica permisos y autoridad fuera del modelo. Especificar una política en texto no equivale a aplicarla en el recurso.

## Caso de negocio sintético
Solicitud: recomendar cobertura de siniestro S-1001 ocurrido el 15-oct. Una regla se modifica el 1-nov. El peritaje falta. 

- **I:** instrucción clara: evaluar la fecha del evento, distinguir hechos de recomendaciones, citar versiones, abstenerse de una decisión definitiva sin evidencia.
- **C:** recuperar póliza vigente, regla válida al 15-oct, estado pericial, fuente autorizada, fechas y conflicto; excluir reglas posteriores no aplicables.
- **I + C:** puede entregar una recomendación trazable de revisión, sin aprobar un pago. Si falta información, debe reportarla; el resultado es hipotético, no salida de un LLM.
- **PROXI / recurso:** autorización independiente; ningún texto ni Context Pack concede derecho de pago.

Un prompt impecable no inventa una regla ausente; un contexto correcto no resuelve una instrucción contradictoria. Una ventana más grande no garantiza mejor resultado. Una instrucción simple con evidencia suficiente puede ser adecuada para tareas acotadas; no construir sistemas complejos por moda.

## Fuentes y evidencias (consulta 29-dic-2026)
1. [Anthropic, Effective context engineering for AI agents, 29-sep-2025](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents). Distingue instrucciones de la curación iterativa del estado suministrado al modelo; mantiene la recomendación de prompts claros, ejemplos y herramientas concisas. Guía de ingeniería del proveedor, no benchmark universal.
2. [Mei et al., A Survey of Context Engineering for Large Language Models (2025), arXiv:2507.13334](https://arxiv.org/abs/2507.13334). Taxonomía de recuperación/generación, procesamiento y gestión de contexto, aplicada a RAG, memoria, herramientas y sistemas multiagente. Preprint de revisión; no evidencia causal de sustitución del prompting.
3. [Schulhoff et al., The Prompt Report (2024), arXiv:2406.06608](https://arxiv.org/abs/2406.06608). Taxonomía y síntesis de técnicas de prompting; anchura de la disciplina, con límites de consistencia terminológica entre trabajos. Consultado como preprint.
4. [Liu et al., Lost in the Middle, TACL 2024, DOI 10.1162/tacl_a_00638](https://aclanthology.org/2024.tacl-1.9/). En QA multidocumento y recuperación clave-valor observaron sensibilidad a posición de información. Evidencia publicada para sus modelos y tareas, no prueba universal de degradación ni de límite actual.
5. [McMillan, Structured Context Engineering for File-Native Agentic Systems, arXiv:2602.05447v2, 12-feb-2026](https://arxiv.org/abs/2602.05447v2). Reporta 9.649 experimentos con 11 modelos y generación SQL como proxy; la utilidad del patrón file-native depende del modelo, por lo que no debe generalizarse la superioridad de un formato/arquitectura. Preprint, lectura del abstract y metadatos; pendiente revisión metodológica integral.
6. [OpenAI, Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering). Documentación de estrategias de prompting y diseño de respuestas; guía del proveedor, versión dinámica.
7. Antecedentes de INV-003: VersionRAG, vigencia y control de conocimiento empresarial, registrados en [README](README.md) y [post del carrusel](../../../articulos/INV-003-el-contexto-tambien-vence/post-linkedin.md).

## Protocolo comparativo v0.1: diseño factorial 2 × 2 (propuesto, no ejecutado)

| Variante | Instrucciones | Contexto |
|---|---|---|
| A | I0: clara, mínima, formato fijo | C0: paquete estático o recuperación básica autorizada |
| B | I1: refinadas mediante desarrollo, criterios y ejemplos | C0: mismo paquete que A |
| C | I0: idéntica a A | C1: selección estructurada y temporal por caso, con evidencia |
| D | I1: idéntica a B | C1: idéntico a C |

H1: ajustar I mejora conformidad del formato y criterio de respuesta cuando evidencia suficiente. H2: ajustar C mejora cobertura y precisión cuando evidencia relevante estaba ausente, desordenada o desactualizada. H3: hay interacción I×C para vigencia/conflictos/abstención; no fijar ganador de antemano. H4: en casos simples ambas mejoras pueden producir beneficio marginal o sobrecostos.

Propuesta: 24 tareas sintéticas congeladas antes de evaluación, 6 simples con evidencia suficiente, 6 de semántica/multifuente, 6 de vigencia/conflictos y 6 de información faltante/abstención/autorización. Otro conjunto de desarrollo separado para definir prompts y compilers. 4 variantes × 24 × 3 repeticiones = 288 solicitudes propuestas por modelo; tamaño piloto sin inferencia causal generalizable. Evaluación principal con autorización idéntica, mismas fuentes candidatas, snapshots, modelo/version, parámetros y límite de contexto; diferenciar un análisis de presupuesto equivalente frente a costo natural. No exponer datos no autorizados a ninguna variante; comprobar gates deterministas por separado. C0 no equivale a ausencia total de context engineering: es baseline explícito.

Oráculo elaborado antes de correr: respuesta estructurada, fuentes/versions válidas, hechos, estado insuficiente, decisión de abstención, acción permitida/denegada. Evaluación automatizada independiente cuando posible, rubric ciega y adjudicación humana para casos ambiguos; registrar no respuestas, errores, latencia, tokens (instrucciones, evidencia, outputs), costo por decisión válida, número de llamadas y evidencias no recuperadas. Reportar diferencias B−A, C−A, D−B, D−C e interacción D−B−C+A en métricas comparables; tres repeticiones no son 72 tareas independientes. Verificar extracción de evidencia antes de medir generación; evaluar costo/latencia, no solo exactitud. No ejecutar LLM pagado sin consentimiento y presupuesto aprobado.

**Estado:** sin dataset congelado ni llamadas al modelo. Ningún resultado experimental propio. Próximo paso: construir gold labels, corpus ficticio y harness local de compilación de contexto; después aprobar benchmark LLM y registrar manifest/evidencias. 

## Propuesta editorial
«El mejor prompt no salva al peor contexto». Pregunta para discusión: ¿estamos invirtiendo en redactar mejores instrucciones o también en entregar la evidencia correcta?

Evitar afirmar que context engineering elimina prompting o que todos los fallos se deben al contexto. El mensaje complementario: diseñar la instrucción, el estado informativo y la autoridad como capas cooperantes.

## Seguimiento — 2026-12-29

La comparación se formaliza como línea independiente [INV-005 — Prompt Engineering y Context Engineering](../INV-005-prompt-context-engineering/README.md). Se conserva este documento como antecedente histórico de INV-003A; el protocolo y la evidencia comparativa se gestionarán allí. No se han ejecutado pruebas.
