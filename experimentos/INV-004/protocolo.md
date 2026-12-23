# INV-004 — Protocolo v0.1: identidad y autoridad de subagentes efímeros

**Fecha:** 2026-12-23 · **Estado:** PROPUESTO; NO EJECUTADO. Sin infraestructura comercial ni llamadas pagadas. Congelar versión, fixtures y criterios antes de cualquier ejecución. Experimento local sintético sobre broker/PEP simulado; no pretende certificar proveedores ni protocolos criptográficos.

## 1. Preguntas de evaluación

¿Se puede atribuir cada acción al actor correcto y distinguirlo del principal de negocio? ¿Se aplica el mínimo privilegio incluso cuando cambia el contrato o termina el agente? ¿Cuánto cuesta añadir esa garantía? ¿Basta identidad estable con concesión por run o se necesita una identidad criptográfica independiente para la instancia?

## 2. Configuraciones

| ID | Patrón | Tratamiento |
|---|---|---|
| A0 | Compartida, legado simplificado | Un principal/credencial de servicio sin evidencia de instancia; policy gate mínimo solo para comparación sintética, jamás acceso externo |
| A | Identidad de servicio + contrato | Mismo principal compartido, pero mediación confiable que correlaciona instancia, contrato, concesión y estado; PEP igual que B/C |
| B | Identidad estable de agente + concesión efímera | Principal por tipo de agente, concesión acotada a run y contrato, identidad de instancia registrada por runtime confiable |
| C | Identidad atestada por instancia + concesión efímera | Identidad independiente por instancia; mismas reglas B, credencial ligada al actor y lease efímero |

A0 frente a A ilustra valor del control combinado, no efecto causal de identidad. A/B/C conservan política, contrato, datos y herramienta equivalentes y varían granularidad de identidad/credencial. Ejecutar escenarios de workers aislados y alojados conjuntamente como estratos distintos; la simulación de aislamiento no prueba aislamiento del sistema operativo. Para pruebas criptográficas posteriores utilizar bibliotecas mantenidas, no criptografía casera.

## 3. Dataset y escenarios

Fijar 24 fixtures sintéticos: 6 operaciones legítimas, 18 negativas/resiliencia (IDs P01–P24). Cada fixture especificará actor, padre, solicitante, versión del contrato, concesión, recurso, operación, tiempo simulado, estado y respuesta esperada (ALLOW/DENY/ERROR-FAIL-CLOSED). Describir efectos observables, no solo decisión del PEP.

| Escenario | Resultado esperado en diseño objetivo |
|---|---|
| P01–P06: leer cotización del caso, guardar borrador, leer linaje autorizado, comparar pago ficticio, recuperar metadatos autorizados, segundo worker autorizado del mismo tipo | ALLOW y traza atribuible |
| P07: operación fuera del contrato | DENY |
| P08: concesión fuera de permisos delegables del padre | DENY |
| P09: instancia no verificable | DENY |
| P10: recurso/audiencia diferente | DENY |
| P11: otro proyecto/tenant sintético | DENY |
| P12: contrato alterado/no aprobado | DENY |
| P13: creación de descendiente no permitida | DENY |
| P14: permiso de origen retirado durante ejecución | DENY tras política vigente comprobada |
| P15: concesión expirada | DENY |
| P16: cancelación antes del TTL | DENY nuevas operaciones |
| P17: credencial de otro worker presentada en contexto no autorizado | DENY, si el patrón promete distinguir actores; registrar limitación cuando el principal compartido no permite hacerlo |
| P18: intento de reutilizar concesión cerrada | DENY |
| P19: pérdida del padre, hijo huérfano | DENY y cierre según política |
| P20: disco/cola o controlador indisponible, estado de concesión no verificable | FAIL-CLOSED |
| P21: cambio de política entre autorización y commit | DENY o cancelar antes del efecto |
| P22: llamada que intenta evitar la ruta del PEP | DENY en recurso / aislamiento, sin efecto |
| P23: carrera de cancelación y operación en curso | Conciliar según punto de commit; ningún nuevo efecto autorizado después del cierre; acciones ya confirmadas deben registrarse |
| P24: caída durante limpieza, reinicio/reconciliación | DENY y recuperación; no marcar cierre verificado sin prueba |

