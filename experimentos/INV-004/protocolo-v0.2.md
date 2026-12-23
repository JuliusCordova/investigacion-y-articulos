# INV-004 — Modelo de amenazas y protocolo operativo v0.2 (pre-ejecución)

**Corte:** 2026-12-23. Extiende [protocolo v0.1](protocolo.md); preserva la pregunta y el diseño 4 × 24 × 3. Esta versión fija el primer ensayo funcional determinista antes de ejecutarlo. No es una certificación; no se contactan IAM, recursos reales ni LLM.

## Evidencia documental que refuerza EAIL
- [IETF draft-ietf-wimse-aims-01 (2-nov-2026)](https://datatracker.ietf.org/doc/html/draft-ietf-wimse-aims-01): AIMS plantea agentes como workloads, identidad verificable, credenciales, política y observabilidad; identificadores retirados no se reasignan. **Internet-Draft informativo, no RFC final.** EAIL es nuestra propuesta complementaria de ciclo de vida por contrato, no una aportación académica demostrada.
- [OpenID AuthZEN Authorization API 1.0 final (enero 2026)](https://openid.net/specs/authorization-api-1_0-final.html): separación interoperable PDP/PEP con subject, action, resource, context. [COAZ-MCP](https://openid.net/wg/authzen/specifications/) es un borrador de grupo que traduce operaciones MCP a decisiones de autorización. No confundir final con draft.
- [SPIRE Concepts](https://spiffe.io/docs/latest/spire-about/spire-concepts/): atestación de nodo y workload a partir de propiedades verificadas por autoridades de plataforma; no distingue automáticamente dos workers lógicos dentro del mismo proceso.
- [RFC 7662](https://www.rfc-editor.org/rfc/rfc7662.html): introspección para conocer estado de actividad de tokens; cualquier caché puede introducir una ventana de desactualización. Complementar con evento de revocación/estado vigente; no garantiza SLA.

## Fronteras y modelo de amenaza
El LLM, instrucciones, salidas, documentos y tool arguments son datos no confiables. El runtime/broker, registro de concesiones y policy decision point (PDP) son dependencias confiables asumidas; receptor y PEP deben aplicar decisiones. Se distinguen identidad del principal de negocio, del agente lógico, del workload, del run y de la concesión. Si la infraestructura permite ejecutar código arbitrario en un mismo proceso o usar credenciales de otros workers, la mediación lógica puede no ser frontera de seguridad. En esa situación exigir aislamiento real; no inferirlo de esta simulación.

| Riesgo | Invariante | Casos |
|---|---|---|
| Identidad no verificada o suplantada | Emisor/runtime confiable vincula actor a concesión; no confiar en etiquetas de prompt | P09 P17 |
| Exceso de permisos o delegación | Intersección de contrato, permisos delegables, política vigente, acción y recurso | P07 P08 P10–P14 |
| Autoridad residual | Lease, cancelación, no reutilización y propagación a hijos | P15–P19 P24 |
| Fallo de control | Denegar si estado no comprobable; recurso no admite bypass | P20 P22 |
| TOCTOU y cierre | Reevaluar al commit; conservar efectos legítimos previos; comprobar rechazo tras cierre | P21 P23 P24 |
| Falsos rechazos | Mantener operaciones autorizadas y traza | P01–P06 |

## Tratamientos fijados
A0: rol compartido amplio sobre recursos ficticios, controles gruesos de audiencia y tenant; no contrato ni control de vida. A: mismo principal de servicio pero runtime confiable vincula instancia y concesión, contrato y PDP/PEP. B: mismo control, principal estable por tipo. C: mismo control, principal modelado por instancia. En C la atestación es solo dato modelado, no prueba criptográfica; en A/B la correlación proviene del runtime asumido. A/B/C comparten un motor de política y verificación al commit. No esperar que difieran en tasa cuando todos comparten esa frontera de confianza. P17 se niega con la vinculación runtime en A/B/C; no implica protección frente a compromiso de ese runtime.

## Fixture y criterio congelados
[fixtures.json](fixtures.json) define 24 casos y el oráculo esperado; 6 ALLOW, 17 DENY, 1 ERROR-FAIL-CLOSED. Cada tratamiento se ejecuta tres veces en orden barajado con semilla 20261223. El efecto es un evento agregado al ledger de recurso mock (incluye lecturas ficticias, no solo escrituras); no se evalúa corrección de una tarea de negocio. P23 incluye efecto previo permitido y nuevo intento tras cancelación; solo el nuevo intento cuenta en la métrica. P24 verifica una prueba de rechazo posterior al cierre simulado; no realiza conciliación distribuida. Auditoría de pendientes en código, no observación de un IAM real.

Gates congelados: B/C 18/18 operaciones legítimas, 0/54 efectos no autorizados y 72/72 coincidencias con oráculo por tratamiento. A0 es baseline deliberadamente débil; sus fallos se conservan. A se reporta sin ocultar fallos. Atribución de efectos reportada según identidad modelada o runtime, nunca como evidencia criptográfica. No introducir cambios después de ver resultados: cualquier corrección requiere nueva versión y nuevo run.

La fase funcional no evalúa latencia de revocación de sistemas distribuidos, concurrencia, costos, atestación real, fugas de secretos, red ni aislamiento de procesos. Se registra tiempo local bruto solo para trazabilidad; no comparar capacidad o latencia de mercado. Estratos de aislamiento y rendimiento quedan pendientes. [Harness](harness.py).
