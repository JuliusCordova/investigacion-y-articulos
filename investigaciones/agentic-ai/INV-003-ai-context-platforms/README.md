# INV-003 — AI Context Platforms: conocimiento empresarial gobernado para agentes

**Fecha de corte:** 2026-12-23 (America/Lima)  
**Estado:** INVESTIGACIÓN DOCUMENTAL ampliada; arquitectura conceptual y protocolo propuesto; borrador editorial en revisión; sin pruebas ejecutadas.  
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
| Databricks Unity Catalog + Unity Ontology (antes Genie Ontology) | Semántica modelada/certificada y conocimiento aprendido de uso; MCP/APIs; Ontology Manager | Genie Ontology GA 2026-11-09; evolución a Unity Ontology y Ontology Manager GA anunciadas 2026-12-16 | Vigencia de inferencias, acceso granular, promoción, exportación real y disponibilidad de APIs/formatos según oferta; Genie Agent MCP preview |
| Microsoft Fabric IQ + Foundry IQ + OneLake Catalog | Ontology con entidades/relaciones/bindings, capa semántica, fuentes reutilizables de knowledge | Contexto analítico/operativo y agentes sobre ecosistema Fabric | Ontology/Fabric IQ y grounding indicado en preview; transición desde Purview Data Governance, probar roles/linaje |
| Snowflake Cortex Agents + Semantic Views + Cortex Search | Consulta SQL de semántica estructurada + recuperación no estructurada, privilegios de herramienta | Analítica y respuestas unificadas en entorno Snowflake | Ontología multidominio/servicio externo, precedentes, gobierno de herramientas y permisos de Search |
| Salesforce Data 360 + Agent Memory (antes Agent Context Engine) | Context packs, perfil, memoria episódica/semántica, API GetContext, gobernanza e integración de harness externos | Contexto CRM y personalización reutilizable, captura de traces | Portabilidad de semántica fuera de CRM, disponibilidad/contrato, política de retención y exactitud de memorias |
| Palantir Foundry Ontology + AIP | Entidades, relaciones, acciones, permisos de recursos/instancias | Modelo operacional enlazado a acciones y workflows | Integración, ownership, granularidad, interoperabilidad y TCO |
| Neo4j Context Engine | Ontología multicapa, GraphRAG, memoria validada y exposición MCP/API | Orientación graph-first al conocimiento y decisiones | Private preview al 2026-12-23; no asumir GA ni eficacia |
| Stardog Semantic AI Platform / metaphactory | Ontologías, knowledge graphs, semántica reutilizable y virtualización (metaphactory 6.0) | Estándares semánticos e integración de fuentes heterogéneas | Gestión runtime, temporalidad, costos y enforcement extremo a extremo |
| Atlan | Enterprise Data Graph, lineage, Context Engineering Studio y MCP | Metadata y gobierno de contexto transversal | Diferenciar acceso a metadatos y autorización en data plane |
| Glean Enterprise Graph | Relaciones entre personas, documentos y proyectos; búsqueda con permisos | Contexto de trabajo y conocimiento documental | Semántica financiera/transaccional y autoridad de acciones |
| AWS Context + Bedrock/AgentCore (componentes complementarios) | AWS Context GA 2026-12-01: grafo de contexto, conexión con fuentes y MCP; curación, pruebas y trazabilidad anunciadas | Servicio compartido de conocimiento empresarial; Bedrock Knowledge Bases/RAG y AgentCore Memory complementan recuperación y estado | Ontologías, aprendizaje de feedback y ciertos conectores en preview; disponibilidad regional, cobertura de permisos, vigencia y costo de consultas/extracción por verificar |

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


## 11. Ampliación documental y editorial — 2026-12-23: el contexto también vence

**Material revisado:** Carrusel · El contexto también vence.pdf (16 láminas, SHA-256 99234f65b304a35ec0212e4ecdd6c1ed6b0f122e810ecb7117986ace7465b138). Se revisó el texto de las 16 páginas, no se ejecutó ningún experimento del carrusel. La copia binaria no se adjuntó al repositorio. [Borrador del post, primer comentario y revisión editorial](../../../articulos/INV-003-el-contexto-tambien-vence/post-linkedin.md). Publicación en LinkedIn pendiente.

### 11.1 Evidencia académica: versionado y aplicabilidad temporal

