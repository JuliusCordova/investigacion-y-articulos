# INV-001 — Registro bibliográfico y evidencia documental

Corte: 2026-12-22. Fuentes localizadas en la investigación inicial. Las páginas de documentación pueden cambiar; conservar versión/fecha de consulta y revalidar antes de implementar. Los preprints se identifican como tales; se requiere lectura integral y revisión de metodología para comparaciones cuantitativas independientes.

| ID | Fuente | Tipo / fecha | Hallazgo o utilidad | Limitación |
|---|---|---|---|---|
| R01 | [Anthropic, Building effective agents](https://www.anthropic.com/research/building-effective-agents) | Ingeniería, 2024 | Empezar por la solución simple; orquestador-trabajadores para subtareas no predefinidas. | Guía de proveedor, no benchmark universal. |
| R02 | [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system) | Ingeniería, 2025 | Generación paralela de subagentes, +90,2% relativo en evaluación interna, costos de tokens. | Evaluación interna de investigación; 15x tokens es contra chat convencional. |
| R03 | [Google Research, Towards a science of scaling agent systems](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) | Artículo de investigación, 28-ene-2026 | 180 configuraciones, cuatro benchmarks; mejora de coordinación centralizada en Finance-Agent; deterioro en tareas secuenciales. | Resumen histórico de evaluación anterior a v3; no mezclar métricas entre versiones. |
| R04 | [Kim et al., Towards a Science of Scaling Agent Systems, v1](https://arxiv.org/abs/2512.08296v1) · [Texto completo v1](https://arxiv.org/html/2512.08296v1) | Preprint inicial, 9-dic-2025 | 180 configuraciones, cuatro benchmarks, cinco arquitecturas, tres familias LLM y presupuestos estandarizados. | Versión histórica preservada para trazabilidad; v3 es la referencia principal actual (R21). |
| R05 | [Anthropic, Equipping agents for the real world with Agent Skills](https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills) | Ingeniería, 16-oct-2025 | Carga progresiva de capacidades. | No demuestra que los agentes múltiples sean innecesarios. |
| R06 | [Anthropic, Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) | Ingeniería, 2025 | Aislamiento de ventanas de contexto mediante especialización. | Orientación técnica, condicionada a características de tarea. |
| R07 | [AutoAgents: A Framework for Automatic Agent Generation](https://arxiv.org/abs/2309.17288) | Preprint inicial, 2023 | Generación de especialistas y formación de equipo. | Revisar método y comparadores. |
| R08 | [DyLAN: A Dynamic LLM-Powered Agent Network for Task-Oriented Agent Collaboration](https://arxiv.org/abs/2310.02170) | Preprint inicial, 2023 | Selección adaptativa de equipo y estructura de comunicación. | No equiparar selección de candidatos con generación libre. |
| R09 | [AgentVerse: Facilitating Multi-Agent Collaboration and Exploring Emergent Behaviors](https://arxiv.org/abs/2308.10848) | Preprint inicial, 2023 | Ajuste dinámico de composición; [ICLR 2024](https://openreview.net/pdf/7c9bd9a841a2ba0c11ea97abb5e982430c2fc95e.pdf). | Revisar pruebas y comparadores. |
| R10 | [Microsoft Research, Magentic-One](https://www.microsoft.com/en-us/research/publication/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks/) | Investigación, 2024 | Orquestador, task ledger, progress ledger, replanificación. | Selección de especialistas disponibles no prueba creación efímera. |
| R11 | [Cemri et al., Why Do Multi-Agent LLM Systems Fail? (MAST)](https://arxiv.org/abs/2503.13657) | Preprint inicial, 17-mar-2025 | 14 modos de fallo; especificación, desalineamiento, verificación/terminación. | Taxonomía derivada de marcos y tareas analizadas. |
| R12 | [AgentSpawn](https://arxiv.org/abs/2602.07072) | Preprint, 2026 | Spawning dinámico, memoria selectiva y coherencia. | Resultado no replicado en este repositorio; lectura integral pendiente. |
| R13 | [AdaptOrch](https://arxiv.org/abs/2602.16873) | Preprint, 2026 | Selección adaptativa de topología. | Resultado no replicado; lectura integral pendiente. |
| R14 | [ACTS: Learning Who Talks to Whom](https://arxiv.org/abs/2610.25851) | Preprint, 2026 | Adaptación de interlocutores y relaciones de comunicación. | Resultado no replicado; lectura integral pendiente. |
| R15 | [Google Cloud, Choose a design pattern for your agentic AI system](https://docs.cloud.google.com/architecture/choose-design-pattern-agentic-ai-system) | Documentación técnica | Dynamic workflows y delegación a subagentes. | Validar versión y compatibilidad antes de implementar. |
| R16 | [OpenAI, Orchestration and handoffs](https://developers.openai.com/api/docs/guides/agents/orchestration) | Documentación técnica | Manager/agents-as-tools frente a handoffs. | Semánticas distintas; no implica generación libre de agentes. |
| R17 | [A2A, Agent Discovery](https://a2a-protocol.org/latest/topics/agent-discovery/) | Especificación/documentación | Agent Card y descubrimiento de agentes. | No estandariza una API universal de registro ni política de spawning. |
| R18 | [Model Context Protocol, Introduction](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro) | Documentación técnica | Interoperabilidad de herramientas y fuentes. | No es un orquestador ni mecanismo suficiente de autorización. |
| R19 | [LangChain, Deep Agents](https://docs.langchain.com/oss/javascript/deepagents/overview) | Documentación técnica | Delegación a subagentes efímeros con aislamiento. | Verificar versión de librería y controles en runtime. |
| R20 | [Microsoft Agent Framework, Magentic orchestration](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/magentic) | Documentación técnica | Coordinación según contexto y progreso. | No extrapolar a creación arbitraria de subagentes. |
| R21 | [Kim et al., Towards a Science of Scaling Agent Systems, v3](https://arxiv.org/abs/2512.08296v3) · [Texto completo v3](https://arxiv.org/html/2512.08296v3) | Preprint revisado, 8-abr-2026; verificado 22-dic-2026 | 260 configuraciones, seis benchmarks, cinco arquitecturas y tres familias LLM; +80,8% en Finance-Agent (centralizado) y −70,0% en PlanCraft (independiente). 87% de selección correcta en configuraciones retenidas. | Comparación de topologías bajo condiciones controladas, no prueba causal de generación dinámica de subagentes. La validación de selección es dentro de dominio; no demuestra generalización universal. |

## Matriz de afirmaciones cuantitativas

| Afirmación | Fuente | Base correcta de comparación |
|---|---|---|
| +90,2% de desempeño relativo | R02 | Sistema líder Opus 4 + Sonnet 4 workers vs. agente Opus 4 en evaluación interna de investigación. |
| ~4x y ~15x tokens | R02 | Agentes y sistemas multiagente, respectivamente, vs. interacciones de chat. |
| 180 configuraciones / cuatro benchmarks | R03/R04 | Evaluación inicial (v1 y artículo de enero de 2026). |
| +80,9% rendimiento | R03/R04 | Coordinación centralizada vs. agente único en Finance-Agent, versión inicial. |
| 260 configuraciones / seis benchmarks | R21 | Evaluación ampliada (v3, 8-abr-2026): agrega SWE-bench Verified y Terminal-Bench. |
| +80,8% rendimiento relativo | R21 | Coordinación centralizada vs. agente único en Finance-Agent; redondeo editorial +81%. |
| −39% a −70% rendimiento | R21 | Variantes multiagente vs. agente único en PlanCraft; −70,0% es la variante independiente. |
| 87% selección | R21 | Arquitectura de mayor rendimiento identificada en configuraciones retenidas en validación cruzada dentro del dominio, no garantía de producción ni generalización fuera de dominio. |
| 14 modos de fallo | R11 | Taxonomía reportada en investigación MAST. |

No se han obtenido estos números con pruebas propias. No comparar valores directamente entre estudios con tareas o métricas diferentes.

## Historial de revisión

- 2026-12-22: verificación de R04 (v1) y R21 (v3), incorporando versión explícita y diferencias sin sustituir ni combinar las cifras históricas. La v3 respalda la comunicación editorial redondeada +81% / −70%, no la eficacia de crear subagentes dinámicos en sí. La investigación experimental propia sigue pendiente.
