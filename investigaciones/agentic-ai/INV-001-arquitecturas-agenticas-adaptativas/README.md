# INV-001 — Arquitecturas agénticas adaptativas: agentes dinámicos y subagentes

**Fecha de corte:** 2026-12-22 • **Estado:** investigación documental inicial completada; diseño experimental propuesto; sin pruebas propias ejecutadas.  
**Título editorial tentativo:** Más allá de los sistemas multiagente: la era de las arquitecturas agénticas adaptativas.  
**Pregunta:** ¿Cuándo aporta valor cambiar la composición y la topología de un sistema agéntico mientras está ejecutando una tarea?

## Resumen ejecutivo

En vez de construir un agente permanente por cada caso, exploramos un sistema capaz de resolver directamente, cargar capacidades, seleccionar especialistas existentes o crear instancias efímeras con objetivos delimitados. No se trata de entrenar un nuevo modelo por subagente: durante una ejecución se puede instanciar el mismo LLM o uno distinto, con contexto, herramientas, instrucciones y presupuesto específicos.

**Hipótesis propia:** una arquitectura capaz de escoger modo de ejecución según dependencias, necesidad de aislamiento, costo, riesgo y complejidad puede mejorar la relación calidad/costo/latencia frente a topologías fijas. No es una conclusión comprobada de nuestra investigación.

## 1. Clasificación conceptual propuesta (no estándar de la industria)

| Nivel | Patrón | Qué varía durante la ejecución |
|---|---|---|
| 1 | Agente único | Decisiones y uso de herramientas; posible carga de skills. |
| 2 | Multiagente estático | Trabajo de especialistas diseñados previamente; composición fija. |
| 3 | Selección dinámica | Subconjunto de agentes predefinidos activos por tarea. |
| 4 | Generación dinámica | Nuevas instancias temporales con contrato, contexto y herramientas acotadas. |
| 5 | Sistema adaptativo/autoorganizado | Equipo, enlaces de comunicación, asignación y modo de ejecución bajo políticas. |

Selección dinámica no es lo mismo que instanciación efímera. Instanciación efímera desde una plantilla tampoco equivale a autorizar un agente generado arbitrariamente. El grado de dinamismo debe ser explícito.

## 2. Evidencia externa y límites

- **Anthropic Research:** patrón orquestador-trabajadores. El líder crea investigadores especializados en paralelo, sintetiza y decide si requiere delegación adicional. En su evaluación interna de investigación, Opus 4 + subagentes Sonnet 4 superó al agente individual Opus 4 en **90,2% relativo**; no son puntos porcentuales ni precisión absoluta. En sus datos, interacciones agénticas usaron unos 4x tokens y sistemas multiagente unos 15x tokens frente a chat convencional, no 15x frente al agente único. Resultados de proveedor, específicos de ese sistema. [R02]
- **Kim et al. / Google Research:** la versión inicial (9-dic-2025) y el artículo de Google Research (28-ene-2026) describen **180 configuraciones**, cuatro benchmarks y una mejora relativa de 80,9% para coordinación centralizada en Finance-Agent. La **versión 3 (8-abr-2026)** amplía la evaluación a **260 configuraciones, seis benchmarks, cinco arquitecturas y tres familias de LLM**. Su rango de cambio relativo frente a un agente único va de **+80,8%** (Finance-Agent, coordinación centralizada) a **−70,0%** (PlanCraft, agentes independientes); todas las variantes multiagente degradaron el rendimiento en PlanCraft entre 39% y 70%. El modelo de selección identifica la arquitectura de mayor rendimiento en el **87% de las configuraciones retenidas** de su evaluación con validación cruzada dentro del dominio. No equivale a garantizar esa precisión en nuevos dominios. [R03–R04, R21]
- **Alcance del estudio:** compara topologías multiagente bajo condiciones controladas de cómputo, herramientas y prompts. No mide específicamente el efecto causal de crear subagentes efímeros en tiempo de ejecución. Lo utilizamos como evidencia de que la elección de coordinación depende de la estructura de la tarea, no como demostración de nuestra Agent Factory ni de la arquitectura adaptativa propuesta. [R21]
- **Skills dinámicas:** Anthropic propone empaquetar instrucciones, scripts y recursos especializados que un agente carga progresivamente según necesidad. Es un mecanismo diferente de iniciar un contexto de razonamiento independiente. Ambos pueden coexistir. [R05–R06]
- **MAST:** estudia fallos de especificación/diseño, desalineamiento entre agentes y verificación/terminación; identifica 14 modos de fallo. No basta con hacer crecer el número de especialistas. [R11]
- AutoAgents, DyLAN, AgentVerse y Magentic-One aportan antecedentes de formación de equipos, selección dinámica y planificación/replanificación. AgentSpawn, AdaptOrch y ACTS se registran como líneas recientes a profundizar, con resultados que requieren revisión metodológica independiente. [R07–R10, R12–R14]

Las cifras anteriores son resultados reportados por sus autores, no experimentos propios ni garantías operativas.

