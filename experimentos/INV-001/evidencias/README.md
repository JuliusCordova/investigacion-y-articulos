# Evidencias — INV-001

**Estado al 2026-12-22: 0 ejecuciones propias verificadas.** La evidencia documental externa está en [referencias](../../../investigaciones/agentic-ai/INV-001-arquitecturas-agenticas-adaptativas/referencias.md); no constituye evidencia de nuestras pruebas.

## Registro de ejecuciones

| Run ID | Fecha UTC | Commit | Configuración | Dataset/hash | Estado | Artefactos |
|---|---|---|---|---|---|---|
| — | — | — | — | — | Sin ejecuciones | — |

## Convención de almacenamiento (crear al ejecutar)

```text
evidencias/
  README.md
  runs/
    RUN-YYYYMMDD-NNN/
      manifest.json
      config.json
      metrics.json
      trace.sanitized.jsonl
      report.md
      checksums.sha256
```

El manifest debe identificar run_id, inicio/fin UTC, commit, protocolo y versión, dataset + hash, arquitectura, modelo/version, presupuesto, configuración/hash, semilla si disponible, herramientas y versiones, estado y referencias a artefactos. Métricas y trazas deben registrar unidad, valor, método de medición, error si aplica y correlación entre agente padre e hijo. Registrar también desviaciones del protocolo.

No crear carpetas RUN ni archivos de métricas con datos ficticios. Si un ensayo es una simulación, marcarlo explícitamente. Sanitizar credenciales, datos personales, contenido de clientes y trazas antes de publicar; usar referencias de checksum y almacenamiento autorizado para cualquier artefacto que no sea público. No registrar secretos ni prompts privados. Conservar fallos y resultados negativos; no sustituir evidencia histórica sin dejar rastro.
