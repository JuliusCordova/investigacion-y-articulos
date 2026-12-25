# El agente se apagó. Su acceso, no. — borrador de LinkedIn

**INV-004 · 2026-12-25 · BORRADOR REVISABLE (no publicado).**  
Material: carrusel `Carrusel · El agente se apagó. Su acceso, no (1).pdf`, 17 láminas, revisado mediante extracción de texto. No se adjuntó el PDF al repositorio.

## Post

Un agente trabajó 120 segundos y se apagó. Su credencial podía seguir siendo válida durante 12 horas.

El agente terminó. Su acceso, no.

El ejemplo es ficticio, pero el riesgo es real. En 2023, Cloudflare dejó sin rotar cuatro credenciales que creía en desuso. 28 días después del incidente de Okta, los atacantes accedieron a Jira y Confluence utilizando credenciales comprometidas.

En la era de la IA agéntica, no basta con darle identidad a un agente. Hay que gobernar su autoridad desde que nace hasta que se retira.

En este artículo sigo a un agente de compras que debe comparar 12 cotizaciones:

→ Quién lo solicita y cómo verificamos su identidad.
→ Qué puede hacer, sobre qué recursos y hasta cuándo.
→ Qué sucede cuando intenta aprobar la compra sin autorización.
→ Cómo comprobamos que pierde su acceso al terminar.

En mi simulador local, un rol compartido sin control por tarea permitió 16 de 18 peticiones indebidas. Con autorización vinculada al contrato, ninguna pasó. Las seis operaciones legítimas funcionaron en ambos casos.

Son resultados de un escenario sintético, no de producción.

**Crear un agente es una capacidad tecnológica. Demostrar que su autoridad terminó es una capacidad de gobierno.**

Si mañana apagas uno de tus agentes, ¿quién puede demostrar que su acceso también terminó?

#AgenticAI #IdentitySecurity #AIGovernance #EnterpriseArchitecture

## Fuentes para primer comentario

- Cloudflare, informe del 1-feb-2024: https://blog.cloudflare.com/thanksgiving-2023-security-incident/
- AWS Security Blog, 4-dic-2026 (preview): https://aws.amazon.com/blogs/security/aws-iam-now-gives-each-ai-agent-and-workload-its-own-identity-preview/
- Evidencias del simulador INV-004: https://github.com/JuliusCordova/investigacion-y-articulos/tree/main/experimentos/INV-004/evidencias/INV004-LOCAL-20261223-001

## Precisiones editoriales

- Las 12 horas son el máximo configurable de una sesión de rol del ejemplo AWS; no duración obligatoria de todas las credenciales. La tarea de 120 segundos es ficticia.
- Los 28 días se refieren al intervalo entre el incidente de Okta (18-oct-2023) y el acceso a Jira y Confluence (15-nov-2023). Cloudflare documentó actividad y acceso a un entorno segmentado antes (14-nov); por eso no afirmar que el 15-nov fue el primer ingreso general.
- El simulador ejecutó tres repeticiones de 24 fixtures por configuración: A0 registró 48/54 efectos no autorizados, equivalentes a 16/18 por repetición; A, B y C registraron 0/54 cada uno. Todos 18/18 legítimos (6 por repetición). No es una medición de eficacia comercial, criptografía ni aislamiento real; el control en A/B/C comparte el mismo motor.
- No marcar publicado hasta disponer de enlace real de LinkedIn.
