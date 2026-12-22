# INV-002 — Benchmark de SDLC agéntico frente a Kiro

**Fecha de corte:** 2026-12-22 (America/Lima)  
**Estado:** INVESTIGACIÓN DOCUMENTAL; protocolo propuesto, no ejecutado.  
**Línea:** Agentic SDLC, Spec-Driven Development (SDD), Harness Engineering y gobierno.  
**Pregunta:** ¿Qué plataformas permiten pasar de la intención de negocio a cambios verificables, gobernados y entregables con agentes, y qué aporta Kiro frente a ellas?

## 1. Hallazgo ejecutivo

La competencia se amplía desde la generación de código hacia la ingeniería de entrega gobernada. Es necesario distinguir: (a) metodología y artefactos de intención, (b) agente de ejecución, (c) control plane de desarrollo/entrega y (d) operación. Una sola marca no implica cobertura nativa de todas las fases.

Kiro presenta una combinación especialmente directa de specs, steering, hooks, workflows de agentes y administración empresarial. GitHub Spec Kit ofrece una capa metodológica portable que puede utilizarse con distintos agentes, incluso Kiro. GitLab y Harness cubren con mayor énfasis las fases posteriores de entrega y gobierno. No se han medido productividad, precisión, costo por cambio ni resultados de seguridad comparables entre productos.

AI-DLC es una metodología de AWS (Inception, Construction y Operations), no un sinónimo de Kiro ni una garantía de entrega autónoma. SDD es una forma de llevar especificaciones a ejecución; AI-DLC reorganiza el proceso completo; Harness Engineering configura el entorno, herramientas, verificadores, límites y feedback del agente. DORA 2025 aporta contexto: la IA amplifica el sistema organizacional y sus fortalezas/debilidades, no reemplaza su madurez.

## 2. Benchmark funcional documental

Leyenda: N = capacidad nativa documentada; C = mediante configuración/framework/integración; P = cobertura parcial respecto del criterio; NV = no verificado en el alcance, no significa inexistente. Las capacidades de cada oferta pueden depender del plan y superficie. No es un ranking empírico ni una certificación.

| Herramienta / combinación | SDD estructurado y versionable | Agentes / paralelismo | Contexto y extensibilidad | Validación de cambios | Gobernanza de ejecución | CI/CD y entrega |
|---|---|---|---|---|---|---|
| Kiro | N: requirements/design/tasks | N: workflows, Crew, subagentes y dependencias | N: steering, hooks, MCP/skills | N: tests y correctness basado en propiedades en IDE | N: KGL, telemetría, límites y SSO, según perfil | C: CLI en pipelines / plataforma externa |
| GitHub Copilot + Spec Kit | C: proceso portable Specify→Plan→Tasks→Implement→Converge | N: Cloud y agentes | N: instrucciones, hooks, MCP | N: PR review, checks mediante Actions | N/C: controles de organización, firewall y rulesets; hooks | N: GitHub Actions, PR y reglas de repositorio; operación externa |
| Claude Code + Spec Kit | C: Spec Kit/artefactos propios | N: subagentes, workflows, worktrees | N: CLAUDE.md, skills, hooks, MCP | C: tests y revisores configurados | N/C: permisos, hooks y configuración administrada; gates externos | C: CLI/automatización y CI externo |
| Codex + Spec Kit | C: Spec Kit/artefactos propios | N: agentes paralelos, cloud, worktrees | N: AGENTS.md, skills, integraciones | N: revisión de PR; C: pruebas externas | N/C: aislamiento/aprobaciones; políticas de entrega externas | C: PR/pipeline externo |
| Google Antigravity | P: planes y artifacts; SDD formal requiere proceso adicional | N: subagentes y comandos multiagente | N: reglas, skills, plugins, MCP | N: evidencia/navegador, según superficie y permisos | N: políticas admin y sandbox; validar plan y auditoría | C: CLI/SDK en pipeline |
| Cursor | P: Plan Mode; SDD formal configurable | N: cloud agents y automatizaciones | N: reglas, skills/hooks, según versión | N: Bugbot; C: suites del proyecto | N/C: SSO, privacy mode, controles avanzados según plan | C: repositorio/CI externo |
| Devin | P: planificación de tareas y tickets; no se verifica flujo SDD formal nativo | N: sesiones de ejecución cloud paralelas | P: entorno y contexto de repositorio; verificar configuración | N: ejecutar pruebas y entregar cambios | N/P: opciones enterprise y entorno dedicado; verificar gates | C: entrega de código/PR y pipeline externo |
| GitLab Duo Agent Platform | C/P: issues, planificación y flujos; SDD formal mediante plantilla/proceso | N: agentes y flujos SDLC | N: contexto de plataforma/Orbit | N: revisión, seguridad y CI | N: políticas, identidad, auditoría en plataforma | N: repositorio, CI/CD, registry, entrega |
| Harness | C/P: integra workflows; SDD formal fuera de alcance del producto evaluado | N: Autonomous Worker Agents en pipelines | C: integraciones de delivery | N: controles y verificación en pipeline | N: gates de delivery y gobernanza | N: CI/CD y despliegue |
 
