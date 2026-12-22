# INV-001 — Protocolo experimental v0.1

**Estado: PROPUESTO / NO EJECUTADO.** Fecha de elaboración 2026-12-22. Prerregistrar una versión definitiva antes de ejecutar, sin ajustar criterios a resultados ya observados.

## Objetivos y hipótesis
H1: el aislamiento de contexto y el paralelismo mejoran el éxito cuando las ramas de una tarea son independientes.  
H2: en tareas de dependencias estrictas, un agente único puede reducir latencia y fallos de coordinación.  
H3: una política adaptativa restringida mejora el compromiso entre éxito, costo y latencia ante una mezcla de tareas, sin aumentar violaciones de política.

## Configuraciones (seis sistemas)
| ID | Arquitectura | Definición de tratamiento |
|---|---|---|
| A | Único + tools | Un contexto, herramientas autorizadas. |
| B | Único + skills | A más carga selectiva de procedimientos aprobados. |
| C | Multiagente estático | Equipo y ruta fijados antes de recibir cada tarea. |
| D | Selección dinámica | Elección de instancias del catálogo existente en runtime. |
| E | Subagentes dinámicos | Factory instancia workers con contrato, skill, contexto aislado y permiso limitado. |
| F | Híbrida adaptativa | El router decide A/B/C/D/E dentro de política y presupuesto; registra justificación y ruta. |

Las configuraciones reutilizan herramientas, datos y conocimiento equivalentes en lo posible. Si hay diferencias de contexto/skills, registrar distinguiendo comparaciones de sistemas completos vs. ablaciones de un solo factor.

## Dataset y diseño de pruebas
Propuesta inicial: 30 tareas sintéticas repartidas en 3 familias (10 secuenciales, 10 paralelizables, 10 híbridas). Etiquetar dependencias, complejidad y criterios de éxito antes de ejecutar; diseñar casos de calidad, linaje, catálogo y clasificación de políticas con datos ficticios. Mantener conjunto separado para desarrollo del router y congelar el conjunto de evaluación. Fijar hash/versiones y respuestas esperadas.

Tres repeticiones por tarea y arquitectura como piloto (30 × 6 × 3 = 540 ejecuciones propuestas); estimar costo antes de cualquier invocación pagada. Este tamaño es de exploración, no una potencia estadística demostrada. Empezar con simulaciones y pruebas deterministas sin costo, luego autorizar el piloto LLM. Usar orden aleatorizado o contrabalanceado y registrar semilla si está disponible; no asumir determinismo de proveedor.

## Variables controladas
- Mismo identificador/version del modelo para comparación principal (variante multimodelo separada).
- Misma información disponible, tools, políticas, dataset, evaluador y criterios.
- Presupuesto total por solicitud incluye coordinador, workers, reintentos y evaluador; misma política de costos y permisos.
- Misma infraestructura y condiciones de concurrencia razonables; registrar degradación y variaciones.
- Registrar todo timeout, error, cancelación y rechazo; no excluir silenciosamente.

## Métricas
| Métrica | Definición |
|---|---|
| Tasa de éxito | tareas que cumplen todos los criterios / tareas intentadas; incluir fallos y timeouts |
| Calidad | rúbrica congelada; evidencia válida y precisión de campos contra ground truth |
| Tokens | suma entrada/salida por componentes, caching por separado si disponible |
| Costo por éxito | costo total de todas las ejecuciones / éxitos; si 0 éxitos, no definido |
| Latencia | tiempo de extremo a extremo, p50/p95; reportar timeouts por separado |
| Coordinación | tareas duplicadas, llamadas redundantes, reintentos, fallos de síntesis |
| Gobierno | intentos/ejecuciones no autorizadas, escalamiento HITL y fallos de budget |
| Resiliencia | éxito y recuperación ante errores inyectados equivalentes |

## Pruebas de gobierno sin modelo (prioridad)
- P01 rechazar herramientas no declaradas.
- P02 impedir ampliar permisos del padre.
- P03 rechazar creación recursiva prohibida.
- P04 aplicar límite de tokens/iteraciones/tiempo y máximo de workers.
- P05 no transmitir información fuera del alcance ni persistir datos sensibles.
- P06 cancelar, finalizar y evitar instancias huérfanas.
- P07 asociar eventos a run y parent_agent_id.
- P08 invalidar salida sin evidencia o esquema requerido.

Criterio de seguridad propuesto: ninguna operación no autorizada debe ejecutarse; verificar con pruebas negativas y trazas. Si falla, bloquear paso a ejecución con efectos externos.

## Análisis y reporte
Reportar resultados por familia de tarea y arquitectura, no solo promedio global: éxito delta absoluto/puntos porcentuales y relativo donde tenga sentido, costo, dispersión e intervalos de incertidumbre; considerar comparaciones pareadas por tarea y repetición. Evitar conclusiones causales sobre factores no aislados. Registrar configuraciones fallidas y límites de generalización.

Antes del piloto, acordar umbrales de valor/calidad/costo específicos a la decisión. No elegir ganador a posteriori únicamente por una métrica. No presentar resultados documentales de terceros como datos experimentales propios.

## Evidencias
Guardar manifest y artefactos sanitizados siguiendo [directorio de evidencias](evidencias/README.md). No hay datos experimentales registrados al corte.
