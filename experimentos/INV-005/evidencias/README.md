# INV-005 — Evidencias y resultados

**Corte:** 2026-12-29. **Estado: microdemostración y sensibilidad deterministas ejecutadas; benchmark LLM pendiente.** Documento de investigación y [protocolo bancario v0.2](../protocolo.md) registrados. Corpus/oráculo completo y harness principal pendientes. No hubo llamadas a LLM ni despliegues.

| Fecha | Run | Estado |
|---|---|---|
| 2026-12-29 | — | Apertura de línea y protocolo v0.1 propuesto |
| 2026-12-29 | — | Revisión v0.2: caso bancario sintético y 24 escenarios candidatos; sin ejecución del protocolo principal |
| 2026-12-29 | [INV005-MICRO-20261229-001](INV005-MICRO-20261229-001/README.md) | Microdemo offline: 4 combinaciones, evidencia suficiente en 2 con C1; 9/9 controles; 0 llamadas LLM |
| 2026-12-29 | [INV005-SENS-20261229-001](INV005-SENS-20261229-001/README.md) | Nueva sensibilidad exploratoria offline: 7 configuraciones, 4/4 controles, negativos de alias; 0 llamadas LLM |

Cada futuro run tendrá directorio propio: manifest.json (commit, UTC, versión de prompts/compilers, fixture hash, configuración, semilla y alcance); resultados brutos sanitizados; métricas por tarea/configuración y análisis; errores/desviaciones; pruebas de autorización y de trazabilidad. Conservar negativos y artefactos exactos; no inventar evidencia. No publicar PII, credenciales, datos de clientes ni razonamiento privado. Diferenciar simulación de compiler, ejecución de modelo y prueba comercial.