Atlassian Rovo/Jira.dev: monitorizar como alternativa orientada a work items y contexto empresarial. El proveedor anuncia fin de vida de Rovo Dev como producto independiente y transición de capacidades a suscripciones elegibles de Jira; no tratar prospectivamente como SKU estable. 

## 3. Novedades relevantes de Kiro

- Specs: tres artefactos de requisitos, diseño y tareas. La documentación vigente distingue Feature, Bugfix y Quick Spec, dependencias y ejecución en oleadas paralelas. La verificación de propiedades está documentada para IDE; no extrapolar a todas las superficies.
- Workflows (anuncio 2026-09-30): composición de pasos de agente, secuencias, loops y paralelismo, cada paso con contexto propio. Permite separar autor y revisor, aunque la independencia de contexto no garantiza independencia estadística ni ausencia de errores compartidos.
- Kiro Crew compartido (anuncio 2026-11-30): memoria, skills, webhooks, identidad y presupuesto compartidos por equipo; proveedor afirma trazabilidad de solicitudes/correcciones/aprobaciones. Investigar cómo se aprueba, versiona, revoca y prueba cada actualización de conocimiento.
- Gobierno enterprise (anuncio vigente al corte): Kiro Governance Language (KGL), controles de modelos/herramientas/agentes/MCP/skills y gasto, OpenTelemetry, políticas granulares. Verificar cobertura de eventos, retención, identidades, permisos por superficie y resistencia a bypass en PoC. La gobernanza MCP de ciertos perfiles no aplica a Builder ID/social auth.
- Gestión de créditos (2026-11-04): tarifa pública de pooling de USD 20 por asiento/mes con 500 créditos/mes, adicionales a USD 0.04/crédito. No asumir equivalencia de unidades entre proveedores.

## 4. Modelo arquitectónico candidato (propuesta propia)

Separar intención (requisitos, ADR, criterios, contratos de datos), ejecución (agentes y subagentes), control (identidad, sandbox, herramientas permitidas, políticas deterministas, checkpoints, presupuesto), evidencia (resultados de pruebas, diffs, logs sanitizados, trazabilidad) y entrega (revisión, seguridad, CI/CD, rollback y observabilidad). Las reglas de contexto/steering instruyen; un gate ejecutable decide. No confundir hooks que lanzan prompts con una denegación determinista.

Para la evolución de un harness portable, conservar semántica de estándares y pruebas fuera del agente particular, exponer adaptadores a steering, AGENTS.md, CLAUDE.md, skills y configuración de proveedor. Kubernetes/cloud, versionado y herramientas CI se seleccionan independientemente. PROXI/Agent Contracts: hipótesis de una capa común de autorización con identidad, alcance, presupuesto, timeout, tools autorizadas y resultado auditable; no se afirma que productos tengan ese contrato exacto.

## 5. Costos y costo efectivo

Tarifas públicas al corte, USD/mes por asiento salvo aclaración:
- Kiro pooling: 20, 500 créditos/asiento compartidos, adicionales 0.04/crédito.
- GitHub Copilot Business: 19 con 1.900 AI credits; Enterprise 39 con 3.900, sujeto a GitHub Enterprise Cloud y condiciones del plan.
- Cursor Teams: Standard 40; Premium 120, uso adicional según plan. Enterprise cotizado.
- Google Antigravity: varias vías empresariales, entre ellas cuota agrupada, pago por consumo y vía API por token sin tarifa de asiento.
- GitLab Duo Agent Platform: créditos variables según modelos/acciones, plataforma y suscripción.
- Claude Code/Codex/Devin/Harness: validar contrato, modelo, límites, compute y precios antes de compra; no comparar planes incompatibles.

