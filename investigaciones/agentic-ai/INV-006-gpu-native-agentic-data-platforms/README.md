# INV-006 — GPU-Native Agentic Data Platforms

**Inicio:** 2026-12-29 (America/Lima)  
**Autor/línea:** Julio César Córdova Díaz — Applied Agentic Intelligence Lab (AAIL)  
**Estado:** investigación documental inicial; protocolo v0.1 propuesto; ninguna prueba ejecutada.  
**Alcance:** arquitecturas analíticas aceleradas por GPU, procesamiento próximo al dato, integración agéntica y gobierno; CORNDEX/SQream como caso tecnológico de estudio, sin patrocinio ni recomendación comercial.

## 1. Pregunta central

¿En qué condiciones una plataforma GPU-native capaz de integrar procesamiento analítico y modelos cerca de los datos mejora el tiempo, costo y movimiento de datos de los agentes empresariales frente a arquitecturas desacopladas, manteniendo exactitud, autorización externa y trazabilidad?

La GPU es un mecanismo de ejecución, no una garantía de rendimiento, seguridad ni inteligencia. La línea distingue data locality, aceleración, integración de operadores y reducción del contexto enviado a un modelo. Estas variables pueden tener efectos separados.

## 2. Estado del arte inicial y caso CORNDEX

- CORNDEX anuncia un motor GPU-native para datos e IA, minimización de transferencias y SILK (Silicon-Independent Library of Kernels), con ejecución de una carga a través de GPU NVIDIA y AMD de distintas generaciones. Es información del proveedor, no una prueba independiente [R01].
- SQreamDB documenta un compilador SQL y ejecución solapada CPU/I/O/GPU (documentación de 2020.2), integración Python en 4.12 y acceso a SQL, esquemas y optimización a través de MCP en 4.17 [R02–R04]. La documentación de SQream no acredita por sí sola la disponibilidad comercial, compatibilidad ni propiedad intelectual de CORNDEX.
- cuDF proporciona primitivas DataFrame aceleradas en GPU [R05]; DuckDB constituye un candidato CPU; XGBoost documenta entrenamiento e inferencia en CUDA [R08]. Iceberg es un formato de tablas con especificación pública; cada motor debe demostrar qué operaciones soporta [R06].
- CORNDEX publica cifras máximas de hasta 5× en tiempo extremo a extremo frente a otro stack GPU y hasta 60% menos energía por ejecución. No se ha reproducido el benchmark ni verificado la equivalencia de configuraciones, por lo que no constituyen resultados propios ni expectativas garantizadas.
- Una presentación comercial sirvió de antecedente para abrir la línea, pero no se redistribuye ni se exponen referencias privadas de clientes. La relación legal y tecnológica entre las marcas, madurez de SILK, versiones, licencias, disponibilidad, SLA, seguridad y datos de rendimiento deben verificarse documentalmente o mediante el fabricante.

[Matriz de referencias, alcance y límites](referencias.md).

## 3. Arquitectura de referencia (agnóstica, propuesta propia)

```mermaid
flowchart TD
  U[Analista / agente investigador] --> A[Agent contract: propósito y vigencia]
  A --> G[Gateway de autorización y auditoría]
  G --> M[MCP o API: herramientas de solo lectura]
  subgraph P[Data and AI Execution Plane]
    M --> Q[SQL / filtros / joins / agregaciones]
    Q --> F[Feature computation]
    F --> S[Modelo de scoring versionado]
    Q --> C[Context compiler: resultados mínimos]
    S --> C
  end
  D[Snapshot de datos autorizado] --> Q
  G --> T[Registro de políticas y trazas]
  C --> E[Context pack con procedencia]
  E --> U
  U --> H[Revisión humana]
```

El gateway y el recurso aplican autorización por identidad, caso, finalidad y vigencia; no delegarla al prompt. El contexto contiene resultados autorizados, procedencia, snapshot, versión del modelo y límites. El scoring es evidencia auxiliar, no decisión automática. MCP es una opción de interfaz, no una certificación de seguridad. El control plane es independiente del motor; el diagrama no representa una implementación de CORNDEX ni AYNIQ.

