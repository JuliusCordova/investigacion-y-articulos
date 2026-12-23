# INV-004 — Referencias y matriz de afirmaciones

**Consulta:** 2026-12-23 (America/Lima). Las páginas dinámicas pueden cambiar. Para un ensayo de proveedor, fijar versión, fecha, región, licencia y estado comercial. Los anuncios no son evidencia independiente ni medición propia.

| ID | Fuente primaria / fecha o versión | Hallazgo verificado | Límite |
|---|---|---|---|
| R01 | [Microsoft Security Blog, 3-dic-2026](https://www.microsoft.com/en-us/security/blog/2026/12/03/whats-new-in-microsoft-security-december-2026/) | Asignación Entra Agent ID a agentes locales detectados, inicialmente Copilot CLI y Claude Code; firewall MCP con control de servidores y herramientas | Preview en ambas; identidad distinta de usuario no implica identidad por invocación |
| R02 | [Microsoft Learn: Agent identity blueprints](https://learn.microsoft.com/en-us/entra/agent-id/identity-platform/agent-blueprint) | Blueprint como plantilla; modos single/multi-instance en preview; identidades pueden tener permisos distintos | Diferenciar objeto persistente, token y sesión; no extrapolar SLA |
| R03 | [AWS What's New, 1-dic-2026](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-iam-agent-workload-identity/) | Identidad de agente/workload, atestación, credenciales cortas y atribución en CloudTrail; se apoya en roles | Preview; compatibilidad EKS, AgentCore Runtime y Gateway indicada por AWS |
| R04 | [AWS IAM User Guide: Agent and workload identity](https://docs.aws.amazon.com/us_en/IAM/latest/UserGuide/agent-workload-identity.html) | Separa rol de identidad; plantillas de nombres por hechos atestados; JWT-SVID, X.509-SVID o sesiones IAM según esquema/configuración | La renovación de credencial no modifica necesariamente ID; verificar granuralidad por worker y propagación |
| R05 | [Google Cloud: Agent Identity overview](https://docs.cloud.google.com/gemini/platform/govern/agent-identity-overview?hl=en) | Identidad SPIFFE asociada al recurso alojador; principal IAM; nuevos IDs al redeploy por reemplazo de recurso; bindings previos deben limpiarse | Documentación de recurso alojado; no prueba identidad individual por agente lógico en el mismo proceso |
| R06 | [Google Cloud: Set up the environment](https://docs.cloud.google.com/gemini/platform/build/runtime/setup?hl=en) | Identidad de agente individual en Agent Runtime; alternativa de cuentas de servicio y riesgo de identidad compartida | Comprobar disponibilidad, requerimientos, granularidad y límites en entorno autorizado |
| R07 | [Gartner: AI Agent Identity Launches Next Phase of Identity Security, 2-dic-2026](https://www.gartner.com/en/articles/ai-agent-identity) | Pronóstico a 2028: 25 % de brechas empresariales atribuibles al abuso de agentes de IA | Predicción del analista, no porcentaje observado; no inferir probabilidad para un agente concreto |
| R08 | [OpenID Foundation: AAuth WG, 24-nov-2026](https://openid.net/announcing-the-agent-auth-aauth-working-group/) y [charter](https://openid.net/wg/aauth/charter/) | Desarrollo de especificaciones de identidad de agentes y personas, autorización, supervisión, delegación y ciclo de vida | Grupo recién anunciado; borradores iniciales candidatos, no especificación ratificada |
| R09 | [OWASP 2026, ASI03: Identity and Privilege Abuse](https://genai.owasp.org/agentic-applications-2026/asi03-identity-and-privilege-abuse/) | Riesgos por delegación, privilegios heredados, identidades no verificadas y autoridad desactualizada | Taxonomía de riesgo, no frecuencia estadística |
| R10 | [IETF RFC 8693, OAuth 2.0 Token Exchange, enero 2020](https://www.rfc-editor.org/rfc/rfc8693.html) | Intercambio de tokens, delegación y actor; sección 4.1 distingue actor actual de actores previos informativos | No garantiza reducción de scopes, revocación transitiva o contrato; requiere política STS y recurso |
| R11 | [SPIFFE Overview](https://spiffe.io/docs/latest/spiffe-about/overview/) | Estándares abiertos para identidad verificable de software en entornos distribuidos | Autenticación de workload no demuestra identidad de agente lógico sin vínculo confiable |
| R12 | [IETF RFC 9449, DPoP, septiembre 2023](https://www.rfc-editor.org/rfc/rfc9449.html) | Ligadura OAuth al presentador mediante prueba de posesión, con controles contra repetición | Requiere soporte de componentes y protección de clave; no sustituye autorización |
| R13 | [MCP Authorization, especificación 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization) | Control de audiencia para tokens del servidor MCP y recomendaciones para almacenamiento y duración corta | Versión fijada para referencia; no resuelve identidad por sesión ni revocación de todos los sistemas por sí sola |
| R14 | [IETF RFC 7009, OAuth Token Revocation, agosto 2013](https://www.rfc-editor.org/rfc/rfc7009.html) | Revocación con posibles retrasos de propagación; efecto sobre tokens relacionados depende de políticas | No equivale a detener acciones en curso; evidencia en el recurso |
| R15 | [Microsoft Learn: Disable agent identities in your tenant](https://learn.microsoft.com/en-us/entra/agent-id/disable-agent-identities?tabs=microsoft-entra-admin-center) | Deshabilitación de agente/blueprint y políticas para bloquear emisión | No inferir invalidación instantánea de todas las credenciales emitidas |

## Afirmaciones editoriales autorizadas por la revisión documental

- «Microsoft y AWS han anunciado nuevas capacidades en preview para diferenciar identidades agénticas y controlar su acceso». Separar los productos y sus ámbitos específicos (R01–R04).
- «Google Cloud documenta identidades basadas en SPIFFE ligadas a recursos alojadores; los permisos IAM residuales requieren limpieza» (R05).
- «Gartner proyecta para 2028 un 25 % de brechas empresariales vinculadas al abuso de agentes» (R07). No presentar como hecho consumado.
- «OpenID Foundation está trabajando en especificaciones de autorización agéntica» (R08); no afirmar que AAuth sea estándar consolidado.
- «La identidad responde quién llama; un contratante y un control de autorización externo determinan qué se permite». Síntesis propia sustentada por R01–R15.
- «Ephemeral Agent Identity Lifecycle» es una propuesta de esta línea de investigación, no descubrimiento, estándar o producto probado. No afirmar novedad académica sin revisión adicional.

## Próxima revisión bibliográfica

Profundizar estándares, IETF/Workload Identity in Multi-System Environments (WIMSE), SPIFFE/SPIRE y federación, avances AAuth, AuthZEN y A2A, semántica de revocación de proveedores, papers peer-reviewed sobre autorización y delegación multiagente, modelos de amenaza y resultados experimentales independientes. Rastrear cambios de disponibilidad y evidencia con fechas y versiones.
