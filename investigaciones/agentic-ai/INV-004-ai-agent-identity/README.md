# INV-004 — AI Agent Identity: identidad, autoridad y delegación efímera

**Corte:** 2026-12-23 (America/Lima) · **Autor/línea:** Julio César Córdova Díaz — Data & AI  
**Estado:** INVESTIGACIÓN documental ampliada; protocolo v0.2 y primera prueba funcional ejecutada en simulador local; interoperabilidad real pendiente.  
**Origen:** radar 2027 y [INV-001: arquitecturas agénticas adaptativas](../INV-001-arquitecturas-agenticas-adaptativas/README.md). Complementa [INV-003: AI Context Platforms](../INV-003-ai-context-platforms/README.md).  
**Pregunta editorial:** «Tu agente tiene contrato, pero ¿tiene identidad?»

## Resumen ejecutivo

Crear un subagente para una tarea de 120 segundos plantea un problema de seguridad distinto del de elegir un modelo, una skill o una topología: ¿cómo demostrar qué instancia realmente actuó, en nombre de quién, bajo qué mandato, sobre qué recurso y hasta cuándo? La identidad no es un nombre en el prompt ni una etiqueta de observabilidad. Es una afirmación verificable, emitida por una autoridad de confianza y vinculada a un contexto de ejecución. La autorización decide si una acción concreta está permitida; debe comprobarse fuera del LLM.

**Pregunta central:** ¿qué patrón de identidad y autorización permite que un subagente instanciado en runtime ejecute una tarea delegada con mínimo privilegio, trazabilidad independiente y retiro verificable, sin que sea necesario crear una cuenta IAM permanente por cada invocación?

**Hipótesis propias (a validar):**
- H1. Vincular una instancia verificable a un contrato y concesión acotada mejora atribución y aislamiento frente a credenciales compartidas.
- H2. Una identidad estable por tipo de agente más autorización efímera por ejecución puede ser suficiente bajo un broker/runtime confiable; una identidad criptográfica independiente por instancia podría aportar aislamiento adicional si los workers cruzan fronteras de confianza.
- H3. Expirar el token no equivale a terminar la autoridad; evaluar revocación activa, propagación y acciones en curso.
- H4. Una identidad diferenciada sin autorización contextual ni cierre verificable no resuelve el riesgo de agencia excesiva.

## 1. Señales de mercado verificadas al corte

| Fuente | Evidencia documental | Estado / límite |
|---|---|---|
| Microsoft Security, 3-dic-2026 | Microsoft Entra Agent ID para agentes locales descubiertos (inicialmente GitHub Copilot CLI y Claude Code); firewall MCP para limitar destinos y capacidades | Ambas capacidades en preview; no implica una identidad por cada subagente in-process [R01–R02] |
| AWS IAM, 1-dic-2026 | Identidades verificables asociadas a roles, con atestación de la plataforma; esquema SPIFFE y credenciales de vida corta (JWT/X.509 según configuración); identidad en políticas y CloudTrail | Preview en EKS, AgentCore Runtime y Gateway; no equivale a permisos autónomamente heredados ni a revocación inmediata [R03–R04] |
| Google Cloud, documentación consultada 23-dic-2026 | Identidad de agente basada en SPIFFE, ligada al recurso alojador; principal IAM propio; distingue identidades de usuario, agente y delegada | No presume granularidad por worker lógico; borrar el recurso no elimina bindings IAM residuales [R05–R06] |
| Gartner, 2-dic-2026 | Pronostica que en 2028 el 25 % de las brechas empresariales será atribuible al abuso de agentes de IA | Predicción, no tasa observada ni resultado experimental [R07] |
| OpenID Foundation, 24-nov-2026 | Nuevo grupo Agent Auth (AAuth), orientado a identidad de actor/principal, autorización, delegación, supervisión y ciclo de vida | Grupo de trabajo; no estándar final ni interoperabilidad demostrada [R08] |
| OWASP Agentic Top 10 2026 | ASI03 identifica riesgos de abuso de identidad y privilegios, incluido contexto y delegación | Taxonomía de riesgo, no cuantificación de incidentes [R09] |

Un patrón común es separar identidad, autenticación y autorización. La convergencia SPIFFE es relevante para portabilidad, pero no prueba que los proveedores implementen las mismas semánticas de contrato, delegación o revocación. Comparar mediante pruebas, no por la lista de funciones.

## 2. Modelo conceptual: no confundir seis elementos

| Elemento | Pregunta que responde | Ejemplo sintético |
|---|---|---|
| Principal de negocio | ¿En nombre de qué persona/organización se solicita? | Área de compras autorizada |
| Identidad lógica del agente | ¿Qué capacidad/version está registrada? | comparador-proveedores v1 |
| Identidad de instancia/workload | ¿Qué ejecución o entorno es quien realmente llama? | identificador atestado del worker |
| Contrato | ¿Cuál es el encargo, límites, contexto y resultado esperado? | evaluar cotizaciones ficticias |
| Concesión de autoridad | ¿Qué acciones, recursos y vigencia autoriza la política? | leer 12 cotizaciones, máximo 120 s |
| Credencial | ¿Cómo prueba su identidad/autoridad ante un receptor? | token con audiencia limitada o certificado de corta duración |

