# La segunda pregunta — borrador de LinkedIn para video

**INV-004 · 2026-12-25 · BORRADOR REVISABLE, no publicado.**  
Material: `la-segunda-pregunta-voz-julio.mp4` (138,87 s), fotogramas y subtítulos revisados; video no adjuntado al repositorio.

## Post

El agente trabajó dos minutos y se apagó. Su llave siguió abriendo puertas.

Esta semana, una entidad financiera reportó una amenaza cibernética potenciada por inteligencia artificial. Sin atribuirle una causa específica, el incidente nos invita a revisar cómo gobernamos el acceso en la era agéntica.

Solemos hacer la primera pregunta: ¿quién es este agente?

Hoy quiero plantear la segunda: **¿quién le quita la llave?**

Como en Matrix, uno se vuelve muchos: un agente crea tres subagentes y cada uno crea tres más. Si todos reciben una copia de la misma credencial, tenemos 13 agentes con acceso.

En el video explico:

→ Un caso real de credenciales no rotadas que se utilizaron 28 días después del incidente que las comprometió.
→ Los tres datos que debe gobernar cada autorización: quién, para qué y hasta cuándo.
→ Mi simulador local: con un rol compartido sin control por tarea pasaron 16 de 18 peticiones indebidas. Con permisos vinculados a la tarea, ninguna.

El control sobre la identidad no termina al autenticar al agente.

**Termina cuando podemos demostrar que ya no tiene autoridad para actuar.**

¿Qué agente o bot de tu empresa ya terminó su trabajo, pero todavía tiene llave?

#AgenticAI #IdentitySecurity #AIGovernance #CyberSecurity

## Precisiones

- Contextualización: una entidad financiera comunicó una amenaza potenciada por IA. Se omite su identidad a petición del autor y no se infiere intrusión exitosa, credenciales comprometidas ni relación con agentes.
- Caso histórico independiente: Cloudflare, https://blog.cloudflare.com/thanksgiving-2023-security-incident/ (1-feb-2024). El intervalo de 28 días se refiere al acceso a Jira y Confluence el 15-nov-2023 tras el incidente de Okta del 18-oct; actividad y acceso a un entorno segmentado se documentaron el 14-nov.
- 1 + 3 + 9 = 13 agentes hipotéticos con copias de la misma credencial. No implica 13 identidades ni 13 credenciales criptográficamente distintas.
- El caso de dos minutos es ficticio; la cifra 16/18 corresponde a una repetición de escenarios negativos del simulador A0. A/B/C rechazaron 18/18 por repetición con el mismo motor; no se probó infraestructura comercial ni criptografía. [Resultados](../../experimentos/INV-004/evidencias/INV004-LOCAL-20261223-001/README.md).
- No marcar publicado hasta disponer de enlace real.

## Investigación

https://github.com/JuliusCordova/investigacion-y-articulos/tree/main/investigaciones/agentic-ai/INV-004-ai-agent-identity
