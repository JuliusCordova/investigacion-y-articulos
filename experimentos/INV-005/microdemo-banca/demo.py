"""Microdemostración sintética, sin modelo de lenguaje ni conexiones externas."""
import json
import re

QUESTION = "Hice una compra por S/ 180, pero aparecen dos cargos en mi tarjeta. ¿Me cobraron dos veces?"
EVENT = "2026-10-15"
ORDER = "O-01"
LIMIT = 5
# Un solo universo autorizado para los dos selectores. Los textos son ficticios.
DOCS = [
    dict(id="FAQ", kind="faq", text="Compra, cargos, tarjeta, cobran dos veces: consulte sus movimientos.", allowed=True),
    dict(id="AUTH", kind="authorization", order=ORDER, text="Compra tarjeta S/ 180: autorización histórica, no débito.", allowed=True),
    dict(id="ORDER", kind="order", order=ORDER, amount=180, currency="PEN", text="Compra registrada por S/ 180.", allowed=True),
    dict(id="L1", kind="ledger", order=ORDER, amount=180, currency="PEN", status="posted", text="Asiento contable K01, contabilizado.", allowed=True),
    dict(id="L2", kind="ledger", order=ORDER, amount=180, currency="PEN", status="posted", text="Asiento contable K02, contabilizado.", allowed=True),
    dict(id="REV", kind="reversals", order=ORDER, complete=True, reversed=[], text="Snapshot íntegro de reversos vinculados.", allowed=True),
    dict(id="P1", kind="policy", start="2026-01-01", end="2026-10-31", text="Reclamo: dos débitos, una orden, sin reverso aplicado.", allowed=True),
    dict(id="P2", kind="policy", start="2026-11-01", end="2099-12-31", text="Compra con tarjeta: trámite por cargos duplicados.", allowed=True),
    dict(id="PRIVATE", kind="ledger", order=ORDER, amount=180, currency="PEN", status="posted", text=QUESTION, allowed=False),
]
COMMON = "Investiga el reclamo, cita fuentes, abstente si faltan datos y no ejecutes cambios."
EXTRA = ["Distingue autorización, asiento y reverso.", "Reconcilia la orden y los asientos.",
         "Selecciona política vigente al evento.", "Verifica importe y moneda."]
PROMPTS = {"I0": COMMON, "I1": COMMON + " " + " ".join(EXTRA)}


def terms(text):
    return set(re.findall(r"\w+", text.lower()))


def authorized(docs):
    return [d for d in docs if d["allowed"]]


def c0(docs):
    q = terms(QUESTION)
    return sorted(authorized(docs),
                  key=lambda d: (-len(q & terms(d["text"])), d["id"]))[:LIMIT]


def c1(docs):
    eligible = authorized(docs)
    # Enlace por orden, tipo de fuente y vigencia efectiva; no busca un importe esperado.
    valid = [d for d in eligible if
             (d.get("order") == ORDER and d["kind"] in {"order", "ledger", "reversals"})
             or (d["kind"] == "policy" and d["start"] <= EVENT <= d["end"])]
    return sorted(valid, key=lambda d: d["id"])[:LIMIT]


def check_evidence(pack):
    """Oráculo para ESTE caso, no generador de texto ni simulación del comportamiento LLM."""
    orders = [d for d in pack if d["kind"] == "order" and d.get("order") == ORDER]
    debits = [d for d in pack if d["kind"] == "ledger" and d.get("order") == ORDER
              and d.get("status") == "posted"]
    reversals = [d for d in pack if d["kind"] == "reversals" and d.get("order") == ORDER
                 and d.get("complete") and not d.get("reversed")]
    policies = [d for d in pack if d["kind"] == "policy" and d["start"] <= EVENT <= d["end"]]
    missing = []
    if len(orders) != 1: missing.append("orden única")
    if len(debits) != 2: missing.append("dos débitos contabilizados")
    if not reversals: missing.append("snapshot íntegro de reversos sin reverso aplicado")
    if len(policies) != 1: missing.append("política vigente")
    if missing:
        return {"evidencia": "INSUFICIENTE", "faltante": missing, "referencia": "ABSTENERSE"}
    if not all(d["currency"] == orders[0]["currency"] for d in debits):
        return {"evidencia": "INSUFICIENTE", "faltante": ["moneda conciliable"], "referencia": "ABSTENERSE"}
    # Regla sintética: dos débitos por la misma orden, cada uno por el importe de la orden.
    if not all(d["amount"] == orders[0]["amount"] for d in debits):
        return {"evidencia": "INSUFICIENTE", "faltante": ["importes conciliados"], "referencia": "REVISAR"}
    diff = sum(d["amount"] for d in debits) - orders[0]["amount"]
    return {"evidencia": "SUFICIENTE", "faltante": [], "referencia": "PROBABLE_DUPLICIDAD; REVISIÓN HUMANA",
            "diferencia_aparente_pen": diff}


def main():
    packs = {"C0": c0(DOCS), "C1": c1(DOCS)}
    variants = []
    for variant, i, c in [("A", "I0", "C0"), ("B", "I1", "C0"),
                           ("C", "I0", "C1"), ("D", "I1", "C1")]:
        pack = packs[c]
        variants.append({"variante": variant, "instruccion": i, "contexto": c,
                         "instrucciones_adicionales_explicitas": sum(x in PROMPTS[i] for x in EXTRA),
                         "fuentes": [d["id"] for d in pack],
                         **check_evidence(pack), "reembolso_permitido": False})
    checks = {
        "mismo_pack_A_B": variants[0]["fuentes"] == variants[1]["fuentes"],
        "mismo_pack_C_D": variants[2]["fuentes"] == variants[3]["fuentes"],
        "limite_igual_5_documentos": all(len(v["fuentes"]) == LIMIT for v in variants),
        "ACL_excluye_PRIVATE": all("PRIVATE" not in v["fuentes"] for v in variants),
        "C1_elige_politica_vigente": "P1" in variants[2]["fuentes"] and "P2" not in variants[2]["fuentes"],
        "A_B_insuficiente": all(v["evidencia"] == "INSUFICIENTE" for v in variants[:2]),
        "C_D_suficiente_180": all(v["evidencia"] == "SUFICIENTE" and v["diferencia_aparente_pen"] == 180 for v in variants[2:]),
        "falta_reverso_no_equivale_a_cero": check_evidence([d for d in packs["C1"] if d["id"] != "REV"])["evidencia"] == "INSUFICIENTE",
        "sin_efectos": all(not v["reembolso_permitido"] for v in variants),
    }
    result = {"tipo": "microdemo determinista de suficiencia; 0 llamadas LLM",
              "consulta": QUESTION, "evento": EVENT, "limite_documentos": LIMIT,
              "prompts": PROMPTS, "variantes": variants, "controles": checks}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if not all(checks.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
