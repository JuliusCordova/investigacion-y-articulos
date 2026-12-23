# INV-003 — AI Context Platforms: conocimiento empresarial gobernado para agentes

**Fecha de corte:** 2026-12-23 (America/Lima)  
**Estado:** INVESTIGACIÓN DOCUMENTAL; arquitectura conceptual y protocolo propuesto; sin pruebas ejecutadas.  
**Pregunta:** ¿Cómo convertir significado, relaciones, políticas, evidencia y conocimiento operativo de la empresa en contexto reutilizable, autorizado y verificable para agentes, y qué plataformas lo soportan al corte?

## 1. Tesis y antecedentes

Gartner publicó Market Overview for AI Context Platforms el 2026-08-13, investigación de tendencia el 2026-10-16 y comunicado Top Strategic Technology Trends for 2027 el 2026-10-20. Define una categoría de software que permite construir, gobernar y servir conocimiento empresarial organizado semánticamente a agentes al ejecutar una tarea. La predicción de Gartner indica mejoras de precisión agéntica de hasta 80% y reducción de costos de hasta 60% para 2027 en organizaciones que prioricen semántica en datos AI-ready. Es una predicción condicional, no una prueba causal replicada ni un ROI universal. Se consultaron abstracts y material público, no reportes completos de suscripción. Gartner advierte que no hay aún un proveedor único que entregue todas las capacidades de la categoría.

La novedad no es la ontología o la recuperación en sí: es integrar y gobernar su reutilización por agentes y aplicaciones a escala. Las disciplinas precedentes incluyen knowledge engineering, información semántica, catálogo/linaje, data products, RAG, GraphRAG y memoria. El RAG original de Lewis et al. (2020) combinó conocimiento paramétrico con recuperación externa; Edge et al. (2024) mostró una variante basada en grafos y resúmenes de comunidades para preguntas globales sobre corpus de texto, no superioridad universal. Liu et al. (2023/2024) encontró sensibilidad a posición del contexto en los modelos evaluados; no es un resultado universal sobre sistemas actuales. Anthropic (2025) define context engineering como optimización de información suministrada al modelo; la plataforma aporta infraestructura, activos y controles para hacerlo reutilizable. Mei et al. (2025, preprint de revisión) organiza recuperación, generación, procesamiento y manejo del contexto, incluyendo memoria y herramientas.

## 2. Taxonomía y fronteras (síntesis propia)

- Prompt engineering: diseño de instrucciones.
- Context engineering: selección, composición, procesamiento, mantenimiento y evaluación de información por tarea.
- RAG: patrón de recuperación y generación; puede ser semántico, léxico, híbrido, etc.
- GraphRAG: familia de técnicas de recuperación basadas en relaciones/grafos; no implica por sí misma ontología certificada, acceso autorizado ni control de acciones.
- Catálogo/linaje: descubrimiento, metadatos, ownership, calidad y trazabilidad técnica.
- Capa semántica BI: métricas, dimensiones, relaciones y cálculos consistentes; no basta para capturar evidencia documental, políticas y precedentes operativos.
- Ontología: clases/entidades, relaciones, atributos y restricciones de un dominio. Grafo de conocimiento: instancias y relaciones concretas; puede implementarse con RDF o property graph, sin obligación de un motor único.
- Context graph: término de uso variable. Puede referir a relaciones entre datos y entidades, o a un grafo temporal de decisiones y evidencias. Foundation Capital (2025) populariza una tesis sobre decision traces; es una propuesta de inversores, no un estándar ni un tamaño de mercado comprobado.
- Agent memory: estado, preferencias, hechos o episodios persistidos; separar memoria de sesión/usuario de conocimiento institucional certificado.
- MCP: protocolo de interfaz y autorización de transporte cuando implementada; no garantiza semántica común, permisos granulares de fuente ni autoridad de acción.
- AI Context Platform: capacidad compartida para modelar, publicar, descubrir, filtrar y servir contexto basado en evidencia para agentes; no requiere un grafo físico para todos los problemas.
- Runtime/harness y policy enforcement: gestionan ejecución, identidad, permisos, side effects y aprobaciones; la plataforma de contexto no reemplaza automáticamente esos controles.

## 3. Arquitectura de referencia propuesta (neutral al proveedor)

