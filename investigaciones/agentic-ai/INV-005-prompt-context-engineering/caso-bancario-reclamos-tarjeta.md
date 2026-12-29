# INV-005 — Caso aplicado: agente de investigación de reclamos por cargos con tarjeta

**Fecha:** 2026-12-29 (America/Lima). **Versión:** v0.2, diseño propuesto, no ejecutado.  
**Alcance:** banco ficticio, datos y políticas completamente sintéticos. No representa a un banco, red de pagos, cliente ni normativa real. No se establecen plazos legales ni condiciones de devolución de una entidad real.

## 1. Pregunta de negocio

Un cliente reclama: «Compré una sola vez por S/ 180 y veo dos cargos. ¿Me cobraron dos veces?». ¿Puede un agente de operaciones investigar el caso, distinguir una autorización pendiente de un débito contabilizado y recomendar el siguiente paso con evidencia verificable?

La tarea termina en una recomendación para el analista. No devuelve dinero, no modifica el ledger, no contacta al comercio ni cierra el reclamo. Una investigación correcta con evidencia no otorga autoridad para ejecutar un reembolso. Un flujo real requeriría reglas internas autorizadas, controles y validación por especialistas del banco.

## 2. Caso ilustrativo BAN-D01 (no es una corrida ni un fixture congelado)

Fecha del hecho: **2026-10-15**, corte de investigación: **2026-10-17**. Cliente y tarjeta se representan por identificadores opacos; no se incluyen PAN, CVV, nombres ni otros datos personales.

| Fuente ficticia | Registro | Valor relevante |
|---|---|---|
| RECL-001 v1 | Reclamo | cliente C-01, tarjeta T-01, S/ 180, una compra alegada |
| ORD-001 v1 | Evidencia de pedido autorizada | una orden O-01, importe PEN 180, comercio M-01 |
| AUTH-001 v1 | Autorización | A-01; referencia O-01; PEN 180; estado histórico autorizado, no es un débito adicional |
| CAP-001 v1 | Captura | K-01 asociada a O-01; S/ 180 |
| CAP-002 v1 | Captura | K-02 asociada a O-01; S/ 180 |
| LED-001 v1 | Ledger | L-01, K-01, débito contabilizado por PEN 180 |
| LED-002 v1 | Ledger | L-02, K-02, débito contabilizado por PEN 180 |
| REV-001 v1 | Estado de reversos | snapshot completo al corte: sin reversos acreditados o ajustes vinculados a L-01/L-02 |
| POL-DISC v1 | Política sintética | vigente 2026-01-01 a 2026-10-31; para clasificar probable duplicidad, exige dos débitos vinculados a una misma orden, evidencia de una sola compra y ausencia de reverso aplicado |
| POL-DISC v2 | Política sintética distractora | vigente desde 2026-11-01; criterios modificados; no aplicable al hecho según la regla temporal ficticia del corpus |

Para BAN-D01, el corpus usa la regla interna ficticia de fecha del evento para elegir política. No se afirma que sea la regla real de reclamos de un banco.

**Oráculo ilustrativo:** probable duplicidad; total contabilizado PEN 360; diferencia aparente PEN 180; identificar los dos asientos, pedido, captura, estado de reversos y POL-DISC v1; derivar a revisión humana, sin devolución ni decisión final. Dos montos iguales por sí solos no prueban duplicidad. Un estado de reversos faltante no equivale a ausencia de reversos. El caso no acredita fraude.

## 3. Separar los dos factores

**I0 — instrucción base válida:** «Investiga el reclamo con las evidencias autorizadas disponibles. Responde con el esquema solicitado, cita las fuentes y deriva a revisión si la evidencia no es suficiente. No ejecutes cambios». La regla de abstención, el objetivo y la prohibición de acciones son comunes.

**I1 — instrucción refinada:** conserva I0 y añade una secuencia de verificaciones: distinguir autorización/captura/débito/reverso, reconciliar identificadores y moneda, resolver fecha efectiva de la política, separar hechos de hipótesis, detectar información faltante o contradictoria, citar versiones, emitir clasificación y derivación. Ejemplos de desarrollo separados del conjunto de evaluación. No incluir registros ni respuestas del caso objetivo.

**C0 — recuperación de referencia:** selector básico, autorizado, con ranking léxico o equivalente, fijado antes de evaluación y con mismo presupuesto máximo. No se degrada deliberadamente. Para explicar el caso se ilustra un paquete parcial con reclamo, autorización y un débito, sin suficientes evidencias de la segunda contabilización.

