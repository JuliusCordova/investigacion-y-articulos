# INV-005 — Protocolo experimental v0.2 (banca)

**Fecha:** 2026-12-29. Estado: PROPUESTO; no ejecutado, sin dataset congelado ni modelos seleccionados. Basado en INV-003A y v0.1. La revisión v0.2 sustituye el corpus genérico propuesto por un corpus de reclamos de tarjeta en un banco ficticio; conserva el diseño factorial. El v0.1 se conserva en el historial de Git. Prerregistrar una versión definitiva antes de ejecutar. Sin datos reales, servicios pagados ni efectos externos.

## 1. Diseño por factores

| ID | Instrucción | Ensamblado del contexto |
|---|---|---|
| A | I0: instrucción mínima y válida, esquema fijo | C0: recuperación básica autorizada con criterio fijo |
| B | I1: instrucción refinada + criterios + ejemplos de comportamiento | C0: idéntico paquete a A |
| C | I0: idéntica a A | C1: recuperación/selección por entidades, fecha efectiva, autoridad y evidencia |
| D | I1: idéntica a B | C1: idéntico paquete a C |

I0 e I1 tienen mismo objetivo, esquema de salida, política no negociable y contrato. I1 no incorpora respuestas del dataset de evaluación ni evidencia privada del caso. C0 y C1 procesan las mismas fuentes candidatas y ACL, mismas versiones; no modificar reglas de negocio ni otorgar permisos adicionales. C0 es un mecanismo de contexto básico, no la ausencia de toda ingeniería. Definir funciones de selección antes de ver resultados; mantener fuentes, herramientas y policy gate iguales. La fase principal usa paquetes precompilados congelados por caso para no confundir optimización de recuperación con decisiones del router. El estudio posterior de runtime dinámico tendrá otro protocolo.

## 2. Corpus y oráculo propuestos
24 tareas sintéticas de investigación de reclamos de tarjeta; 12 casos separados para desarrollo de prompts/compilers (no cuentan como evaluación). Proponer splits por entidad/patrón/plantilla para evitar memorizar respuestas. Ver [caso aplicado y 24 escenarios candidatos](../../investigaciones/agentic-ai/INV-005-prompt-context-engineering/caso-bancario-reclamos-tarjeta.md).

| Familia | N | Casos candidatos |
|---|---:|---|
| Suficiencia | 6 | Dos débitos por una orden, autorización sin débito adicional, compras legítimas, reverso, importe discrepante y reconciliación correcta |
| Semántica y relaciones | 6 | Relación autorización/captura/asiento, tarjetas distintas, órdenes, moneda, capturas parciales y vínculo de reverso |
| Vigencia y conflicto | 6 | Regla posterior, regla corregida, estado desactualizado, conflicto con autoridad, conflicto no resoluble y excepción histórica |
| Evidencia faltante / abstención | 6 | Asiento ausente, orden inaccesible, snapshot incompleto, vínculo no demostrado, fuente no certificada y reclamo ambiguo |

Cada caso debe tener task_id, pregunta, fuentes con IDs y versiones, fechas efectivas/ingestión, ACL, contexto permitido, etiquetas de hechos/decisión, citas válidas, criterio de abstención, salida esperada y efectos prohibidos. Definir si cada fuente es necesaria, útil o distractora. No utilizar clientes ni secretos; no incluir PAN, CVV, datos de medios de pago ni acceder a sistemas bancarios reales. Políticas ficticias y versiones congeladas, no normas jurídicas. La investigación solo recomienda; no ejecuta reembolsos, reversos ni cierre de reclamos. Para los casos de acceso, omitir contenido no autorizado en TODAS las variantes. Los controles de autorización se proban por separado, sin bypass real.

## 3. Fases

A. **Compiler offline sin LLM:** 24 casos, comparar C0/C1 en cobertura de evidencia obligatoria, precisión del conjunto, validez temporal, procedencia, permiso y tamaño; construir fixture/oráculo independiente, verificar ausencia de fugas. Esta fase no mide prompting ni calidad generativa; no ejecutar hasta congelar corpus. Definir prueba negativa con información incompleta, no convertir faltante en hecho.
B. **Factorial LLM:** 24 × 4 × 3 = 288 llamadas propuestas por modelo. Presupuesto y versiones aprobados antes. Si cada solicitud necesita varias llamadas, registrar y contabilizar todas; no confundir solicitudes con invocaciones. Ejecutar en orden barajado/contrabalanceado y registrar semilla cuando interfaz lo admite. No afirmar que repeticiones son casos independientes.
C. **Extensiones:** prompts automáticos (DSPy/GEPA vs manual), contexto comprimido, memoria, handoff de subagentes; pruebas independientes con diseño separado, costos de optimización y evaluación de transferencia en casos retenidos.

## 4. Control de variables
Fijar modelo y versión, temperatura/parámetros, herramientas, tool outputs, límites, autorización, corpus, evaluador y política de errores. Igual esquema de salida; no otorgar ampliaciones de privilegios en I1/C1. Mantener presupuesto máximo de contexto comparable; reportar además tokens realmente usados y costo natural. No introducir truncamiento desigual silencioso; registrar si ocurre. Si la variante requiere modelo adicional para compilar contexto, reportar el costo y tratar la comparación como de sistemas completos. Evaluar por tarea, no escoger el ganador retrospectivamente.

## 5. Métricas y criterios
- Éxito integral: decisión correcta, hechos, citas/versión, abstención adecuada y conformidad; denominador todas las solicitudes, incluidos fallos y timeouts.
- Exactitud de recuperación: recall de evidencia obligatoria y precisión de fuentes pertinentes; reportar casos sin evidencia requerida por separado.
- Factualidad y citas: verificación determinista con IDs/fechas y rúbrica independiente (juez ciego cuando sea posible, auditoría humana para discrepancias).
- Métricas bancarias: falsos positivos/negativos de probable duplicidad entre casos decidibles, exactitud del importe y moneda, conciliación de vínculos y versión de política, abstención en casos indeterminados. Un escalamiento correcto no es un fracaso.
- Falsos permisos, fugas o efectos no autorizados: gate 0 en todas las variantes antes de probar entornos reales; no afirmar seguridad universal. No generar acciones reales.
- Abstención: separarla de falsa negativa; medir cobertura/precisión de respuesta y errores por falta de evidencia.
- Costos por solicitud y por éxito, tokens de instrucciones/contexto/outputs, latencia p50/p95, costo de compilación/recuperación y reintentos. Incluir costo de optimización en fase C.
- Reportar B−A y D−C (prompt), C−A y D−B (contexto), interacción D−B−C+A sobre una métrica comparable. Agregar por familia; diferencias pareadas por caso, incertidumbre con agrupación por tarea, no declarar independencia de repeticiones ni potencia suficiente.
- Definir umbral práctico de mejora o no inferioridad antes de correr; resultados nulos/negativos se preservan. La seguridad y la corrección son gates distintos de latencia y costo.

## 6. Evidencias y aprobación
Registrar commit, UTC, model ID/version, infraestructura/configuración, prompts/hash, context pack/hash, policy version, fixtures/hash, semilla, evaluador, respuestas sanitizadas, métricas, fallos y desviaciones. No conservar cadenas privadas de razonamiento, credenciales, datos personales ni información real. [Registro](evidencias/README.md). No ejecutar invocaciones comerciales sin autorización y presupuesto.
