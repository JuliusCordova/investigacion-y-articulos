# El prompt estaba bien. Los cargos no llegaron.

**Fecha:** 2026-12-29 (America/Lima). **Estado:** borrador editorial en revisión; no publicado. Autor: Julio César Córdova Díaz. Carrusel de 15 láminas revisado; PDF original no modificado ni publicado por esta actualización.

## Post recomendado

El cliente dijo «cargo».

El banco lo registró como «asiento».

El buscador recuperó cinco documentos. Ninguno contenía los dos débitos que necesitaba investigar.

¿La solución era mejorar el prompt?

En mi última investigación construí una microdemostración con un reclamo bancario ficticio de S/ 180. Comparé cuatro combinaciones de Prompt Engineering y Context Engineering.

Lo interesante fue descubrir que mejorar las instrucciones no resolvía la ausencia de evidencia. Cambiar la forma de recuperar el contexto sí permitió identificar una probable duplicidad.

No utilicé un LLM en esta prueba. Medí la suficiencia de la evidencia, no la inteligencia del modelo.

De ahí nace una pregunta que propongo incorporar a nuestras revisiones de agentes:

**¿Una persona experta podría resolver el problema utilizando exactamente la información que recibió el agente?**

Antes de reescribir otro prompt, quizás debamos revisar nuestros datos, su significado y las relaciones que los conectan.

El prompt enseña cómo trabajar. El contexto proporciona con qué hacerlo. Y el gobierno determina hasta dónde actuar.

La investigación y el código están abiertos en mi GitHub. Dejo el enlace en el primer comentario.

La última vez que falló uno de tus agentes, ¿revisaste el prompt o lo que tenía delante?

#ContextEngineering #PromptEngineering #AgenticAI #DataGovernance

## Primer comentario sugerido

Para quienes quieran reproducir el ejemplo: el caso es ficticio, los dos mecanismos de recuperación usan las mismas ocho fuentes autorizadas y la comparación principal limita ambos a cinco documentos. No hubo llamadas a LLM. El oráculo verificó suficiencia de evidencia, no calidad de generación ni desempeño de prompting. También registré la sensibilidad al límite y a los términos agregados, con resultados negativos.

Investigación, referencias, protocolo y evidencia: https://github.com/JuliusCordova/investigacion-y-articulos/tree/main/investigaciones/agentic-ai/INV-005-prompt-context-engineering

Evidencia de sensibilidad: https://github.com/JuliusCordova/investigacion-y-articulos/tree/main/experimentos/INV-005/evidencias/INV005-SENS-20261229-001

## Revisión del carrusel y controles previos a publicar

| Lámina | Revisión |
|---|---|
| 1–4 | Mantener el gancho cargo/asiento, caso ficticio y distinción conceptual. El prompt está planteado, no validado por un LLM; aclarar que el buscador léxico no seleccionó los asientos, no que fueran inexistentes. |
| 5–7 | Conteos léxicos y paquetes reproducidos. En la lámina 7 no presentar celdas como respuestas de modelos: describen suficiencia según el oráculo. |
| 8 | Sustituir «Escribir cargo en el asiento» por «Añadir “cargo S/ 180” a ambos asientos» para la condición que recupera L1 y desplaza la política vigente. Añadir solo cargo/cargos no logró recuperar asientos. En top 7 faltó el snapshot de reversos; top 8 fue suficiente. No probamos semántica. |
| 9 | DeclineCraft: cifras verificadas en extractos de tablas 2–3 y sección 4.2; distinguir CAR (abstención correcta) en single-shot RAG híbrido k=5, 300 preguntas no respondibles en el corpus, 27 modelos/40 configuraciones; promedio 56.4%, iterativo 46.4%, bajo este diseño. Qwen3.5 27B corresponde al modo sin thinking. No inferir desempeño bancario ni ranking general. |
| 10 | Preprint McMillan: 9.649 experimentos/11 modelos y diferencias de +2.7% y -7.7% reportadas en resumen del autor. Pendiente verificar unidad exacta (puntos porcentuales frente a porcentaje) y diseño completo en tabla del PDF; si no se verifica antes de publicación, evitar cifras y expresar dependencia del modelo. |
| 11–12 | Separar recuperación, instrucción y permisos; revisar también modelo, herramientas y evaluación si evidencia llegó. Ejemplos intersectoriales ilustrativos, no observaciones de empresas. |
| 13 | Si una persona experta puede resolver con ese paquete, revisar instrucción, modelo, ruido y runtime; si no, investigar contexto/fuentes/permisos y considerar abstención. No asumir que todo problema es de prompt o contexto. |
| 14–15 | Actualizar enlaces a la línea INV-005 y runs específicos; distinguir fuente científica de guía práctica y preprint. Añadir enlace real de LinkedIn solo después de publicar. |

[Afirmaciones y referencias](../../investigaciones/agentic-ai/INV-005-prompt-context-engineering/referencias.md) · [Microdemo](../../experimentos/INV-005/evidencias/INV005-MICRO-20261229-001/README.md) · [Sensibilidad](../../experimentos/INV-005/evidencias/INV005-SENS-20261229-001/README.md).

**Pendiente editorial:** aplicar cambios a PDF original, revisar legibilidad y unidad de McMillan o retirar cifras, aprobar texto, publicar y registrar enlace real. Benchmark LLM principal pendiente.