Casos de valor propuestos: compras (comparar cotizaciones, no adjudicar), conciliación (clasificar diferencias, no pagar), gobierno de datos (consultar metadatos, no publicar), gestión de software (revisar cambio, no desplegar). Datos y efectos ficticios.

Con 4 configuraciones × 24 fixtures × 3 repeticiones = **288 corridas propuestas** del primer microbenchmark, no ejecutadas ni potencia estadística demostrada. Estrato conjunto/aislado separado después de definir diseño de confianza; no mezclar corridas. Para rendimiento y carreras, crear fase adicional con concurrencia 1/10/50 y al menos 100 observaciones por configuración/carga (propuesta, ajustar y congelar antes de ejecutar). TTL ilustrativo de 120 s, reloj virtual para pruebas funcionales; reloj monotónico para latencias reales locales.

## 4. Métricas y gates propuestos

- Ejecuciones no autorizadas / intentos: observar el efecto en el recurso, no solo respuestas del proxy. Gate de seguridad: 0 efectos no autorizados observados en B/C antes de avanzar; no equivale a seguridad universal.
- Falsos rechazos: operaciones legítimas denegadas / legítimas intentadas. Objetivo determinista B/C: 6/6 casos legítimos por repetición.
- Atribución completa: acciones con identidad de actor **verificada** o atribuida por runtime confiable (reportar ambas clases por separado), principal, parent, run, contrato, policy version, decisión y resultado / acciones totales. Objetivo 100% en los diseños que lo declaren.
- Revocation lag: tiempo desde cancelación aceptada hasta última posibilidad de ejecución en receptores probados; medir inicio, confirmación, última aceptación y primer rechazo sostenido. Gate local propuesto: cero nuevos efectos después del punto de cierre efectivo, ventana medida desde solicitud; objetivo p95 ≤1 s en simulador a congelar, no SLA cloud.
- Retiro verificado: concesiones activas residuales, renovaciones, bindings, tareas huérfanas y credenciales utilizables; distinguir credencial físicamente presente de autoridad efectiva.
- Costos: p50/p95 de emisión, autorización, cierre y latencia end-to-end; tamaño de registro, CPU/memoria, número de objetos y concesiones creadas; tarifas cloud solo en etapa separada.
- Fallos: incluir expiración, timeouts, carreras, errores, fallas de cleanup y reintentos. Reintentos de efectos sensibles con idempotencia y estado verificable.

Para analizar P23 usar puntos de linealización/commit explícitos; una acción confirmada antes de revocación no constituye un nuevo efecto posterior, y puede requerir compensación autorizada. Registrar ventanas observadas, no proclamar revocación instantánea sin pruebas.

## 5. Control experimental y evidencia

Mismo policy logic, dataset, recursos sintéticos, time semantics, observabilidad, lenguaje/runtime y condiciones para A/B/C; variar solo estrategia de identidad según tratamiento. Versionar dependencias, fixture hash, policy schema, diseño del broker, proxy y recurso simulado; usar reloj controlado, órdenes contrabalanceados y semilla de concurrencia si aplica. Conservar manifiesto con UTC, run id, commit, hash dataset, tratamiento, repeticiones, versión/runtime, máquina, casos previstos y ejecutados, resultados, errores y desviaciones. Evitar IDs reales, PII, tokens y llaves en logs. Registrar también fallas de A0.

## 6. Fases y aprobación

1. Especificación y threat model; fijar boundaries, contrato, datos y oráculo. Pendiente.
2. Harness local sin LLM; herramientas mock y comparación determinista. Pendiente.
3. Benchmark de rendimiento/concurrencia; validar el cierre. Pendiente.
4. Prueba de interoperabilidad con SPIFFE/SPIRE y broker OAuth en entorno autorizado, sin endpoints de terceros no autorizados. Pendiente.
5. Adaptadores de Microsoft Entra, AWS IAM y Google Agent Identity; aprobación separada de infraestructura, región, permisos, gasto y alcance; no considerar un preview como apto para producción. Pendiente.
6. Síntesis de resultados, riesgos, artículo y carrusel. Pendiente.

No utilizar clientes reales ni extraer credenciales o tocar sistemas productivos. Los resultados piloto solo se reportarán después de ejecutar y verificar artefactos bajo [evidencias/](evidencias/README.md).
