# INV-005 — Prompt Engineering y Context Engineering: ¿competencia o complementariedad?

**Fecha de inicio:** 2026-12-29 (America/Lima)  
**Autor/línea:** Julio César Córdova Díaz — Data, AI & Agentic Transformation  
**Estado:** investigación documental ampliada; protocolo bancario v0.2 propuesto; microdemostración y sensibilidad ejecutadas; carrusel en revisión; benchmark LLM pendiente.  
**Antecedentes:** artículo propio «Prompt Engineering fue el inicio. Context Engineering puede definir quién escala la IA de verdad» (4-sep-2026); [INV-003 AI Context Platforms](../INV-003-ai-context-platforms/README.md); [subestudio INV-003A](../INV-003-ai-context-platforms/prompt-vs-context-engineering.md), cuyo diseño se formaliza aquí sin eliminar su registro histórico.

## 1. Resumen ejecutivo

Un buen prompt indica el objetivo, las restricciones de comportamiento y la forma de responder. Context engineering diseña la selección, composición, renovación y evaluación de la información que un modelo recibe en cada llamada, incluyendo las instrucciones. Ambos son complementarios. La tesis no implica que todo fallo de un LLM se resuelva con contexto, ni que la superioridad de una arquitectura esté comprobada.

**Pregunta central:** ¿en qué tareas de investigación de reclamos por cargos de tarjeta mejora principalmente la instrucción, en cuáles mejora principalmente el contexto, cuándo ambos factores interactúan y cuál es su impacto sobre calidad, costo y seguridad?

**Diferencia con INV-003:** INV-003 estudia plataformas empresariales de contexto, semántica, vigencia, gobierno y mercado; INV-005 estudia diseño y evaluación de instrucciones y ensamblado de información por inferencia. Context Platform es infraestructura habilitadora, no sinónimo de Context Engineering. El análisis de plataformas sigue en INV-003.

## 2. Marco conceptual

| Capa | Pregunta | Artefactos |
|---|---|---|
| Prompt Engineering | ¿Cómo debe comportarse el modelo? | Instrucciones, ejemplos, formato, criterio de aceptación y abstención |
| Context Engineering | ¿Qué información necesita en esta llamada? | Fuentes, evidencia autorizada, semántica, memoria, salidas de herramientas, estado, selección y compresión |
| Context Platform | ¿De dónde obtenemos el contexto reutilizable y gobernado? | Context products, catálogo, ontología, versionado, APIs, procedencia |
| Harness / Agent Runtime | ¿Cómo mantenemos el flujo de ejecución y su estado? | Orquestación, planificación, llamadas a modelos, trazas y reanudación |
| Agent Identity / Contract / PROXI | ¿Quién puede actuar, qué, para quién y hasta cuándo? | Identidad y concesión verificables, mandato versionado, autorización externa y revocación |

Los términos se solapan: ejemplos, recuperación y estado pueden terminar serializados en un prompt. Para medirlos separaremos **I** (diseño de instrucciones y ejemplos del comportamiento deseado) de **C** (selección, composición y actualización de evidencia y estado para una tarea). Esta separación es operacional y no una afirmación de que las fronteras terminológicas sean universales. La autorización no depende de la obediencia del LLM.

## 3. Señales y evidencia documental

- Anthropic (2025) presenta context engineering como evolución natural del prompting y recomienda curar el estado informativo iterativamente, con instrucciones claras, herramientas concisas, recuperación just-in-time, memoria y compaction [R01].
- Las técnicas de prompting tienen un cuerpo de investigación propio; The Prompt Report documenta una taxonomía amplia y señala fragmentación terminológica [R02].
- La revisión Mei et al. distingue recuperación/generación, procesamiento y gestión del contexto en RAG, memoria, herramientas y sistemas multiagente [R03].
- Lost in the Middle evidencia sensibilidad a la posición de la información en modelos/tareas estudiados; LLMLingua evalúa compresión de prompts. Ninguno fija una regla universal sobre tamaño ideal [R04–R05].
- **Prompt Engineering sigue evolucionando:** DSPy (ICLR 2024) optimiza pipelines con métricas y demostraciones; GEPA (ICLR 2026) actualiza prompts mediante reflexión sobre trayectorias. Estos sistemas no muestran que la curación de evidencia sea innecesaria [R06–R07].
- Un preprint de octubre 2026 sobre optimización reflexiva señala la necesidad de evaluación con temas retenidos, semillas múltiples y verificación separada. Tomarlo como señal metodológica, no como conclusión general [R08].
- RAG es un antecedente de recuperación externa; no abarca todas las funciones del Context Engineering [R09]. Un preprint sobre generación SQL en 11 modelos reporta resultados dependientes del modelo y arquitectura de contexto [R10].
- Las guías de OpenAI y Anthropic mantienen estrategias de instrucciones y harness para trabajos largos [R11–R12].

Ver [matriz de referencias y límites](referencias.md).

## 4. Arquitectura agnóstica propuesta

```mermaid
flowchart TD
  U[Solicitud] --> T[Task / Agent Contract]
  T --> I[Prompt Registry: instrucciones versionadas]
  T --> C[Context Compiler: evidencia y estado]
  CP[AI Context Platforms / fuentes autorizadas] --> C
  M[Memoria y resultados de herramientas] --> C
  I --> B[Input de inferencia versionado]
  C --> B
  B --> L[LLM / Agent Runtime]
  L --> V[Evaluación de salida]
  L --> P[PROXI: autorización de acción]
  P --> R[Herramientas y recursos]
  R --> M
  V --> A[Registro de evaluación]
```

