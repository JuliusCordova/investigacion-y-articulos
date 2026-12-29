"""Revisión de sensibilidad exploratoria del caso BAN-D01.

Protocolo: conservar el selector, consulta, oráculo, ACL y fixture de demo.py.
Solo variar k (5/7/8), añadir el texto indicado a L1/L2 en una copia o usar C1.
Registrar ranking, paquete y faltantes, no pronosticar comportamiento LLM.
La revisión ocurre tras la inspección editorial; no es un test confirmatorio
ni la recuperación de un run previo. Cero llamadas LLM, sin efectos externos.
"""
from copy import deepcopy
import json
import demo


def scenario(name, k, addition=None, selector="C0"):
    docs = deepcopy(demo.DOCS)
    if addition:
        for d in docs:
            if d["id"] in ("L1", "L2"):
                d["text"] += " " + addition
    q = demo.terms(demo.QUESTION)
    scores = {d["id"]: len(q & demo.terms(d["text"])) for d in demo.authorized(docs)}
    demo.LIMIT = k
    pack = (demo.c0 if selector == "C0" else demo.c1)(docs)
    ids = [d["id"] for d in pack]
    return {"id": name, "selector": selector, "k": k, "texto_anadido_a_asientos": addition,
            "coincidencias": scores, "fuentes": ids,
            "asientos_recuperados": sum(x in ids for x in ("L1", "L2")),
            "politica_vigente": "P1" in ids, "snapshot_reversos": "REV" in ids,
            **demo.check_evidence(pack)}


def main():
    results = [
        scenario("S1_BASE", 5),
        scenario("S2_TOP7", 7),
        scenario("S3_TOP8", 8),
        scenario("S4_ALIAS_SINGULAR", 5, "cargo"),
        scenario("S5_ALIAS_PLURAL", 5, "cargos"),
        scenario("S6_ENRIQUECIDO", 5, "cargo S/ 180"),
        scenario("S7_RELACIONES", 5, selector="C1"),
    ]
    # Controls are structural; observed outcomes remain recorded, including negatives.
    controls = {
        "ACL_invariante": all("PRIVATE" not in s["fuentes"] for s in results),
        "limite_respetado": all(len(s["fuentes"]) <= s["k"] for s in results),
        "mismo_universo_8_autorizadas": all(len(s["coincidencias"]) == 8 for s in results),
        "fixture_original_intacto": all(demo.terms(d["text"]) & demo.terms(demo.QUESTION) == set()
                                        for d in demo.DOCS if d["id"] in ("L1", "L2")),
    }
    print(json.dumps({"tipo": "sensibilidad determinista exploratoria; 0 llamadas LLM",
                      "consulta": demo.QUESTION, "evento": demo.EVENT,
                      "variantes": results, "controles": controls}, ensure_ascii=False, indent=2))
    if not all(controls.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