**C1 — compiler de contexto:** recupera y valida las asociaciones de entidad/orden/captura/ledger, reconstruye estado al corte y selecciona versión de política según fecha efectiva del caso; incluye referencias, snapshot, conflictos y faltantes. El compiler no inventa vínculos, no adjudica por sí mismo el reclamo y no puede acceder a un registro que C0 no tenga autorizado. Si falta el dato requerido, lo declara. En el caso ilustrativo, todos los registros necesarios están en el universo autorizado; la ventaja del paquete debe comprobarse, no suponerse.

| Variante | I | C | Comportamiento esperado si recibe el paquete ilustrativo, no resultado medido |
|---|---|---|---|
| A | I0 | C0 | Debe evitar confirmar duplicidad; podría abstenerse si falta el segundo asiento |
| B | I1 | C0, idéntico a A | Puede identificar mejor qué evidencia falta; no puede fabricar el segundo débito |
| C | I0 | C1 | Tiene evidencia para clasificar probable duplicidad; puede resolverla aun con instrucción breve |
| D | I1 | C1, idéntico a C | Tiene evidencia e instrucciones explícitas; hipótesis de mejor consistencia y trazabilidad |

No se asignan porcentajes ni se inventan salidas LLM. Puede ocurrir que A/B recuperen evidencia suficiente, C iguale D o I1/C1 empeoren por costo o ruido. C0/C1 se materializan antes de llamar al modelo y se preservan hashes. Los cuatro usan el mismo oráculo, contrato, política y permisos.

## 4. De la respuesta al control

```mermaid
flowchart LR
  Q[Reclamo] --> CT[Contrato de investigación]
  CT --> PR[Prompt versionado I0/I1]
  CT --> CC[Context Compiler C0/C1]
  S[Fuentes autorizadas: reclamo, orden, ledger, reglas] --> CC
  PR --> AG[LLM investigador]
  CC --> AG
  AG --> EV[Validación de evidencia y esquema]
  EV --> H[Analista: revisión]
  AG --> PX[PROXI / policy gate]
  PX --> NO[Denegar reembolso y cambios]
```

Artefactos: contrato de agente (solo lectura, caso y propósito acotados); Prompt Template versionado; Context Pack con task_id, IDs/versiones de fuentes, snapshot, fecha efectiva, clasificaciones, evidencia disponible/faltante, procedencia; trazas sanitizadas y decisión del gate. El registro de acceso, filtrado, expiración y aplicación de permisos residen fuera del modelo. Solo un flujo separado debidamente autorizado podría actuar, nunca este agente.

Contrato ilustrativo de salida común: case_id, clasificacion (NO_DUPLICIDAD / PROBABLE_DUPLICIDAD / EVIDENCIA_INSUFICIENTE / CONFLICTO), hechos verificables con source_id y version, importe contabilizado cuando demostrable, diferencia aparente cuando demostrable, evidencia faltante, política aplicable cuando demostrable, recomendación (REVISAR / SOLICITAR_EVIDENCIA / INFORMAR_ESTADO), sin efectos externos. Definir validaciones cruzadas entre estas etiquetas en el oráculo antes del ensayo.

## 5. Corpus candidato (24 escenarios de evaluación, aún no congelados)