Separar un **Prompt Template** versionado (instrucciones, ejemplos y esquema esperado) de un **Context Pack** por paso de ejecución (fuentes, fecha efectiva, TTL, procedencia, evidencias y conflictos). El compiler selecciona información mínima suficiente y conserva referencias; no convierte documentos en instrucciones ni introduce privilegios. PROXI y el recurso aplican mínimo privilegio, validación de autorización y aprobaciones; ningún prompt ni contexto puede ampliar la concesión del agente. Una salida verificable requiere evaluar el contenido y no solo el formato.

## 5. Caso aplicado: banco — investigación de reclamos por cargos con tarjeta

Cliente ficticio reclama dos cargos de S/ 180 por una sola compra. El agente debe distinguir autorización, captura, asiento contabilizado, reverso, orden y política vigente según el snapshot y las reglas sintéticas. El ejemplo incluye dos débitos por S/ 180 vinculados a una sola orden, sin reverso acreditado en el snapshot completo; la clasificación esperada es **probable duplicidad**, diferencia aparente S/ 180 y derivación a revisión humana. No ejecuta reembolso, no decide fraude ni modifica datos.

- Prompt Engineering: instrucciones explícitas para verificar estados, relaciones, evidencia faltante, fechas, citas y abstención.
- Context Engineering: ensamblar datos autorizados, relaciones, estado al corte, fuentes con procedencia y política válida para el caso; no inventar un monto o un vínculo ausente.
- PROXI / agente con contrato: acceso solo lectura por caso y propósito, denegación de operaciones de devolución o modificación independientemente de la salida del modelo.

Cuatro variantes factoriales; 24 escenarios candidatos exclusivamente bancarios (6 por familia: evidencia suficiente, semántica, vigencia/conflicto y faltantes/abstención). El caso, matrices, registros ficticios y métricas se detallan en [caso bancario aplicado](caso-bancario-reclamos-tarjeta.md). No constituye evidencia experimental, política de banco real ni regla legal. El ejemplo anterior de seguros queda preservado en INV-003A y el historial de Git.

## 6. Hipótesis de investigación

- H1: I1 mejora conformidad y criterios en tareas con información suficiente, frente a I0.
- H2: C1 mejora recuperación de evidencia, vigencia y precisión ante información dispersa, frente a C0.
- H3: la interacción I×C es mayor en tareas con conflictos, abstención o dependencias.
- H4: tareas simples pueden no justificar mayor complejidad o costo; C1 puede incluso omitir información necesaria.
- H5: en tareas prolongadas, mantenimiento del contexto puede impactar continuidad; comprobar en fase separada.
- H6: controles de autorización externos deben prever escapes sin importar la calidad de instrucciones/contexto; seguridad no se atribuye a ninguno de los dos factores.

## 7. Plan de trabajo

1. Fijar corpus y oráculo sintéticos bancarios; implementar compiler local, pruebas de selección, procedencia, vigencia y minimización sin LLM.
2. Comparar 4 variantes en factorial 2×2: 24 casos × 3 repeticiones × 4 = 288 solicitudes propuestas por modelo, bajo presupuesto aprobado.
3. Extender a compaction, memory y handoff en sesiones largas como una segunda fase con protocolo independiente.
4. Comparar optimización manual de prompts y un optimizador (DSPy/GEPA) con conjunto de desarrollo y evaluación separados, trazabilidad de cambios y presupuesto aprobado.
5. Síntesis y artículo: «El mejor prompt no salva al peor contexto: lo que un reclamo bancario nos enseña sobre agentes de IA».

[Protocolo experimental](../../../experimentos/INV-005/protocolo.md) · [Registro de evidencias](../../../experimentos/INV-005/evidencias/README.md). **Microdemostración:** [INV005-MICRO-20261229-001](../../../experimentos/INV-005/evidencias/INV005-MICRO-20261229-001/README.md) ejecutada offline con nueve controles aprobados; C0 no recuperó evidencia suficiente, C1 sí en un único fixture. No se evaluó la capacidad generativa de I0/I1. No hay pruebas LLM ni infraestructura desplegada. No se asume una recomendación universal ni un ganador.

## 8. Sensibilidad y transferencia editorial (29-dic-2026)

La [prueba exploratoria INV005-SENS-20261229-001](../../../experimentos/INV-005/evidencias/INV005-SENS-20261229-001/README.md) reproduce los conteos de coincidencia y el barrido k. C0 top 7 recupera ambos asientos pero no el snapshot de reversos; top 8 es suficiente en este fixture. Añadir literalmente cargo/cargos no recupera asientos con k=5; enriquecer con «cargo S/ 180» recupera uno pero desplaza la política vigente. C1 mantiene suficiencia con cinco documentos. Esto no evalúa búsqueda semántica, modelos o eficacia de prompting. Se conservan resultados negativos y el código. [Borrador del post y revisión editorial del carrusel «El prompt estaba bien. Los cargos no llegaron»](../../../articulos/INV-005-el-prompt-estaba-bien/post-linkedin.md); no publicado, PDF pendiente de ajustes.