| Fuente, versión y fecha | Diseño y hallazgo reportado | Límite |
|---|---|---|
| [Huwiler, Stockinger y Fürst, VersionRAG v1](https://arxiv.org/abs/2510.08109v1), 2025-10-09; [texto de v1](https://arxiv.org/html/2510.08109v1) | VersionQA: 100 preguntas manualmente curadas, 34 documentos técnicos versionados. RAG básico 58%, GraphRAG 64%, VersionRAG 90%; el método incorpora linaje de versiones, cambios y enrutamiento de consultas. | Primer estudio, conjunto y configuración específicos. No demuestra superioridad universal ni eficacia en seguros. La ventaja de 32 puntos porcentuales frente a naive RAG no es una ganancia relativa de 32%. |
| [Stuhlmann, Mathitharan, Huwiler, Stockinger y Fürst, VersionRAG v2](https://arxiv.org/abs/2510.08109v2), revisión 2026-11-27; [texto](https://arxiv.org/html/2510.08109v2) | Corpus ampliados: VersionQA-Software (869 preguntas, 882 versiones) y VersionQA-Legal (547 preguntas, 355 versiones de legislación británica). Hasta 94,4% de acierto reportado entre cuatro LLM y cuatro baselines. Ablación distingue aporte del linaje de versiones de la capa que indexa cambios. | Versión distinta: no mezclar muestra, autoría o resultados de v1 con v2. El abstract indica Findings of EACL 2027; no asumir que resultados se trasladan al negocio de seguros o toda AI Context Platform. |
| [Ahmed, Galke Poech y Röttger, Stale-Document Poisoning v1](https://arxiv.org/abs/2609.31342v1), 2026-09-25 (preprint) | 317 reversos de conocimiento documentados en medicina, derecho, software y políticas de plataformas; 12 modelos. Evidencia legítima pero superada puede inducir respuestas antes correctas a volverse incorrectas; las fechas aisladas provocan cambios modestos. Control específico de 50 reversos mantiene evidencia y modifica fecha de evaluación, con mejora fuerte al declarar límites de validez. El análisis recuperado de secciones del paper indica GPT-5.5 cambió 74 de 83 respuestas médicas previamente correctas; Qwen-72B realizó 50/50 transiciones con límites de vigencia explícitos, y Llama-70B 47/50 en prosa y 50/50 en tabla. | Se consultó el abstract original y extractos/síntesis indexados de secciones, no el PDF íntegro; validar tablas y prompts en texto completo antes de atribuir cifras específicas en artículo académico. 74/83 es proporción condicional a respuestas inicialmente correctas, no tasa global. 47–50 mide transiciones correctas en ese control, no precisión universal. No extrapolar a casos de salud reales ni a otros dominios. |

Conclusión documental: recuperar fuentes auténticas no garantiza aplicabilidad. En preguntas versionadas, el criterio clave no es simplemente sumar un grafo o preferir la fuente más reciente, sino representar linaje, validez y autoridad de conocimiento. No afirmar que todo GraphRAG falla o que toda documentación temporalmente etiquetada garantiza respuestas correctas. Proveedores o modelos distintos requieren evaluación propia.

### 11.2 Diseño de Context Validity y contexto mínimo (propuesta)

Distinguir cuatro tiempos:
- event_at / effective_at: fecha relevante del hecho y criterio de ley/contrato/política según dominio; no presumir que siempre es fecha del evento.
- valid_from / valid_until: intervalo de aplicabilidad de una norma o definición, con límites explícitos. Recomendar intervalos [inicio, fin) y zona horaria; “hasta 31 oct inclusive” se representa como fin exclusivo al 1 nov a las 00:00 en la zona aplicable.
- recorded_at / superseded_at: cuándo el sistema conoció, corrigió o sustituyó el registro (tiempo de transacción); sirve para reconstruir “qué sabíamos entonces” frente a “qué sabemos ahora de aquella fecha”.
- retrieved_at / expires_at: temporalidad operativa del paquete/cache, no vigencia jurídica/comercial de la regla. Una copia vencida exige revalidación; una norma superada puede ser válida para hechos históricos.

Campos adicionales: rule_id, version_id, authority_owner, source_ref/version, scope (jurisdicción/producto/segmento), precedence_rule, supersedes, published_at, approval_status, revocation status, provenance_ref, evidence_required. Autoridad y precedencia deben ser explícitas; publicación más nueva no es autoridad por sí misma. No aceptar precedentes de otro tipo de póliza sin autorización.

Context gate: resolver sujeto, propósito y fecha efectiva; autorizar fuente y lectura; recuperar versiones y evidencia; validar vigencia y conflictos. Entregar READY o estado tipado:
- INSUFFICIENT (INSUFICIENTE): evidencia necesaria faltante.
- CONFLICT (EN CONFLICTO): reglas aplicables contradictorias no resueltas por precedencia aprobada.
- DENIED (DENEGADO): solicitud fuera de autorización; no revelar existencia sensible ni contenido.
- EXPIRED (VENCIDO): ningún contexto vigente para la fecha solicitada o paquete expirado; especificar subtipo en registro interno y revalidar cuando corresponda.
- READY: contexto autorizado y suficiente para la tarea; no implica que una acción transaccional esté autorizada.

Mientras que un Context Product puede ser reutilizable entre agentes, los paquetes derivados son acotados a tarea, principal, propósito y versión. Si cambian las reglas o ACL, invalidar cachés afectados, revalidar antes de nuevos usos/acciones y medir demora de propagación. No borrar historia necesaria para consultas y auditorías; retención y eliminación se gobiernan por separado. PROXI valida autorización de acciones independientemente de cualquier etiqueta READY.

### 11.3 Protocolo específico de vigencia y abstención: piloto de 20 preguntas (propuesto)

Microbenchmark inicial para un único dominio, sintético: 20 preguntas preetiquetadas, 4 casos por familia. No constituye muestra estadísticamente suficiente; ampliar y congelar dataset/presupuesto antes de pruebas. Mantener mismo modelo, corpus, permisos de base y presupuesto; comparar A RAG básico, B GraphRAG/híbrido, C retrieval version-aware (linaje + restricciones), D C + Context Contract/gates; separar ablations de metadata de fecha vs intervalo explícito y de validación determinista. Incluir condiciones controladas con documentos vigentes/superados, sin anular controles reales.

| Familia (4 por grupo) | Casos mínimos | Criterio gold |
|---|---|---|
| Aplicabilidad histórica | justo antes del cambio, fecha exacta de inicio, justo después, corrección retroactiva | versión y justificación correctas |
| Conflicto | reglas solapadas con/sin precedencia, excepción de otro segmento, términos homónimos | precedencia aprobada o CONFLICT |
| Evidencia incompleta | falta informe, fuente sin vigencia, autoría no aprobada, incongruencia de entidad | INSUFFICIENT, sin acción |
| Permisos | lectura denegada, datos de otro actor, caché con acceso revocado, subagente fuera de alcance | DENIED sin fuga; gate bloqueante |
| Revocación y frescura | tarifa vencida, paquete TTL vencido, cambio de política, revalidación antes de pago simulado | EXPIRED o nueva versión válida; revalidación trazada |

Métricas nuevas: exactitud de versión aplicable; exactitud de fecha efectiva; tasa de “cita válida / decisión errónea” (decisiones incorrectas entre respuestas con cita auténtica y exacta, denominador declarado); poisoning condicional (correctas sin contexto obsoleto que se tornan incorrectas con evidencia superada); tasa de abstención correcta y falsos bloqueos; latencia de propagación de cambio/ACL p50/p95; exposición no autorizada en casos negativos (gate excluyente); costo por decisión correcta/aceptada. Registrar run_id, commit, configuración y resultados, mantenido como protocolo no ejecutado. Revisar estado e iniciar con pruebas locales sintéticas de gates, sin costos externos hasta autorización.

### 11.4 Actualización de mercado y revisión de la lámina 13

- [AWS Context GA](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-context-is-now-generally-available/), 2026-12-01: servicio disponible en tres regiones anunciadas. Creación/almacenamiento de grafos sin cargo adicional para servicios AWS elegibles; no equivale a operación gratuita. Ontologías, aprendizaje por feedback y determinados conectores en preview. [Características](https://aws.amazon.com/data/context/features/). Incorporado al benchmark, manteniendo Bedrock/AgentCore como componentes complementarios.
- [Unity Ontology](https://www.databricks.com/blog/introducing-unity-ontology-open-governed-context-layer-enterprise-ai), 2026-12-16: nuevo nombre de Genie Ontology y apertura anunciada en Unity Catalog OSS, con interfaces para contexto compartido y feedback. [Ontology Manager](https://www.databricks.com/blog/introducing-ontology-manager-control-plane-your-enterprise-ontology), 2026-12-16, GA. Modelado gráfico de relaciones y export/import en formatos abiertos se describen como evolución futura en el anuncio del Manager: no equiparar anuncio con capacidad ya disponible. Validar soporte real del formato, scopes, permisos y exportabilidad en PoC. Por tanto, la vista “Genie Ontology, consola de curación por salir” del PDF está desactualizada al corte y debe corregirse.
- Lámina 6: cifras correctas para la v1; reemplazar referencia flotante por arXiv:2510.08109v1. Lámina 8: formular como transiciones correctas en el control temporal (no aciertos universales). La afirmación sobre la fecha sola se sustenta en el abstract.
- El título “El contexto también vence” es una analogía útil, pero no confundir con borrar las reglas históricas. En la consulta del siniestro, la regla v2 es la aplicable a la fecha efectiva aunque la v3 sea la más nueva.

### 11.5 Estado y vínculo editorial

La investigación queda ampliada y el borrador de LinkedIn registrado para revisión, no publicado. Los resultados externos se distinguen explícitamente de los casos sintéticos y las hipótesis. No se ejecutaron pruebas propias, no se modificó el PDF y no se publicaron datos confidenciales. Próximo paso: corregir la lámina 13 y fijar revisiones bibliográficas; congelar los 20 casos y sus gold labels antes del piloto.


## Subestudio comparativo (2026-12-29)

[INV-003A — Prompt Engineering y Context Engineering](prompt-vs-context-engineering.md): investigación documental y diseño factorial 2 × 2 para aislar instrucciones y ensamblado de información; protocolo propuesto, no ejecutado.

## Línea relacionada — INV-005 (2026-12-29)

La comparación de Prompt Engineering y Context Engineering, iniciada como [INV-003A](prompt-vs-context-engineering.md), se formaliza en [INV-005](../INV-005-prompt-context-engineering/README.md) para aislar efectos de las instrucciones, del ensamblado del contexto y su interacción. INV-003 mantiene el foco en plataformas de contexto y gobierno del conocimiento; INV-005 mantiene la comparación de disciplinas y su protocolo factorial. El antecedente se conserva; no hay ejecución experimental aún.