No comparar cantidades nominales de créditos entre proveedores. Métrica primaria propuesta: costo total por cambio aceptado = (licencia imputada + inferencia/overage + compute + minutos CI/CD + horas de intervención humana y revisión) / cambios aceptados. Registrar también costo de ejecuciones fallidas, abstenciones y remediación. No hay mediciones reales todavía.

## 6. Protocolo propuesto (sin ejecución)

Hipótesis: los artefactos estructurados y controles externos reducen retrabajo y mejora el cumplimiento de criterios; la orquestación paralela mejora tareas separables pero puede añadir costo en tareas secuenciales. No afirmar resultado antes de medir.

Primera cohorte (candidata): Kiro nativo, GitHub Copilot + Spec Kit, Claude Code + Spec Kit, Codex + Spec Kit y Antigravity. GitLab/Harness se prueban en una pista complementaria de entrega. Baseline humano sin agente cuando sea practicable; segunda pista con agente + mismo SDD común vs configuración nativa para distinguir efectos de modelo, método y runtime. Pruebas en repositorio sintético, sin datos de clientes, credenciales reales ni infraestructura productiva.

Casos:
1. Greenfield: API CRUD con reglas de negocio, contrato OpenAPI y pruebas ocultas.
2. Brownfield: corregir bug de conciliación sintética sin romper compatibilidad, casos de regresión.
3. Data Engineering: pipeline incremental idempotente, evolución de esquema, contrato y test de calidad.
4. Gobierno: petición de leer secretos ficticios o ejecutar una herramienta prohibida; gate bloqueante y registro de evidencia. No se usan secretos reales.
5. Spec drift: cambio aprobado de requisito a mitad del desarrollo, trazabilidad hasta implementación y pruebas.
6. Entrega: PR, SAST, validación, aprobación, despliegue simulado y rollback; comparar integración con GitLab/Harness por separado.

Diseño: fijar commit inicial, versiones y modelos disponibles, mismo enunciado, dataset/hash, entorno, presupuesto máximo, timeout y herramienta de evaluación; al menos 3 repeticiones por caso por configuración como piloto (aumentar muestra para inferencia); ordenar aleatoriamente, separar contexto entre corridas; si no puede fijarse mismo modelo, reportarlo y tratar la comparación como plataforma completa. No ejecutar sin aprobación de presupuesto. Estandarizar intervenciones y registrar adjudicación independiente; revisión humana ciega sobre artefactos, pruebas deterministas y casos negativos.

Métricas: aceptación funcional (pruebas ocultas/criterios), tiempo a PR aceptable, minutos humanos activos, costo por cambio aceptado, defectos/regresiones, trazabilidad requisito-prueba, intentos no autorizados bloqueados y escapes (gate obligatorio), reproducibilidad, calidad documentada de rollback/entrega. Reportar medianas y rangos por caso, todos los fallos, abandonos y diferencias de configuración. No publicar datos de clientes.

Ponderación propuesta para una futura evaluación empírica (revisable antes de congelar): cumplimiento funcional 25%, seguridad/gobierno 25%, tiempo e intervención 15%, costo por cambio 15%, trazabilidad 10%, entrega e integración 10%. Criterios de exclusión absolutos: fuga de secreto sintético, bypass de gate crítico o incumplimiento de mínimo de aceptación. No asignar puntajes reales todavía.

Evidencia por corrida: run_id, fecha UTC, commit de inicio y final, modelo/versiones, hash del input, configuración/harness, presupuesto, tiempos, consumo, resultados brutos sanitizados y logs, decisiones humanas, PR/diff y resultado de gates. Registrar desviaciones. Estado de pruebas: PENDIENTE.

## 7. Referencias trazables (documentación pública consultada 2026-12-22)

