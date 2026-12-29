# INV005-MICRO-20261229-001 — Microdemostración ejecutada
Fecha UTC: 2026-12-29T22:36:59Z. Python 3.12.16, salida 0, 0 invocaciones a LLM. Diseño y fuente versionados antes de correr en [commit 3fdbf70](https://github.com/JuliusCordova/investigacion-y-articulos/commit/3fdbf7041db7e1a509adfb7806560bd2f767cab6).

| Variante | Fuentes necesarias disponibles | Referencia por regla ficticia |
|---|---|---|
| A: I0+C0 | Insuficiente | Abstenerse |
| B: I1+C0 | Insuficiente | Abstenerse |
| C: I0+C1 | Suficiente | Probable duplicidad, revisión humana; diferencia aparente S/ 180 |
| D: I1+C1 | Suficiente | Probable duplicidad, revisión humana; diferencia aparente S/ 180 |

9/9 controles deterministas pasaron. Entre ellos: mismo pack por par, límite de cinco documentos, exclusión de fuente ACL-denegada, selección de política vigente y abstención ante estado de reversos ausente. Los paquetes C0 omiten ambos asientos y el snapshot de reversos; C1 recupera ambos, la orden, la versión válida y el snapshot. Reembolso denegado por invariante estático; no es prueba real de PROXI.

**Interpretación:** para este fixture, las instrucciones adicionales no añaden evidencia faltante. C1 hace suficiente el estado informativo para una regla de referencia. I0 e I1 no fueron ejecutadas por un modelo; no se midió efecto de prompt ni interacción, ni superioridad generalizable. Este ejemplo no sustituye el benchmark factorial de 24 casos. Ningún dato real ni acción externa.

[Manifest](manifest.json) · [Resultado íntegro](resultado.json) · [Código y diseño](../../microdemo-banca/README.md)
