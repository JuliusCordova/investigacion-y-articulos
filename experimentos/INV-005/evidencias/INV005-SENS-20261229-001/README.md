# INV005-SENS-20261229-001 — Sensibilidad de la recuperación

**Ejecutado:** 2026-12-29 23:23:48 UTC. Python 3.12.16; salida 0; 0 llamadas LLM. 4/4 controles estructurales aprobados. Esta es una **nueva reproducción exploratoria** posterior a la revisión del carrusel, no recuperación de una ejecución anterior. El script y fixture fueron verificados contra [commit baaff23](https://github.com/JuliusCordova/investigacion-y-articulos/commit/baaff2315c3687db7b48ce68e9d083f1ac1fa792) antes de ejecutar.

## Resultados observados

| Escenario | k | Asientos | Política vigente | Snapshot reversos | Evidencia |
|---|---:|---:|---|---|---|
| S1_BASE | 5 | 0/2 | Sí | No | INSUFICIENTE |
| S2_TOP7 | 7 | 2/2 | Sí | No | INSUFICIENTE |
| S3_TOP8 | 8 | 2/2 | Sí | Sí | SUFICIENTE |
| S4_ALIAS_SINGULAR (+ «cargo» en L1/L2) | 5 | 0/2 | Sí | No | INSUFICIENTE |
| S5_ALIAS_PLURAL (+ «cargos» en L1/L2) | 5 | 0/2 | Sí | No | INSUFICIENTE |
| S6_ENRIQUECIDO (+ «cargo S/ 180» en L1/L2) | 5 | 1/2 | No | No | INSUFICIENTE |
| S7_RELACIONES | 5 | 2/2 | Sí | Sí | SUFICIENTE |

La búsqueda léxica original cuenta palabras exactas en común: FAQ=5, AUTH=4, ORDER=4, P2=4, P1=2, L1=L2=REV=0. Solo se recupera 1 asiento al añadir **«cargo S/ 180»**: ambos obtienen 2 coincidencias por S y 180; el desempate por ID selecciona L1 en quinto lugar y desplaza P1. Añadir solo «cargo» (singular) no altera puntuación; «cargos» eleva cada asiento a 1, insuficiente frente al quinto resultado. Los negativos se preservan.

La lámina 8 debe decir **«Añadir “cargo S/ 180” a los asientos — entra un cargo, sale la política vigente»** si desea conservar su ilustración. Alternativa fiel al alias literal: «Añadir solo “cargo” no cambia el paquete». El resultado top 7 y top 8 se reproduce. La recuperación por relación reúne la evidencia necesaria con 5 documentos en este único fixture.

No se probó recuperación semántica, ningún modelo de lenguaje ni efectos de instrucciones. Un conjunto de ocho documentos es artificialmente pequeño; recuperar los ocho no implica escalabilidad ni superioridad generalizable. No hay reembolso ni decisión bancaria real.

[Manifest](manifest.json) · [Resultados completos](resultado.json) · [Script](../../microdemo-banca/sensibilidad.py) · [Microdemo original](../INV005-MICRO-20261229-001/README.md)