**Trazabilidad del cambio (2026-12-22):** al revisar la publicación editorial se verificó la versión 3 del paper (R21); se preserva el resultado original (R03/R04) y se emplea la versión revisada como referencia principal. Los valores redondeados +81% y −70% son adecuados para comunicación ejecutiva si se explicita que son relativos a un agente único en benchmarks específicos. Ver [matriz de afirmaciones y versiones](referencias.md#matriz-de-afirmaciones-cuantitativas).

## 3. Agente único con skills frente a subagentes

| Criterio | Único + skills | Subagentes dinámicos |
|---|---|---|
| Contexto | Principal, con carga selectiva | Aislado por especialista, con síntesis |
| Dependencias secuenciales | Suele favorecer continuidad | Puede introducir costo de coordinación |
| Paralelismo | Limitado por el patrón de ejecución | Adecuado para ramas independientes |
| Herramientas y autoridad | Capacidades autorizadas del agente | Permisos específicos por contrato |
| Operación | Menor complejidad inicial | Trazabilidad, agregación y terminación adicionales |

Regla investigable: empezar por el patrón más simple adecuado; escalar cuando el valor del contexto aislado o paralelismo justifique el costo. No afirmar que Anthropic abandonó los sistemas multiagente: publica y usa ambos enfoques.

## 4. Arquitectura conceptual propia

```mermaid
flowchart TD
    U[Solicitud] --> M[Master Agent]
    M --> O[Adaptive Orchestrator]
    O --> S[Agente único + Skills]
    O --> R[Agent Registry]
    O --> F[Agent Factory]
    F --> C[Contrato de agente validado]
    R --> C
    C --> W[Subagentes temporales autorizados]
    W --> V[Evaluación y síntesis]
    S --> V
    V --> D{Resultado suficiente?}
    D -->|No, dentro de límites| O
    D -->|Sí| X[Resultado y evidencia]
    P[Policy Engine / Proxy] -. autorización .-> C
    P -. control de herramientas .-> W
    L[Lifecycle, presupuesto y observabilidad] -. seguimiento .-> O
    L -. seguimiento .-> W
```

- Master Agent: responsable de la solicitud y síntesis global.
- Adaptive Orchestrator: estima complejidad, dependencias, valor marginal y restricciones; escoge modo de ejecución.
- Agent Registry y Skill Registry: descubren capacidades autorizadas.
- Agent Factory: instancia a partir de plantillas y contratos validados, nunca concede autoridad por sí sola.
- Policy Engine/Proxy: aplica control determinista, mínimo privilegio, límites de tokens, concurrencia, profundidad y timeouts; requiere HITL cuando corresponde.
- Evaluator: comprueba consistencia, evidencia y criterios de aceptación.
- Lifecycle Manager: cancela, desactiva y registra terminación; impide expansión ilimitada.
- Observabilidad: identifica run, agente padre, hijos, herramientas, costos, eventos de política, errores y artefactos.

MCP estandariza conectividad con herramientas, recursos y sistemas externos; A2A facilita descubrimiento y comunicación con agentes remotos. Ninguno sustituye control de autorización, selección de topología o contratos. [R17–R18]

## 5. Contrato ilustrativo (no desplegado)

```json
{
  "agent_id": "data-lineage-worker-001",
  "parent_agent": "master-governance-agent",
  "objective": "Analizar linaje de datos sintéticos de ventas",
  "lifecycle": "ephemeral",
  "skills": ["data_lineage", "metadata_analysis"],
  "allowed_tools": ["catalog_search", "lineage_query"],
  "execution_policy": {
    "max_iterations": 8,
    "max_tokens": 12000,
    "timeout_seconds": 120,
    "allow_subagent_creation": false,
    "access_mode": "read_only"
  },
  "output_contract": {
    "schema": "LineageAssessment",
    "evidence_required": true
  }
}
```

Valores ilustrativos, no configuraciones probadas. El runtime debe hacerlos cumplir. El LLM puede proponer; el control externo autoriza o rechaza. La especialización no amplía permisos del padre.

## 6. Caso de aplicación hipotético: gobierno de datos

Una consulta solicita evaluar impacto de incorporar información financiera y personal a una plataforma analítica. El orquestador podría elegir cinco ramas: calidad, privacidad, linaje, arquitectura, cumplimiento. Cada una recibe solo datos autorizados y devuelve hallazgos con evidencia; el padre consolida, valida y finaliza instancias. Ante una consulta simple puede cargar una skill sin delegar.

Caso ilustrativo, no evidencia de implementación en una plataforma específica ni cliente real. Integración conceptual futura con patrones Master, Domains, PROXI y Agent Contracts; validar su compatibilidad con los diseños vigentes antes de publicar atribuciones o implementar.

## 7. Tecnologías candidatas

- Google ADK: delegación y flujos dinámicos (verificar nivel de instanciación).
- OpenAI Agents SDK: manager/agents-as-tools y handoffs.
- Microsoft Agent Framework: Magentic, planificación y replanificación.
- LangChain Deep Agents: delegación y contextos independientes.
- Anthropic: Research, Skills y context engineering.

En cada alternativa distinguir soporte documentado de componente propio por implementar; no suponer paridad de capacidades. [R02, R05, R06, R15–R19]

## 8. Investigación experimental

Comparar A agente único + tools, B agente único + skills, C equipo estático, D selección de catálogo, E generación temporal, F arquitectura híbrida adaptativa. Medir éxito, precisión/evidencia, costo por éxito, tokens, latencia p50/p95, coordinación, violaciones de política y resiliencia. Protocolo con comparabilidad en [experimentos/INV-001](../../../experimentos/INV-001/protocolo.md).

## 9. Próximos pasos

1. Revisar en profundidad literatura y categorización metodológica; registrar fuentes nuevas.
2. Implementar POC mínima de seis modos con herramientas sintéticas y un evaluador determinista.
3. Ejecutar benchmark preregistrado con controles equivalentes y registrar evidencia.
4. Analizar resultados, incluso negativos; publicar propuesta técnica y artículo de LinkedIn con fuentes.

Ver [referencias](referencias.md). No hay pruebas propias ejecutadas al corte de este documento.