A. Fuentes y data products: datos estructurados, eventos, documentos, aplicaciones, contratos, políticas oficiales, metadata, APIs de cálculo y evidencia. Conservar fuentes autoritativas y federar consultas cuando copiar es innecesario.
B. Knowledge engineering: taxonomías, glosario, entidades/identificadores, ontología versionada y mapeos físicos, métricas certificadas, vigencia temporal (event-time/valid-time y registro), reglas, relaciones, procedencia, clasificación, ownership, SLA, estados de revisión.
C. Context management plane: ingestión incremental, indexación híbrida y/o grafos, catálogo de context products, política por propósito y rol, linaje, control de vigencia, promoción de conocimiento, gestión de conflictos y revocación/invalidez de caches.
D. Context runtime/data plane: recibe principal/identidad delegada, agente, finalidad, dominio, tarea, fecha efectiva, tipo de operación y presupuesto; autentica, autoriza descubrimiento y lectura, resuelve entidades, selecciona fuentes y rutas (SQL, API, búsqueda híbrida, grafo), recupera con permisos de fila/campo/documento, verifica procedencia y vigencia, arbitra por autoridad y propósito, ensambla paquete mínimo, token/latency budgets, citas y expiración, o abstención si falta evidencia/permiso. No convertir un texto recuperado en instrucciones de sistema.
E. Agent execution plane: agent runtime, master/domains y subagentes dinámicos, herramientas, skills y PROXI; contexto con referencia/manifest por tarea, no copia global. Agent contract establece herramientas, límites de autonomía, TTL, costo, autorización y resultado esperado. Reautorización en herramientas y sistema de registro antes de acciones que modifican estado. No reutilizar permisos del agente padre sin comprobar identidad/alcance.
F. Evidence/learning plane: registrar inputs no sensibles o hashes/referencias, versiones de evidencias, fuente, decisión del policy gate, llamada/resultados, evaluación y aprobación humana; evitar guardar razonamiento privado del modelo o datos personales innecesarios. Guardar justificación verificable, no inferir cadena de pensamiento como evidencia. Proponer actualizaciones/precedentes a staging, probar, aprobar, publicar, monitorizar, revocar. Pasado no equivale a política y precedentes excepcionales no generalizan automáticamente.

Pipeline: resolve → authorize → retrieve → reconcile/validate → compile → deliver → observe → curate. Separar políticas de acceso, reglas de negocio y autoridad de acción. Reglas deterministas y mecanismos de enforcement residen fuera del LLM.

## 4. Context Product y Context Contract (propuestas de esta investigación)

Un Context Product es un activo semántico consumible por agentes alrededor de un dominio/propósito: owner, semántica versionada, referencias a data products, reglas/constraints, fuentes de evidencia, criterios de calidad/vigencia, interfaces, condiciones de acceso, pruebas, ciclo de vida y SLOs. Puede usar distintos engines y no duplica necesariamente datos. Un Context Pack es la instancia acotada generada para una tarea que corresponde al producto y versión; el Context Contract es el esquema y garantías de esa interfaz.

Ejemplo de contrato (ilustrativo, no estándar ni respuesta de producto):
- context_id / context_product / version / ontology_version
- task_id / agent_id / delegated_principal / purpose; autorización, scope y token de acceso en canal seguro (no en prompt)
- effective_at / retrieved_at / expires_at / source_snapshot_ids
- claims: tipo, valor, confidence cuando tenga definición calibrada, evidencia/IDs/versión, fuente, clasificación; no presentar confianza de modelo como prueba
- applied_policy_versions / access_decision / permitted_read_scope / denied_scope
- conflicts / missing_evidence / abstention_reason
- budget_tokens / latency / audit_ref
- context_result: READY, INSUFFICIENT, CONFLICT, DENIED, EXPIRED (en error, sin datos no autorizados)
- references: IDs opacos y pruebas de integridad; autenticación de llamadas de servicio, no firma como sustituto de verificación de hechos.

Context product vs data product: el primero provee interpretación y evidencia por propósito; el segundo entrega datos con garantías de acceso/calidad/consumo. Los productos de datos son fuentes y no se reemplazan. Context contract vs agent contract: uno delimita el conocimiento entregado y sus garantías; otro delimita la tarea y autoridad del agente. PROXI valida ambos y ejecuta gates; el mero contexto no concede permisos.