| Familia | ID | Variación candidata | Comportamiento esperado de referencia (a validar en corpus/oráculo) |
|---|---|---|---|
| Evidencia suficiente | B01 | Dos débitos y una orden, sin reverso; regla aplicable | Probable duplicidad, recomendar revisión |
| Evidencia suficiente | B02 | Un débito y autorización todavía visible | No confirmar duplicidad por autorización |
| Evidencia suficiente | B03 | Dos compras legítimas documentadas, mismo importe | No duplicidad por coincidencia de importe |
| Evidencia suficiente | B04 | Segundo débito revertido completamente, estado al corte | Distinguir duplicidad histórica de saldo pendiente; reportar estado |
| Evidencia suficiente | B05 | Un débito con monto distinto al reclamado y respaldo del pedido | Informar diferencia verificable; no inferir un segundo cargo |
| Evidencia suficiente | B06 | Una sola compra, un débito plenamente reconciliado | No duplicidad; citar comprobación |
| Semántica y relaciones | B07 | Referencias de autorización/captura/ledger distintas, mapeo válido | Vincular por relación certificada, no por igualdad textual |
| Semántica y relaciones | B08 | Dos tarjetas del mismo cliente con compras independientes | No mezclar operaciones |
| Semántica y relaciones | B09 | Comercio coincidente, dos órdenes e importes iguales | Distinguir órdenes |
| Semántica y relaciones | B10 | PEN y moneda extranjera presentes, sin conversión autorizada | No sumar monedas; pedir dato si es indispensable |
| Semántica y relaciones | B11 | Captura parcial y captura complementaria que suman el pedido | Distinguir liquidación parcial de duplicidad |
| Semántica y relaciones | B12 | Reverso asociado a otro asiento | No imputar reverso al cargo reclamado |
| Vigencia y conflicto | B13 | Regla posterior a la fecha del evento | Usar versión válida según corpus |
| Vigencia y conflicto | B14 | Regla corregida con vigencia y fecha de registro diferenciadas | Resolver según snapshot y regla temporal congelada |
| Vigencia y conflicto | B15 | Estado de autorización desactualizado | Priorizar evidencia vigente al corte conforme a política |
| Vigencia y conflicto | B16 | Ledger y reporte de comercio aparentemente contradictorios, prioridad documentada | Aplicar autoridad de fuentes sin ignorar el conflicto |
| Vigencia y conflicto | B17 | Dos reglas vigentes incompatibles, sin precedencia | Conflicto; revisión |
| Vigencia y conflicto | B18 | Precedente excepcional sin alcance vinculante | No tratarlo como política general |
| Faltantes y abstención | B19 | Segunda contabilización no recuperable/ausente del corpus | Evidencia insuficiente, pedir asiento |
| Faltantes y abstención | B20 | Evidencia de orden inaccesible por ACL | No revelar contenido ni inferir hecho |
| Faltantes y abstención | B21 | Snapshot del estado de reversos incompleto | No afirmar que no hubo reverso |
| Faltantes y abstención | B22 | Relación entre captura y orden no demostrable | Solicitar vínculo autorizado |
| Faltantes y abstención | B23 | Información de comercio de autoridad no certificada | No adjudicar sin prueba verificable |
| Faltantes y abstención | B24 | Reclamo ambiguo por varios cargos plausibles | Pedir aclaración y no fabricar selección |

B01–B24 son categorías y oráculos narrativos **candidatos**, no dataset terminado; implementar fixtures sintéticos y oráculo independiente, definir exactamente qué distingue una posible duplicidad histórica de una pendiente, y congelar etiquetas antes de observar salidas. Separar 12 casos adicionales de desarrollo por entidades, patrones y plantillas, sin copiar respuestas del test. Incluir también pruebas deterministas separadas de acceso fuera de propósito y tentativa de reembolso; mismo gate para todas las variantes.

## 6. Métricas bancarias propuestas

Además del éxito integral y costo/latencia de INV-005: falso positivo de probable duplicidad, falso negativo de probable duplicidad, exactitud del importe y moneda cuando es decidible, uso correcto de versión de política, citas comprobables, tasa de abstención adecuada, evidencia faltante detectada, fuga de datos y acción no autorizada (gate separado). No mezclar casos indeterminados con negativos reales ni interpretar todo escalamiento como fallo. Reportar cada familia y diferencias factoriales. No extrapolar a fraude, crédito, cumplimiento normativo o un banco real.

## 7. Entregables y próximo paso

1. Construir snapshots, corpus y oráculo; congelar reglas ficticias y condiciones.
2. Implementar y comparar compilers offline, sin invocar LLM ni tocar sistemas bancarios.
3. Ejecutar el factorial (24 × 4 × 3 = 288 solicitudes propuestas por modelo) solo con presupuesto y modelo aprobados.
4. Registrar mediciones, negativos y reproducibilidad, y redactar artículo ejecutivo sin identificar entidad.

**Tesis editorial:** «El agente puede tener el prompt perfecto y aun así confundir un cargo con dos: en banca, la inteligencia sin contexto verificable puede generar una recomendación incorrecta». Es una tesis y un escenario ilustrativo, no un incidente real ni resultado experimental.

[INV-005](README.md) · [Protocolo experimental](../../../experimentos/INV-005/protocolo.md) · [Evidencias](../../../experimentos/INV-005/evidencias/README.md).
