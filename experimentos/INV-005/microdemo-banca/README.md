# Microdemostración INV-005 — un reclamo, cuatro combinaciones

Diseño de prueba **ilustrativo y determinista**, separado del protocolo principal de 24 casos. No usa LLM, APIs, datos reales ni sistemas bancarios. No mide la eficacia de prompting, la precisión de un agente ni un efecto causal generalizable. El caso sintético fue elegido para demostrar una limitación de recuperación léxica; no es una muestra representativa.

Pregunta: ¿puede una instrucción mejor compensar que falte evidencia? El código muestra si el paquete permite verificar una clasificación de probable duplicidad conforme a una regla ficticia. Registra las instrucciones adicionales explícitas de I1; contar frases no mide comprensión del modelo.

- C0: búsqueda por coincidencia de palabras, top 5; desempate por ID. C1: enlace por orden y tipo de fuente, política válida al evento; top 5 ordenados por ID. Igual universo autorizado y límite de documentos (no equivalencia de tokens).
- A=I0/C0, B=I1/C0, C=I0/C1, D=I1/C1. El oráculo evalúa evidencia, no lee ni interpreta prompts. Esperado: si C0 omite datos obligatorios, A/B deben abstenerse; si C1 incluye orden, dos débitos, snapshot completo de reversos y política vigente, C/D permiten recomendación de revisión.
- I0 ya incluye objetivo, citas, abstención y prohibición de cambios. I1 especifica cuatro comprobaciones. El eventual beneficio de esa precisión sobre una respuesta LLM queda por medir.
- Controlar igualdad de paquetes A/B y C/D, límite de documentos, ACL, vigencia, suficiencia y caso de reversos ausentes. El campo de reembolso denegado es un invariante estático del demostrador, no una prueba de enforcement de PROXI.

Ejecutar Python 3.10+ (biblioteca estándar):
```sh
python demo.py
```

Si algún control falla, el script sale con código 1. Los resultados y manifest se conservan por separado. El benchmark factorial completo sigue pendiente.