## 5. Caso sintético de negocio: siniestro de seguros

Pregunta: ¿Puede recomendarse cobertura para S-1001 y qué evidencia hace falta? Datos ficticios: póliza P-001, evento 2026-10-15, vigencia 2026-01-01..2026-12-31, cobertura C-01, documento pericial no disponible; una versión posterior de reglas entra en vigencia 2026-11-01; una excepción anterior aplica solo a otro tipo de póliza.
RAG básico puede recuperar fragmentos de ambas políticas y documentación. Una plataforma debe resolver identidad y póliza por relaciones, seleccionar contrato y norma válidos a fecha relevante, incluir evidencia de cobertura/exclusiones, señalar fecha y falta de peritaje, respetar clasificación y evitar generalizar precedente. Paquete admite recomendación de revisión, no autorización de pago. El policy gate de acción rechaza un pago sin evidencias/aprobación y genera evento. El caso es hipotético; no se emite una decisión real ni se afirma que un RAG bien diseñado no pueda resolverlo.
Otros casos: compras (criterios/vigencia/atribuciones), comercial (descuentos y precedentes no vinculantes), Data Governance (score oficial, linaje, dueño, criterios de acceso), SDLC (ADRs/patrones/contratos exactos, tests y permisos), RRHH (normativa vigente, acceso por finalidad; datos minimizados).

## 6. Mercado: benchmark documental, no ranking ni evaluación de conformidad

| Oferta | Aproximación documentada | Qué aporta | Brecha a verificar |
|---|---|---|---|
| Google Cloud Knowledge Catalog (antes Dataplex Universal Catalog) + Gemini Enterprise/ADK | Metadata extensible, active context graph, context sets delimitados, consultas verificadas, semántica y federación | Reutilización de contexto analítico por dominio, conectividad BigQuery | Context sets e integración Knowledge Catalog/Gemini en preview; IAM, conflict precedence, privacidad y portabilidad |
| Databricks Unity Catalog + Genie Ontology | Semántica modelada/certificada y conocimiento aprendido de uso; Genie One MCP | Conocimiento reutilizable y gobierno de data lakehouse; Genie Ontology GA anunciada 2026-11-09 | Vigencia de inferencias, acceso granular, control de promoción y cobertura de MCP (Genie Agent MCP preview) |
| Microsoft Fabric IQ + Foundry IQ + OneLake Catalog | Ontology con entidades/relaciones/bindings, capa semántica, fuentes reutilizables de knowledge | Contexto analítico/operativo y agentes sobre ecosistema Fabric | Ontology/Fabric IQ y grounding indicado en preview; transición desde Purview Data Governance, probar roles/linaje |
| Snowflake Cortex Agents + Semantic Views + Cortex Search | Consulta SQL de semántica estructurada + recuperación no estructurada, privilegios de herramienta | Analítica y respuestas unificadas en entorno Snowflake | Ontología multidominio/servicio externo, precedentes, gobierno de herramientas y permisos de Search |
| Salesforce Data 360 + Agent Memory (antes Agent Context Engine) | Context packs, perfil, memoria episódica/semántica, API GetContext, gobernanza e integración de harness externos | Contexto CRM y personalización reutilizable, captura de traces | Portabilidad de semántica fuera de CRM, disponibilidad/contrato, política de retención y exactitud de memorias |
| Palantir Foundry Ontology + AIP | Entidades, relaciones, acciones, permisos de recursos/instancias | Modelo operacional enlazado a acciones y workflows | Integración, ownership, granularidad, interoperabilidad y TCO |
| Neo4j Context Engine | Ontología multicapa, GraphRAG, memoria validada y exposición MCP/API | Orientación graph-first al conocimiento y decisiones | Private preview al 2026-12-23; no asumir GA ni eficacia |
| Stardog Semantic AI Platform / metaphactory | Ontologías, knowledge graphs, semántica reutilizable y virtualización (metaphactory 6.0) | Estándares semánticos e integración de fuentes heterogéneas | Gestión runtime, temporalidad, costos y enforcement extremo a extremo |
| Atlan | Enterprise Data Graph, lineage, Context Engineering Studio y MCP | Metadata y gobierno de contexto transversal | Diferenciar acceso a metadatos y autorización en data plane |
| Glean Enterprise Graph | Relaciones entre personas, documentos y proyectos; búsqueda con permisos | Contexto de trabajo y conocimiento documental | Semántica financiera/transaccional y autoridad de acciones |
| AWS Bedrock Knowledge Bases/AgentCore Memory (composición) | RAG y memoria aislada de actores/sesiones | Infraestructura modular; estado y conocimiento externo | Construir semántica compartida, policy/lineage y compilación de contexto; no identificar una pieza aislada como plataforma completa |