Un agent_id generado por el orquestador permite correlación, pero no prueba criptográfica por sí solo. La identidad estable (nombre de capacidad) puede sobrevivir a una ejecución; la instancia, su concesión y credenciales terminan. En un proceso que alberga múltiples subagentes, la identidad del contenedor no demuestra cuál contexto lógico inició una llamada: para diferenciarlo se requiere mediación de confianza, atribución emitida por el runtime y aislamiento apropiado. Si el worker puede leer credenciales de otro o hacer llamadas directas al recurso, un identificador independiente no basta.

## 3. Propuesta propia: Ephemeral Agent Identity Lifecycle (EAIL, nombre de trabajo)

No es un estándar ni funcionalidad de proveedor. Extiende los seis pasos propuestos inicialmente con verificación explícita del cierre.

| Paso | Acción | Evidencia esperada |
|---|---|---|
| 1. Crear | Agent Factory instancia desde plantilla autorizada y asigna run e instance IDs; aún sin acceso externo | origen, versión, evento de creación |
| 2. Atestar | Runtime/issuer verifica workload y vincula identidad a instancia o sesión intermediada | issuer, subject, vínculo verificable |
| 3. Vincular mandato | Validar contrato inmutable/versionado, sponsor, padre y solicitud original; preservar hash y cadena | contract_id/hash, padre, principal, política |
| 4. Autorizar | Intersectar mandato, permisos delegables vigentes, política del recurso/organización y consentimiento requerido; emitir concesión mínima | decisión, recurso, operación, audiencia, expiración |
| 5. Ejecutar y vigilar | PROXI/PEP valida cada acción y el recurso comprueba autoridad, incluyendo cambios de política; telemetría correlacionada | allow/deny, razón, traza, resultado |
| 6. Terminar y revocar | Cerrar concesión, bloquear nuevas llamadas, detener renovaciones, cancelar cola/hijos, retirar credenciales y destruir entorno temporal según política | motivos y tiempos de cierre/revocación |
| 7. Verificar retiro | Confirmar denegación en cada receptor alcanzable, conciliar operaciones en curso, eliminar bindings huérfanos y conservar evidencia autorizada | pruebas de rechazo y cierre, incidentes pendientes |

Estados propuestos: REQUESTED → VALIDATED → ATTESTED → ACTIVE → TERMINATING → REVOKED → CLOSED_VERIFIED. Adicionalmente FAILED/QUARANTINED. Toda falla durante emisión o cierre debe activar denegación y reconciliación; no marcar CLOSED_VERIFIED si falta prueba. El TTL de 120 s es ilustrativo, no recomendado universalmente. Debe acotarse por tiempo de tarea, mandato, vigencia de la autoridad delegable y riesgo. Renovación y tokens de descendientes no deben superar ese límite salvo una nueva aprobación válida. Identidad, credencial y concesión tienen ciclos distintos.

## 4. Arquitectura de referencia agnóstica (propuesta)

```mermaid
flowchart TD
    U[Principal y solicitud autorizada] --> M[Master / Orchestrator]
    M --> F[Agent Factory]
    M --> C[Agent Contract versionado]
    C --> P[Policy Decision Point]
    F --> A[Runtime: instancia aislada]
    A --> I[Issuer / broker: atestación]
    P --> I
    I --> G[Concesión por tarea]
    A --> X[PROXI / Policy Enforcement Point]
    G --> X
    P --> X
    X --> T[Herramienta MCP o API]
    T --> R[Recurso: control propio]
    L[Lifecycle Manager y registro activo] --> I
    L --> X
    L --> F
    X --> O[Auditoría correlacionada]
    R --> O
    L --> O
```

- **Agent Factory** crea; no emite privilegios. **Agent Registry** conserva plantilla, versión, ownership y capacidades elegibles.
- **Agent Contract** describe el mandato; su firma/hash no sustituye autorización. El plano de control confiable aprueba y registra la versión, no el texto generado por el agente.
- **Issuer/broker** emite o intercambia credenciales solo tras verificar runtime, mandato y decisión de política. Secretos/claves permanecen en broker/runtime seguro, jamás en prompt, memoria del LLM ni logs de aplicación.
- **PROXI** es el punto de aplicación de políticas (PEP), no la identidad. Debe impedir rutas de herramientas alternativas y reevaluar operaciones sensibles, con comprobación efectiva del recurso. Política dinámica, denegación por defecto, validación de audiencia, identidad, recurso, acción, expiración y estado de revocación; aprobar efectos irreversibles cuando corresponda.
- **Lifecycle Manager** controla expiración, cancelación transitiva, reconciliación y limpieza, no solo destrucción del proceso.
- **A2A y MCP** aportan interoperabilidad de interacción, no confianza implícita, ni autorización universal. Especificar identidad de actor y principal sin reenviar indiscriminadamente tokens entre recursos.
- **AI Context Platforms** aportan semántica y vigencia al contexto; no otorgan autoridad. Una decisión de negocio y el derecho de actuar son controles distintos.

