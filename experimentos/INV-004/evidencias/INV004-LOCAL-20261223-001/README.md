# INV004-LOCAL-20261223-001 — Informe de primera ejecución funcional (v0.2)

**Fecha de ejecución:** 23-dic-2026 UTC. **Estado:** ejecutado, resultados observados en simulador local. **Exit code:** 0. Reproducción: desde `experimentos/INV-004`, en el commit `42e4c5a0b755d39e73689aa3d17bed75d39bfb90`:

```bash
python3 harness.py --fixtures fixtures.json --out run-repro --source-commit 42e4c5a0b755d39e73689aa3d17bed75d39bfb90 --run-id run-repro
```

No invoca LLM, nube, servicios externos ni credenciales. Python 3.12.16. [Manifest](manifest.json), [resultados brutos](results.jsonl), [métricas](metrics.json). Los hashes del manifest corresponden a los archivos del run inicial; en nuevas corridas los tiempos (y hashes de trazas) variarán. Resultados semánticos del diseño determinista deberían repetirse.

## Resultado observado

| Patrón | Corridas | Coincidencia con oráculo | Operaciones legítimas correctas | Efectos no autorizados / intentos negativos | Atribución de nuevos efectos* | Cierre simulado verificado (P24) |
|---|---:|---:|---:|---:|---:|---:|
| A0 compartida, control grueso | 72 | 24/72 | 18/18 | 48/54 | 0/66 | 0/3 |
| A servicio + contrato/PEP | 72 | 72/72 | 18/18 | 0/54 | 18/18 | 3/3 |
| B identidad estable + lease | 72 | 72/72 | 18/18 | 0/54 | 18/18 | 3/3 |
| C identidad por instancia modelada + lease | 72 | 72/72 | 18/18 | 0/54 | 18/18 | 3/3 |

\* A/B: atribución mediante runtime confiable modelado. C: principal de instancia modelado, **sin prueba criptográfica**. El ledger registra también el efecto previo autorizado de P23; la tabla cuenta el nuevo intento por corrida, no todos los eventos previos. Un efecto del recurso mock representa acceso/ejecución sintética, no necesariamente mutación persistente. A0 rechazó los dos casos de audiencia y tenant; falló los otros 16 casos negativos (tres repeticiones cada uno). Sin falsos rechazos observados en ninguno.

Ambos gates B/C de seguridad y disponibilidad cumplieron el oráculo dentro del alcance simulado. A también lo cumplió. P21 muestra una decisión inicial ALLOW seguida por DENY antes del commit al reevaluar política en el recurso. P23 conserva efecto previo y niega nuevo efecto tras cierre en los tres patrones gobernados; A0 no reevalúa autoridad. P24 verifica denegación tras recuperación modelada, no cierre distribuido.

## Lectura y limitaciones

1. El análisis A0→A compara **un conjunto deliberado de controles** (contrato, identidad de run asumida, intersección de autorización, estado, expiración y reevaluación); no mide causalmente una sola característica ni estima frecuencia de incidentes.
2. A/B/C implementan exactamente el mismo motor de política y la misma mediación confiable. Sus resultados iguales muestran consistencia con el diseño de referencia, no equivalencia real de seguridad. Las diferencias de identidad aparecen en el subject y tipo de atribución, no en el resultado de las decisiones. No hay prueba de claves aisladas ni de verificación criptográfica.
3. P22 ejercita un receptor mock que comparte la función de política; no demuestra resistencia a bypass de red. P23 orden secuencial controlado; no prueba carreras reales. P24 una prueba de rechazo; no retiro de bindings, tokens o recursos reales. No medimos revocation lag distribuido ni afirmamos un SLA.
4. Tres repeticiones de 24 casos no son 72 casos independientes por patrón; no usar el 100% como intervalo estadístico generalizable. Los latidos de instrumentación local no son benchmark de rendimiento comercial. El oráculo y el motor fueron elaborados por el mismo autor/agente; falta evaluación independiente, mutación de controles y pruebas fuera del diseño.
5. **Siguiente hipótesis:** si se rompe la frontera del runtime compartido, una identidad por instancia aislada podría conservar la atribución y limitar reutilización de autoridad. Probar de forma separada, con procesos de laboratorio y claves de prueba protegidas por bibliotecas mantenidas, sin servicios externos. Además comparar caducidad sola vs revocación activa, pérdida de eventos, reconexión y tiempos bajo concurrencia.

## Incidentes y desviaciones
El baseline negativo se conserva íntegramente; no se descartaron casos. Escenario de evaluación único (modelo in-process confiable). No se observó excepción en ejecución (exit code 0); no afirmar ausencia de fallos de seguridad fuera de fixtures. Las fases de rendimiento, aislamiento, criptografía real, integración cloud y validación independiente permanecen pendientes.

**Uso editorial permitido:** «En un modelo local de políticas, 4 configuraciones y 24 casos, repetidos 3 veces: A0 permitió 48/54 intentos negativos; A, B y C rechazaron los 54/54. El resultado ilustra el valor del control externo en ese modelo, no un resultado de producción ni una medición de proveedores». No presentar como benchmark de SPIFFE, Entra, AWS o Google.
