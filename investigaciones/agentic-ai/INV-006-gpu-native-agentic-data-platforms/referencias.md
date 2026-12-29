# INV-006 — Referencias y límites

**Consulta documental:** 2026-12-29 (America/Lima). Enlaces públicos; fuentes primarias técnicas o del propio proveedor. Las páginas vivas pueden cambiar: congelar copia permitida, fecha, versión y hash antes de ejecutar el protocolo.

| ID | Fuente y versión visible | Hallazgo relevante | Límite / verificación pendiente |
|---|---|---|---|
| R01 | [CORNDEX — página oficial](https://corndex.ai/) (página comercial sin versión visible) | SILK, arquitectura heterogénea NVIDIA/AMD, reducción de traslados, máximos comerciales de tiempo y energía. | No constituye benchmark reproducible ni certifica GA, compatibilidad detallada, condiciones de licencia o soporte. |
| R02 | [SQream DB 2020.2 — Internals and architecture](https://sqream-docs.readthedocs.io/en/stable/guides/architecture/internals_architecture.html) | Compilación SQL, ejecución concurrente CPU/I/O/GPU y transacciones. | Documentación histórica; no asumir que describe una versión actual de CORNDEX. |
| R03 | [SQreamDB 4.12 — Python modules](https://docs.sqream.com/en/aisqream/ai_ml/python_installation_and_configuration.html) | Integración de código Python y operaciones ML; servicio por worker y configuración de comunicación. | No demuestra zero-copy, calidad del aislamiento, SLA ni disponibilidad en CORNDEX. |
| R04 | [SQreamDB 4.17 — MCP](https://docs.sqream.com/en/4.17/connecting_to_sqream/client_platforms/mcp.html) | Integración cliente con Claude, SQL directo, acceso a esquema y ayuda de optimización. | No prueba identidad por agente, políticas finas, producción empresarial ni seguridad de un servidor remoto. |
| R05 | [NVIDIA cuDF — documentación](https://docs.nvidia.com/cudf/) (versión viva; también 26.08 en consulta) | API y primitivas CUDA para DataFrames. | No es un motor SQL completo; fijar API, CUDA, GPU y manejo de fallback. |
| R06 | [Apache Iceberg — Table Specification](https://iceberg.apache.org/spec/) (versión viva) | Especificación de formato y semántica de tablas. | No certifica conformidad de un motor particular. |
| R07 | [MCP — Authorization, revisión 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization) | Marco de autorización de transporte y recursos. | La autorización de negocio, fila/columna y propósito requieren controles adicionales y prueba de efectos. |
| R08 | [XGBoost 3.5.0 — GPU Support](https://xgboost.readthedocs.io/en/stable/gpu/index.html) | Entrenamiento, evaluación e inferencia acelerados mediante CUDA. | No implica soporte AMD; verificar entorno, precisión y equivalencia del modelo. |
| R09 | [DuckDB — documentación Parquet](https://duckdb.org/docs/stable/data/parquet/overview) | Candidato para baseline analítico CPU. | URL redirige; confirmar versión y documentación concreta antes de congelar el entorno. |

## Matriz de asuntos abiertos — CORNDEX

| Tema | Pregunta | Evidencia exigida |
|---|---|---|
| Continuidad SQream/CORNDEX | ¿Cuál es la continuidad contractual y de propiedad intelectual? | Anuncio público verificable o documento autorizado; cadena de soporte/actualizaciones. |
| SQL / Python / ML | ¿Qué versiones, tipos, UDF y modelos están soportados? ¿Qué fallback y copias existen? | Matriz de compatibilidad, límites, perfiles de ejecución. |
| SILK | ¿GA o preview? ¿Qué mezclas NVIDIA/AMD, interconexiones y topologías están certificadas? | Release notes, hardware matrix, benchmarks homogéneo/mixto y recuperación de fallos. |
| Iceberg | ¿Lectura, escritura, catálogos, snapshots, deletes? | Pruebas por operación y versión de especificación. |
| Seguridad / MCP | ¿SSO/RBAC, permisos por fila/columna, identidad efímera, auditoría, aislamiento Python, gestión de secretos? | Documentación y pruebas positivas/negativas end-to-end. |
| Continuidad operativa | ¿HA, backup, recuperación, upgrades, RPO/RTO? | Pruebas de recuperación y SLA contractual. |
| Rendimiento | ¿Dataset, consultas, hardware, caching, repeticiones, energía y referencia? | Harness, resultados crudos, configuración y metodología verificables. |
| Costo | ¿Licencias, soporte, infraestructura, energía y operación? | Cotización autorizada y TCO comparable; no asumir precio. |

No se incorporan documentos comerciales no públicos, datos de clientes ni referencias privadas. No se ha corroborado independientemente el rendimiento, ni se presenta la continuidad corporativa como hecho establecido.