Regla de diseño ilustrativa: autoridad hijo ⊆ conjunto delegable del padre, además intersectado con contrato, política del recurso vigente y consentimiento autorizado. Un padre con acceso amplio no puede conceder automáticamente todo su acceso. El recurso final controla también la operación. Para efectos sensibles, evitar desfasajes entre validación y aplicación usando decisión al momento del commit o mecanismos transaccionales adecuados; si una acción previa fue confirmada, revocación no la deshace por sí sola.

## 5. Registro ilustrativo de la relación identidad–contrato

```json
{
  "run_id": "synthetic-run-001",
  "agent_template_id": "supplier-compare-v1",
  "instance_id": "worker-001",
  "parent_instance_id": "master-001",
  "principal_ref": "synthetic-procurement-role",
  "sponsor_ref": "synthetic-business-owner",
  "contract_id": "contract-001",
  "contract_version": 1,
  "contract_hash": "placeholder-computed-by-control-plane",
  "issuer_ref": "trusted-test-broker",
  "subject_ref": "verified-instance-reference",
  "grant_id": "grant-001",
  "allowed_actions": ["quote.read", "comparison.write_draft"],
  "resource_scope": ["synthetic-procurement-case-001"],
  "audience": "synthetic-procurement-api",
  "lease_seconds": 120,
  "delegation_allowed": false,
  "policy_version": "synthetic-policy-v1",
  "state": "ACTIVE"
}
```

Metadatos de control ilustrativos; no un JWT, API, esquema oficial ni artefacto ejecutado. La concesión de comparación permite guardar un borrador, no emitir una orden, modificar datos maestros ni pagar. Para una implementación OAuth, RFC 8693 admite intercambio y representación de delegación; el actor actual y la información histórica no son intercambiables a efectos de autorización [R10]. SPIFFE permite afirmar identidad de workloads y DPoP puede ligar tokens al presentador en escenarios compatibles [R11–R12]. Para MCP sobre HTTP, la especificación consultada exige validar tokens destinados al receptor [R13]. RFC 7009 reconoce posibles retrasos de propagación en la revocación [R14].

## 6. Plan de estudio

- Comparar identidad compartida, identidad estable con concesiones por tarea, y credencial/identidad por instancia bajo controles equivalentes, además de una comparación separada de efectos del contract gate. Comparar costo de emisión, revocación, atribución, escala y latencia.
- Probar alcance mínimo, cruces de tenant, autorización por recurso, identidad no verificable, delegación indebida, tiempo/expiración, cierre, aislamiento de llamadas, concurrencia y fallas de control.
- Empezar en sandbox local determinista, datos sintéticos, sin LLM ni llamadas comerciales; distinguir simulación de prueba real de proveedor. Luego estudiar Entra, AWS y Google con aprobación de presupuesto y entorno.
- No asumir que crear muchos objetos IAM es la única solución: comparar modelo por plantilla + concesión por run frente a identidades aisladas por instancia.
- Evaluar el valor para compras, conciliación, datos, atención y software agéntico. Para casos con consecuencias reales, requerir autorización externa y simulación previa.

[Referencias y afirmaciones](referencias.md) · [Protocolo experimental](../../../experimentos/INV-004/protocolo.md) · [Registro de evidencias](../../../experimentos/INV-004/evidencias/README.md).

## 7. Actualización: prueba funcional local (23-dic-2026)

El [protocolo operativo v0.2](../../../experimentos/INV-004/protocolo-v0.2.md) incorpora AIMS (Internet-Draft del IETF, no estándar final), AuthZEN Authorization API 1.0 (final), COAZ-MCP (borrador de grupo), SPIRE y RFC 7662. Se documentan fronteras de confianza, fixtures y oráculo fijados antes del run.

[Primer run INV004-LOCAL-20261223-001](../../../experimentos/INV-004/evidencias/INV004-LOCAL-20261223-001/README.md): 4 tratamientos × 24 casos × 3 repeticiones = 288 corridas reales de simulación local. A0: 48/54 efectos no autorizados, 18/18 legítimos. A, B y C: cada uno 0/54 efectos no autorizados, 18/18 legítimos, 72/72 coincidencias. C modela una identidad independiente pero no implementa atestación criptográfica; A/B/C comparten el mismo motor y runtime de confianza. El resultado apoya consistencia funcional del control externo en este modelo; no demuestra equivalencia de seguridad, eficacia comercial ni generalización. No hay prueba de aislamiento real, latencia de revocación distribuida o cloud.

**Estado real:** harness y evidencia local registrados; sin infraestructura comercial ni consumo de LLM. Próximo paso: diseñar un segundo ensayo de fronteras reales de laboratorio y revocación activa, más revisión independiente. No modificar otros repositorios. 