## 4. Hipótesis falsables

| ID | Hipótesis | Medición |
|---|---|---|
| H1 | GPU reduce tiempo de cómputo en agregaciones y features a escala suficiente. | Speedup CPU/GPU, p50/p95, throughput, exactitud. |
| H2 | Mantener operadores y scoring próximos a los datos reduce transferencias y latencia end-to-end. | Bytes CPU↔GPU, entre procesos/red y hacia agente medidos por separado. |
| H3 | Contexto agregado y trazable reduce exposición y tamaño de entrada sin degradar suficiencia respecto al extracto autorizado. | Bytes/tokens, exactitud de respuestas basadas en evidencia, campos filtrados. |
| H4 | Para cargas pequeñas, selectivas o limitadas por I/O, la integración GPU puede no compensar inicialización, transferencia o licencia. | Curvas por escala y selectividad, costo por tarea, cold/warm. |
| H5 | La reducción de datos no garantiza gobierno; los accesos fuera del contrato deben ser denegados independientemente del motor y del LLM. | Efectos observados, denegaciones, auditoría, expiración, exposición. |
| H6 | La ejecución heterogénea puede ampliar capacidad efectiva pero añadir overhead y sesgos de scheduler. | Tiempo, energía, utilización, fallos y costo para configuraciones homogéneas y mixtas comparables; fase separada. |

## 5. Comparadores candidatos

| Categoría | Candidatos | Objetivo |
|---|---|---|
| Baseline CPU local | DuckDB + Python/XGBoost CPU | Referencia reproducible sin GPU. |
| GPU componible | RAPIDS cuDF + XGBoost CUDA | Aceleración con pipeline explícito. |
| Motor SQL GPU integrado | CORNDEX, si se obtiene acceso; alternativas HEAVY.AI/Kinetica sujetas a compatibilidad | Medir integración y gobernar acceso; no presumir equivalencia funcional. |
| Lakehouse / plataforma gestionada | Databricks, Snowflake, BigQuery o Fabric | Evaluación arquitectónica y de TCO, no ranking comparativo sin diseño y ambiente equivalentes. |

## 6. Caso bancario

Investigación de alertas de fraude en tarjetas sobre transacciones sintéticas. El agente consulta estadísticas de ventana, enriquecimiento y scoring mediante herramientas autorizadas, y entrega una recomendación trazable de revisión. No bloquea tarjetas, no ejecuta pagos, no toma decisiones crediticias, no recibe datos bancarios reales.

Ver [caso aplicado](caso-bancario-fraude.md), [protocolo v0.1](../../../experimentos/INV-006/protocolo.md) y [registro de evidencias](../../../experimentos/INV-006/evidencias/README.md).

## 7. Relación con otras líneas

- [INV-001](../INV-001-arquitecturas-agenticas-adaptativas/README.md): decisiones de orquestación y delegación.
- [INV-003](../INV-003-ai-context-platforms/README.md): gobierno, procedencia y vigencia del contexto.
- [INV-004](../INV-004-ai-agent-identity/README.md): identidad, autoridad y revocación.
- [INV-005](../INV-005-prompt-context-engineering/README.md): suficiencia y composición del contexto por inferencia.

INV-006 investiga el **plano de ejecución de datos e IA**, no repite el benchmark LLM ni sustituye las líneas de gobierno.

## 8. Próximos pasos

1. Validar fuentes, capacidades comerciales, benchmark, licencias, continuidad y seguridad de CORNDEX; solicitar documentación pública reproducible.
2. Construir generador y oráculo deterministas offline; congelar consultas, versiones, esquema, métricas y límites de acceso.
3. Ejecutar baseline CPU local tras revisión; después, solicitar autorización si se necesita acceso GPU o licencia.
4. Comparar integración y aceleración por separado; publicar resultados positivos y negativos con metodología.
5. Preparar artículo revisable: «El agente no necesita mover todos los datos: ¿puede el motor analítico ser un runtime de inteligencia?».

**No hay resultados experimentales propios.** No se ha solicitado acceso comercial, comprado capacidad, desplegado infraestructura ni ejecutado cargas.