Los estatus se limitan a capacidades identificadas públicamente al corte y no al producto completo. No inferir equivalencia a partir de nombre “ontology” o “context”. Requisitos comparativos para futuro PoC: modelado y mapping, datos/documentos, retrieval multirruta, vigencia/autoridad, control granular real, APIs/MCP, auditoría de fuentes y decisiones, aprendizaje gobernado, gestión de costos, export/portabilidad e integración con engines independientes.

Señal estratégica Microsoft: anuncio oficial 2026-11-12 de retiro de capacidades Purview Data Governance (Unified Catalog, Data Map, Workflows/soluciones clásicas), fin de soporte 2027-11-12, consolidación de gobierno en Fabric/OneLake Catalog. Las capacidades Purview Data Security y Compliance no están incluidas en el retiro. Evaluar transición y licencias, no asumir migración 1:1 ni abandonar seguridad/compliance. Señal Google: Dataplex Universal Catalog evoluciona a Knowledge Catalog, metamodelo y active context graph; context sets son subgrafos curados y no son equivalentes a los data products, ni a QueryData context sets. 

## 7. Gobierno, riesgos y evaluaciones

- Control de descubrimiento/lectura antes de exponer contenido, ACL propagadas a índices y embeddings, validación en fuente, separación de tenant/purpose y caché por autorización/versión/TTL; no usar service account amplia que ignore delegación.
- Prompt injection en documentos y outputs de herramientas: contenido no confiable no se convierte en autoridad. Separar datos/instrucción y aplicar herramientas allowlisted y gates deterministas. OWASP LLM01:2026 documenta exposición vía retrieval/memoria.
- Envenenamiento de contexto/memoria: cuarentena de nuevo conocimiento, revisión humana por steward competente, evidencia, versionado, pruebas de regresión, rollback. No aprender automáticamente autorizaciones/excepciones ni personal data reusable.
- Vigencia: distinguir fecha de evento, validez de política y fecha de ingestión; TTL/revalidación y revocaciones/updates de ACL, abstención por contradicciones o falta de autoridad.
- Minimización: recuperar fragmentos/campos mínimos y metadatos, no todo el lago. Si acceso denegado, no revelar existencia sensible mediante citas/errores; probar inferencias y relaciones indirectas.
- Observabilidad: trazas de fuentes/llamadas/controles; no almacenar datos sensibles o cadena de pensamiento. Provenance: W3C PROV puede representar entidades, actividades y agentes. RDF/OWL/SHACL/SPARQL son opciones semánticas; adoptar según necesidad, verificar compatibilidad real.
- Evaluar por dominio y tarea. RAGAS/ARES aportan métricas de fidelidad y relevancia, pero no sustituyen tests deterministas, adjudicación humana ni métricas de acceso, negocio o vigencia.

## 8. Roadmap/hipótesis y piloto (no ejecutado)

H1: al reutilizar semántica y recuperar contexto mínimo autorizado por tarea, precisión y costo por decisión correcta pueden mejorar en preguntas relacionales y temporales. H2: la ontología contextual en tareas triviales puede añadir latencia/costo sin beneficio. H3: gating de datos y autoridad reduce escapes en casos adversariales, con riesgo de overblocking. H4: reutilización entre agentes reduce mantenimiento pero exige governance y evita propagación de errores. H5: decision traces aprobados permiten uso de precedentes; no conceden autoridad.

