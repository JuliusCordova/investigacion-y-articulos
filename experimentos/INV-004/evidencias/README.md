# INV-004 — Registro de evidencias

**Corte:** 2026-12-23 (America/Lima). **Estado: PRIMER RUN LOCAL EJECUTADO.** El [protocolo inicial](../protocolo.md) y su [versión operativa v0.2](../protocolo-v0.2.md) fijan el diseño. No se ha desplegado infraestructura ni realizado invocaciones comerciales.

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
| 2026-12-23 | [INV004-LOCAL-20261223-001](INV004-LOCAL-20261223-001/README.md) | 288 corridas funcionales locales completadas; 0/54 efectos no autorizados por cada A/B/C, 48/54 en A0; resultados y límites archivados |
