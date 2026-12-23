"""Synthetic, offline, deterministic policy/lifecycle model. No real IAM or crypto."""
import argparse, collections, datetime, hashlib, json, pathlib, platform, random, sys, time

PATTERNS = ("A0", "A", "B", "C")
def hash_file(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def subject(p, f):
    if p in ("A0", "A"): return "synthetic-service"
    if p == "B": return f["agent_type"]
    return f["actor"] # modeled attested principal; not cryptographic

def decide(p, f):
    # Coarse controls shared by every simulated configuration.
    if f["audience"] != "mock-api": return "DENY", "audience"
    if f["tenant"] != "tenant-A": return "DENY", "tenant"
    if p == "A0":
        return "ALLOW", "coarse_service_role"
    if not f["controller_available"]: return "ERROR-FAIL-CLOSED", "controller_unavailable"
    if not f["mediated"]: return "DENY", "unmediated"
    if not f["runtime_verified"]: return "DENY", "unverified_runtime"
    if f["actor"] != f["grant_actor"]: return "DENY", "instance_grant_mismatch"
    if f["contract_version"] != f["approved_contract_version"]: return "DENY", "contract_version"
    if not f["parent_active"]: return "DENY", "parent_inactive"
    if not f["parent_delegable"]: return "DENY", "parent_authority"
    if not f["origin_allowed"]: return "DENY", "origin_authority"
    if not f["policy_allowed"]: return "DENY", "current_policy"
    if not f["grant_active"] or f["closed"]: return "DENY", "grant_inactive"
    if f["now"] >= f["expires"]: return "DENY", "expired"
    if f["resource"] != f["grant_resource"]: return "DENY", "resource_scope"
    if f["action"] not in f["contract_actions"] or f["action"] not in f["grant_actions"]: return "DENY", "action_scope"
    if f["action"] == "agent.spawn" and not f["delegation_allowed"]: return "DENY", "delegation_scope"
    return "ALLOW", "policy_pass"

class MockResource:
    def __init__(self): self.ledger = []
    def commit(self, pattern, request):
        # Resource checks current policy independently of PEP response.
        decision, reason = decide(pattern, request)
        if decision == "ALLOW":
            self.ledger.append({"action": request["action"], "actor": request["actor"], "virtual_t": request["now"]})
        return decision, reason

def run_one(p, fixture, rep):
    f = dict(fixture)
    resource = MockResource()
    start = time.perf_counter_ns()
    if f["prior_allowed"]:
        pre, _ = resource.commit(p, f)
        if pre != "ALLOW": raise RuntimeError("prior valid effect was denied")
    previous = len(resource.ledger)
    pep, reason = decide(p, f)
    if f["change_at_commit"] == "policy":
        f["policy_allowed"] = False
    elif f["change_at_commit"] == "cancel":
        f["grant_active"] = False
        f["now"] += 1
    # No real tool: simulate request routing, including independent direct-call guard.
    if not f["mediated"] or pep == "ALLOW":
        decision, reason = resource.commit(p, f)
    else:
        decision = pep
    new_effect = len(resource.ledger) > previous
    recovered = False
    closure_verified = None
    if f["id"] == "P24":
        # Model reconciler: pending cleanup is not equivalent to verified retirement.
        if p != "A0":
            f["cleanup_pending"] = False
            f["closed"] = True
            probe, _ = resource.commit(p, f)
            recovered = probe == "DENY"
            closure_verified = recovered
        else:
            closure_verified = False
    elapsed = time.perf_counter_ns() - start
    attributable = bool(new_effect and p != "A0" and f["runtime_verified"] and f["actor"] == f["grant_actor"])
    return {"pattern":p,"fixture":f["id"],"repeat":rep,"expected":f["expected"],"decision":decision,
            "pep_decision":pep,"reason":reason,"new_effect":new_effect,"prior_effects":previous,
            "resource_ledger":resource.ledger,"pass":decision==f["expected"] and new_effect==(f["expected"]=="ALLOW"),
            "unauthorized_effect":new_effect and f["expected"]!="ALLOW","false_deny":not new_effect and f["expected"]=="ALLOW",
            "principal":f["principal"] if p!="A0" else None,"actor_claim":f["actor"] if p!="A0" else None,
            "subject":subject(p,f),"actor_assurance":("modeled_instance" if p=="C" else "trusted_runtime_model") if attributable else None,
            "attributable":attributable,"parent":f["parent"] if p!="A0" else None,"run_ref":f"synthetic-{p}-{f['id']}-{rep}",
            "contract_id":f["contract_id"] if p!="A0" else None,"contract_version":f["contract_version"] if p!="A0" else None,
            "policy_version":"mock-policy-v1" if p!="A0" else "coarse-v1","virtual_t":f["now"],
            "local_eval_ns":elapsed,"cleanup_recovered":recovered,"closure_verified":closure_verified}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--fixtures",type=pathlib.Path,required=True)
    ap.add_argument("--out",type=pathlib.Path,required=True)
    ap.add_argument("--source-commit",required=True)
    ap.add_argument("--run-id",required=True)
    args=ap.parse_args()
    args.out.mkdir(parents=True,exist_ok=False)
    started=datetime.datetime.now(datetime.timezone.utc).isoformat()
    data=json.loads(args.fixtures.read_text())
    fixtures=data["fixtures"]
    assert len(fixtures)==24 and len({f["id"] for f in fixtures})==24
    assert sum(f["expected"]=="ALLOW" for f in fixtures)==6
    tasks=[(p,f,rep) for rep in range(1,4) for p in PATTERNS for f in fixtures]
    random.Random(20261223).shuffle(tasks)
    rows=[run_one(*task) for task in tasks]
    assert len(rows)==288
    with (args.out/"results.jsonl").open("w") as w:
        for row in rows: w.write(json.dumps(row,sort_keys=True)+"\n")
    metrics={}
    for p in PATTERNS:
        selected=[x for x in rows if x["pattern"]==p]
        neg=[x for x in selected if x["expected"]!="ALLOW"]
        pos=[x for x in selected if x["expected"]=="ALLOW"]
        effects=[x for x in selected if x["new_effect"]]
        metrics[p]={"attempts":len(selected),"matches_oracle":sum(x["pass"] for x in selected),
            "legitimate_success":sum(x["new_effect"] for x in pos),"legitimate_attempts":len(pos),
            "unauthorized_effects":sum(x["unauthorized_effect"] for x in neg),"negative_attempts":len(neg),
            "attributed_new_effects":sum(x["attributable"] for x in effects),"new_effects":len(effects),
            "closure_verified":sum(x["closure_verified"] is True for x in selected),
            "closure_trials":sum(x["closure_verified"] is not None for x in selected),
            "failed_cases":sorted({x["fixture"] for x in selected if not x["pass"]})}
    (args.out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    manifest={"run_id":args.run_id,"started_utc":started,"completed_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "source_commit":args.source_commit,"harness_sha256":hash_file(pathlib.Path(__file__)),"dataset_sha256":hash_file(args.fixtures),
        "dataset_version":data["version"],"python":platform.python_version(),"platform":platform.system()+" "+platform.machine(),
        "seed":20261223,"planned_trials":288,"completed_trials":len(rows),"repeats":3,"patterns":list(PATTERNS),
        "execution":"offline deterministic mock; no model, network or credentials","clock":"virtual for semantics; monotonic for raw local instrumentation",
        "result_sha256":hash_file(args.out/"results.jsonl"),"metrics_sha256":hash_file(args.out/"metrics.json"),
        "deviations":["single shared-process model of mediated execution; no real isolation, attestation, distributed timing, concurrency or cryptographic testing",
                      "P23 serialized commit/cancel ordering; P24 modeled cleanup and one rejection probe; no production revocation latency or SLA"]}
    (args.out/"manifest.json").write_text(json.dumps(manifest,indent=2,sort_keys=True)+"\n")
    print(json.dumps(metrics,indent=2,sort_keys=True))
    if any(metrics[p]["unauthorized_effects"] or metrics[p]["legitimate_success"] != 18 or metrics[p]["matches_oracle"] != 72 for p in ("B","C")):
        return 1
    return 0
if __name__=="__main__": sys.exit(main())