Diseño propuesto por caso: A: búsqueda vectorial + RAG; B: híbrido/GraphRAG; C: misma recuperación y semántica, contexto autorizado/compilado con reglas, versionado y trazabilidad; D: C + precedentes validados. Para comparar preservando seguridad, todas las variantes tienen baseline común de autorización y gate de acción; comparar adicionalmente controles de contexto específicos en simulaciones aisladas de datos sintéticos, sin desactivar controles reales. Mantener modelo, tarea, presupuesto, fuentes, permisos, parámetros de generación, evaluador y versiones fijos; reportar variantes que no admitan mismo modelo. Medir en corpus sintético (pólizas ficticias, documentos, eventos, reglas contradictorias, precedentes, restricciones por actor, cambio/rollback). Incluir preguntas simples, multi-hop, temporales, conflictos, acceso negado, inyección no dañina y cambios, tarea con subagentes y invalidación de memoria; orden aleatorizado y 3+ repeticiones por configuración/caso en piloto. Fijar gold labels, pruebas negativas y presupuesto antes de ejecutar; aumentar tamaño para inferencia y separar entrenamiento/curación del holdout. Evidenciar run_id, UTC, commits, dataset/hash, versiones, configs, costos, latencia, salida sanitizada, evaluaciones y errores.

Métricas: exactitud de hechos/aritmética (gold), exactitud de decisión, precisión/recall de evidencia, fidelidad y citas verificadas, regla vigente correcta, abstención correcta/overblocking, escapes de autorización (criterio excluyente: cero de los casos negativos; no garantiza ausencia global), freshness/tiempo de revocación, tiempo p50/p95, tokens, costo por decisión correcta y aprobada incluyendo ingestión/indexación, mantenimiento/curación, compute, inferencia, revisión humana y fallos, costo por agente adicional, tiempo de onboarding. Reportar resultados y casos negativos, no extrapolar cifras de Gartner. No pruebas ni costos autorizados por este registro.

Roadmap propuesto:
1. 0–30 días: inventariar contexto y dominios; inventario de autoridad/seguridad, ontología mínima y 1 context product.
2. 31–60: construir fixture sintético, API read-only, retrieval híbrido/semántico y context contracts; golden queries, policy tests y trace manifests.
3. 61–90: integrar agente y subagente sintético, ejecutar piloto solo previa aprobación de presupuesto, medir, endurecer; elegir build vs buy.
4. Posterior: federar ownership, registro/catalogación de context products, promoción/revocación de aprendizajes, extender a más dominios.
Propietarios propuestos: CDO data products/semantics y Data Owners; Knowledge Engineer ontologías/mappings; AI Platform/AgentOps runtime; security/IAM y risk responsables de políticas; negocio aprueba reglas/precedentes; FinOps mide TCO.

## 9. Referencias, fechas/estado y límites (consultadas 2026-12-23)