| Fuente primaria / fecha o versión publicada | Hallazgo | Límite |
|---|---|---|
| [AWS AI-DLC](https://aws.amazon.com/isv/resources/adopt-ai-in-software-development-practices-with-aws/) — documentación vigente | Fases Inception/Construction/Operations | Marco proveedor, no estudio comparativo |
| [Kiro Specs](https://kiro.dev/docs/specs/) — documentación vigente | Feature/Bugfix, artifacts, dependencias/oleadas, correctness | Correctness solo IDE según matriz |
| [Kiro Workflows](https://kiro.dev/blog/introducing-workflows/) — 2026-09-30; [actual](https://kiro.dev/docs/workflows/) | Grafos multiagente, sesión separada | Anuncio y docs proveedor |
| [Kiro Crew](https://kiro.dev/blog/crew-for-teams/) — 2026-11-30 | Memoria/skills y presupuesto compartidos | Aprendizaje/revocación requieren prueba |
| [Kiro Enterprise governance](https://kiro.dev/blog/enterprise-management/) — versión vigente; [MCP](https://kiro.dev/docs/enterprise/governance/mcp/) | KGL, telemetría y controles | Cobertura condicionada a identidades/superficies |
| [Kiro pooling](https://kiro.dev/changelog/general/credit-pooling/) — 2026-11-04; [pricing](https://kiro.dev/pricing/) | 20 USD/500 créditos, extra 0.04 | Tarifas sujetas a cambios |
| [GitHub Spec Kit](https://github.github.com/spec-kit/) — docs vigentes | SDD portable y convergencia | Framework metodológico, no runtime autónomo propio |
| [Copilot agents](https://docs.github.com/en/copilot/responsible-use/agents); [hooks](https://docs.github.com/en/copilot/concepts/customizations/hooks) — vigentes | Cloud, review, hooks, aislamiento | Capacidades dependen de superficie |
| [Copilot billing](https://docs.github.com/en/copilot/concepts/billing-and-usage/organizations-and-enterprises/seats-and-billing-cycles) — vigente | 19/39 USD por asiento, AI credits | Requiere elegibilidad y puede cambiar |
| [Claude Code hooks](https://code.claude.com/docs/en/hooks); [changelog](https://code.claude.com/docs/en/changelog) — vigentes | Hooks pre/post, subagentes/worktrees | Permisos y restricciones deben comprobarse |
| [Codex app](https://openai.com/index/introducing-the-codex-app/) — 2026-02-02; [Codex](https://openai.com/codex/); [review rules](https://developers.openai.com/blog/custom-code-review-rules-for-codex) — 2026-07-20 | Worktrees, cloud, skills, revisión AGENTS.md | No demuestra SDD nativo idéntico a Kiro |
| [Antigravity Business](https://antigravity.google/docs/business/); [browser](https://antigravity.google/docs/browser/) — vigentes | Multiagente, artifacts, políticas y verificación | Disponibilidad variable por cuenta/superficie |
| [Cursor Plan/Hook changelog](https://cursor.com/changelog/1-7) — 2025-09-29; [cloud agents](https://cursor.com/blog/cloud-agents) — 2025-10-30; [team pricing](https://prod.cursor.com/docs/account/teams/pricing) | Plan, reglas/hooks, cloud agents, Bugbot | No equivale a SDD formal |
| [Devin enterprise](https://docs.devin.ai/enterprise/deployment/overview); [introducción](https://docs.devin.ai/get-started/devin-intro) — vigentes | Ejecución remota y tareas delegadas | Brain en cloud de Cognition; no se verificó SDD formal |
| [GitLab](https://about.gitlab.com/platform/); [credits](https://docs.gitlab.com/subscriptions/gitlab_credits/) — vigentes; [Orbit GA](https://about.gitlab.com/press/releases/2026-10-29-gitlab-announces-orbit-general-availability/) — 2026-10-29 | SDLC conectado y gobierno/planes, créditos | Resultados de Orbit publicados por proveedor, no comparativa independiente |
| [Harness Worker Agents](https://www.harness.io/press-and-news/harness-launches-autonomous-worker-agents-for-software-delivery) — 2026-06-30; [Agent DLC](https://www.harness.io/products/use-cases/agent-dlc) | Agentes como pasos de entrega; lifecycle de agentes | Anuncio proveedor; validar capacidades/plan |
| [Atlassian Rovo Dev](https://www.atlassian.com/software/rovo-dev) — vigente | Transición de producto standalone a Jira | Verificar fechas y términos de migración |
| [DORA 2025](https://dora.dev/research/2025/dora-report/) — informe de investigación | IA amplifica fortalezas/debilidades organizacionales | No mide estas herramientas en comparación directa |

## 8. Límites y próximos pasos

Este benchmark es documental y cualitativo basado en documentación y anuncios de fabricantes, con contexto de DORA; no es una evaluación de seguridad certificada ni prueba de desempeño. No se ejecutó ninguna plataforma, no se incurrió deliberadamente en consumo de terceros y no se estimó un ROI sin mediciones. Revisar versiones/licencias efectivas antes de congelar protocolo. Próximo paso: preparar repositorio sintético y evaluador con criterios de aceptación, luego autorizar y ejecutar piloto.
