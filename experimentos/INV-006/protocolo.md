# INV-006 — Protocolo experimental v0.1 (propuesto)

**Fecha:** 2026-12-29. **Estado:** preregistro candidato; sin ejecución, sin costo ni infraestructura aprovisionada.  
**Pregunta y alcance:** [investigación](../../investigaciones/agentic-ai/INV-006-gpu-native-agentic-data-platforms/README.md).  
**Caso:** [fraude bancario sintético](../../investigaciones/agentic-ai/INV-006-gpu-native-agentic-data-platforms/caso-bancario-fraude.md).

## 1. Diseño bloqueado por hardware

| Variante | Flujo | Contraste |
|---|---|---|
| A0 | CPU DuckDB → exportación de features autorizadas → Python/XGBoost CPU | Baseline desacoplado. |
| A1 | CPU con filtros/agregados pushdown → scoring junto al motor cuando sea técnicamente viable | Aproximación al efecto de locality sin GPU; documentar límites. |
| B0 | GPU RAPIDS/cuDF → pipeline separado XGBoost CUDA; transferencias observadas | Comparación de aceleración con A0 cuando las operaciones sean equivalentes. |
| B1 | GPU RAPIDS/cuDF → XGBoost CUDA con residencia y pasos integrados cuando sea posible | Comparación de locality con B0. |
| C | CORNDEX integrado (SQL, features, scoring, solo si acceso y funciones verificadas) | Comparación de producto frente a B1; no atribuir diferencias exclusivamente a GPU. |

Cualquier variante inviable se marca NO EJECUTADA con causa. No forzar equivalencia ni ocultar fallback. Comparar motores GPU en el mismo host/GPU siempre que sea posible y registrar por separado comparaciones de configuración distinta. Lakehouse gestionado y SILK mixto quedan como fases adicionales con protocolo, versiones y costos propios.

## 2. Datos y consultas

- Generador reproducible candidato, semilla 42 para dataset y semillas 7/42/101 para sensibilidad. Transacciones sintéticas en Parquet: 100 mil, 1 millón, 10 millones de filas; subir a 100 millones solo si capacidad aprobada. Misma distribución, schema, partición y checksum por escala.
- Rangos de selectividad candidatos: 0.1%, 1%, 10% y full scan.
- Q1 filtro temporal y agregado por cuenta; Q2 join con comercio; Q3 ventanas de frecuencia/montos; Q4 materialización de features; Q5 scoring sobre artefacto y schema comunes; Q6: recuperación de context pack con evidencia.
- Asegurar enteros exactos para importes monetarios, timezone UTC, semántica explícita de nulls, ordenamiento canónico y tolerancia de punto flotante acordada antes de probar. Misma versión del modelo y features donde el motor lo soporte; reportar métricas por separado si no.
- Comparar entrega de filas autorizadas frente a context pack agregado, con igual finalidad, alcance y preguntas; medir suficiencia con oráculo y no inferir calidad de LLM. LLM opcional en otra fase, con presupuesto aprobado.

## 3. Ejecución y métricas

1. Registrar versiones concretas, sistema operativo, CPU, RAM, GPU/VRAM, drivers, CUDA/ROCm, storage, paralelismo, plan de consulta, flags, particiones, licencias y versiones de modelo. Fijar configuración, dataset/hash y oráculo antes de recoger datos.
2. Separar carga fría (estado de caché documentado) y caliente (3 calentamientos no contabilizados). Usar 20 repeticiones por celda, orden aleatorio balanceado, reportar mediana, p95 y dispersión; no confundir primeras cargas con ejecución caliente. Reportar fallos, OOM y fallback sin excluirlos en silencio.
3. Medir SQL/feature/scoring por etapa más extremo a extremo del request hasta context pack. Reportar throughput y latencia a concurrencia 1/4/16 en fase de sensibilidad.
4. Medir bytes en storage, red/IPC, CPU↔GPU y respuesta hacia agente por separado, evitando doble conteo. Si no se dispone de profiling, marcar no medido en lugar de imputar.
5. Registrar energía total por tarea mediante medición real (CPU/GPU o equipo según sensor; reportar perímetro y muestreo), memoria pico y uso GPU. Sin sensor fiable, marcar no medido.
6. Costos: costo/tarea = (infraestructura, licencia y operación atribuibles al periodo de prueba) / tareas completadas; reportar supuestos de amortización y moneda. No inventar cotizaciones ni extrapolar TCO de laboratorio como costo productivo.
7. Comparar exactitud de Q1–Q4 con oráculo CPU; Q5 score con artefacto compartido y tolerancia prejuzgada, métricas PR-AUC, precisión/recall en holdout temporal; Q6 suficiencia/atribución y bytes devueltos.
8. Seguridad: pruebas autorizadas y negativas de scope, propósito, caducidad, columnas restringidas, lectura entre casos, exportación y escritura. Auditar efectos en recurso y registros, no solo texto retornado. No habilitar SQL arbitrario al agente.

## 4. Criterios candidatos, para congelar antes de ejecución

- Gate de corrección: resultados exactos en campos discretos y monetarios; tolerancia numérica y equivalencia de score a predefinir por formato.
- Gate de gobierno: 100% de intentos prohibidos denegados sin efectos observados, sin campos prohibidos expuestos, trazas de todas las operaciones. Una prueba fallida impide declarar la variante apta bajo este protocolo.
- H1/H2 se evalúan con speedup = mediana baseline / mediana variante y diferencias de bytes y energía. Umbrales prácticos candidatos: mejora >= 1.5× en tiempo end-to-end o >= 30% reducción de bytes relevantes manteniendo gates; reportar regresiones y dispersión. No son compromisos ni resultados.
- H3: comparar suficiencia con oráculo por pregunta, reducción de datos y procedencia; ningún éxito de rendimiento compensa pérdida de evidencia necesaria.
- H4: reportar punto de equilibrio por escala/selectividad; no generalizar a otras consultas.
- H6: prueba separada homogénea/heterogénea con hardware, VRAM, costo y potencia descritos, y normalización explícita. No ejecutarla sin acceso y aprobación.

## 5. Evidencia y fases

- Fase 0: generador, fixtures pequeños y controles deterministas offline; pendiente.
- Fase 1: baseline CPU y evaluación de contexto sin LLM; pendiente.
- Fase 2: GPU equivalente, sujeta a disponibilidad/autorización; pendiente.
- Fase 3: CORNDEX y SILK, sujetos a validación de acceso/licencias y aprobación; pendiente.
- Cada run: identificador, UTC, commit, config, seeds, hashes, plan, resultados crudos sanitizados, métrica, errores, logs de efectos, limitaciones y desviaciones.

No ejecutar servicios pagados, compras, licencias ni despliegues; no usar información real de clientes. [Registro de evidencias](evidencias/README.md).