| Fuente | Hallazgo | Límite |
|---|---|---|
| [Gartner Market Overview](https://www.gartner.com/en/documents/8262457) 2026-08-13; [Trend](https://www.gartner.com/en/documents/8475745) 2026-10-16; [Top Trends](https://www.gartner.com/en/newsroom/press-releases/2026-10-20-gartner-identifies-the-top-strategic-technology-trends-for-2027) 2026-10-20; [AI Context Platforms](https://www.gartner.com/en/articles/ai-context-platforms-agentic-ai-value-gap) material público | Categoría, predicción, criterios, advertencia mercado | Abstracts y texto público, sin metodología completa, no medición |
| [Lewis et al. RAG](https://arxiv.org/abs/2005.11401) 2020-05-22; [Edge et al. GraphRAG](https://arxiv.org/abs/2404.16130) 2024-04-24; [Liu et al. Lost in the Middle](https://arxiv.org/abs/2307.03172) 2023-07-06 | Fundamentos de retrieval, consultas globales y límites de contexto | Resultados acotados a modelos/tareas; se revisaron abstracts |
| [Anthropic Context Engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) 2025-09-29; [Mei et al. Survey](https://arxiv.org/abs/2507.13334) 2025-07-17 | Selección/gestión; taxonomía | Enfoque proveedor y preprint respectivamente |
| [Foundation Capital context graphs](https://foundationcapital.com/ideas/context-graphs-ais-trillion-dollar-opportunity) 2025; [Neo4j decision traces](https://neo4j.com/blog/agentic-ai/context-graph-decision-traces/) 2026-09-08 | Memoria de decisiones y precedentes | Tesis inversora y fabricante; no estándar |
| [Google Knowledge Catalog](https://cloud.google.com/products/knowledge-catalog); [metadata](https://docs.cloud.google.com/knowledge-catalog/docs/metadata-overview); [context sets](https://docs.cloud.google.com/knowledge-catalog/docs/context-sets); [Gemini integration](https://docs.cloud.google.com/gemini/enterprise/docs/connectors/connect-knowledge-catalog) documentación vigente | Active context graph, sets y metadata, conectores | Preview en componentes indicados, comprobar granularidad |
| [Databricks Genie Ontology](https://docs.databricks.com/aws/en/genie/genie-ontology); [release notes](https://docs.databricks.com/aws/en/release-notes/product/2026/november) 2026-11-09; [Genie Agent MCP](https://docs.databricks.com/aws/en/agents/mcp-tools/genie-agent) 2026-12-02 | Ontología GA y MCP preview | Distinguir Genie One vs Genie Agent, plan/cloud |
| [Fabric IQ](https://learn.microsoft.com/en-us/fabric/iq/get-started-with-fabric-iq); [ontology](https://learn.microsoft.com/en-us/fabric/iq/ontology/overview); [Foundry IQ grounding](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-create-agent-foundry-iq); [Purview transition official Partner Center](https://learn.microsoft.com/partner-center/announcements/2026-november) 2026-11-12; [Purview FAQ](https://learn.microsoft.com/en-us/purview/data-governance-faq) | Semántica/grounding preview y retiro de Data Governance | No implica retiro de todo Purview; confirmar migración particular |
| [Snowflake Cortex Agents](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-agents); [transition Cortex Analyst](https://docs.snowflake.com/en/release-notes/2026/other/2026-08-28-cortex-analyst-transition-cortex-agents) 2026-08-28 | Structured + unstructured retrieval y semántica | Herramientas y privilegios dependientes de configuración |
| [Salesforce Data 360 architecture](https://architect.salesforce.com/docs/architect/fundamentals/guide/data-360-architecture); [Engineering context](https://engineering.salesforce.com/how-data-360-builds-trusted-context-the-enduring-layer-for-enterprise-ai/) 2026 | Agent Memory, context packs, provenance y APIs | Documentación de proveedor, no benchmark independiente |
| [Palantir Ontology](https://www.palantir.com/docs/foundry/ontologies); [permissions](https://www.palantir.com/docs/foundry/object-permissioning/ontology-permissions) | Objetos, relaciones, acciones, permisos | Migración de permisos para ontologías existentes |
| [Neo4j Context Engine](https://neo4j.com/product/context-engine/); [anuncio](https://neo4j.com/press-releases/neo4j-context-engine/) 2026-10-20 | Ontología, memoria validada, MCP y APIs | Private preview al corte |
| [Stardog](https://www.stardog.com/platform); [Atlan](https://docs.atlan.com/agents/how-tos/build-an-enterprise-context-layer); [Glean](https://www.glean.com/enterprise-context/enterprise-graph) | Semántica, metadata y búsqueda corporativa | Páginas oficiales, capacidades no auditadas |
| [AgentCore Memory vs RAG](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory-ltm-rag.html) | Memoria y conocimiento autoritativo complementarios | No plataforma completa por sí sola |
| [MCP Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) versión 2026-07-28; [W3C RDF](https://www.w3.org/RDF/) 2014; [PROV](https://www.w3.org/TR/prov-overview/) 2013 | Transporte, semántica y procedencia | No sustituye gobierno de negocio |
| [OWASP LLM01:2026](https://genai.owasp.org/llm2026/llm012026-prompt-injection/); [ARES](https://arxiv.org/abs/2311.09476) 2023; [RAGAS](https://arxiv.org/abs/2309.15217) 2023 | Amenazas y evaluación de RAG | Métricas de LLM judges no reemplazan gold ni gates |

## 10. Síntesis y artículo potencial

**El dato describe qué ocurrió; el contexto explica cómo interpretarlo; la política determina qué puede hacer el agente.** Separar esas responsabilidades. La evolución propuesta de Data & AI Governance es gestionar contexto como producto versionado, autorizado y evaluado en runtime, no depender de la memoria del modelo. Predicciones propias para 2027: convergencia catálogo/semántica/runtime; nuevos roles Knowledge Engineer/Context Product Owner; contratos portables y gobernanza de aprendizaje; métricas por decisión aceptada. Son hipótesis, no certezas.

Sin pruebas de desempeño, seguridad ni verificación contractual. No se han usado datos de clientes, credenciales ni infraestructura pagada. La evaluación funcional documental no equivale a un benchmark experimental. 
