# INV-004 — Registro de evidencias

**Corte:** 2026-12-23 (America/Lima). **Estado: SIN EJECUCIONES.** El [protocolo](../protocolo.md) es una propuesta, no un resultado. No se ha desplegado infraestructura ni realizado invocaciones comerciales.

Cada futura corrida se guardará en un directorio propio, con:
- manifest.json: run_id, timestamp UTC, commit, tratamiento, versiones, dataset/hash, policy/hash, configuración sanitizada, semilla, entorno, propósito y alcance autorizado.
- resultados.jsonl o CSV: fixture, expectativa, decisión, efecto observado, tiempos, correlación actor/principal/padre/contrato, resultado y motivo.
- métricas.md: denominadores, fallos, oclusiones, dispersión, latencias, resultados por tratamiento y limitaciones.
- incidents.md: desviaciones, pruebas negativas, ejecuciones fallidas y remediaciones; no sobrescribir históricos.
- evidencia de cierre: concesiones residuales, intento de acceso posterior al cierre en entorno sintético y reconciliación.

Excluir tokens, secretos, material criptográfico privado, datos de clientes y PII. Guardar identificadores de prueba y hashes no sensibles. No crear archivos de resultados ficticios.

| Fecha | Run | Estado |
|---|---|---|
| 2026-12-23 | — | Protocolo inicial; sin ejecución |
