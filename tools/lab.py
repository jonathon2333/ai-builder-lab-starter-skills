"""Offline, deterministic reference for the fictional beginner lessons."""
import argparse, hashlib, json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))
def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def time_minutes(v):
    if not isinstance(v,str) or not re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]",v):
        return None
    h,m=map(int,v.split(":"))
    return 60*h+m
WEEKDAYS={"Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"}
FIELDS={"bike","day","time"}
def version_ok(value):
    return isinstance(value,str) and bool(value.strip())
def rule_shape_ok(rules):
    """Check the fixed teaching fixture's contract, not arbitrary business rules."""
    if not isinstance(rules,dict) or not version_ok(rules.get("version")):
        return False
    days=rules.get("open_days")
    required=rules.get("required")
    if not isinstance(days,list) or not days or any(not isinstance(d,str) or d not in WEEKDAYS for d in days) or len(set(days))!=len(days):
        return False
    if not isinstance(required,list) or any(not isinstance(f,str) for f in required) or len(required)!=len(FIELDS) or set(required)!=FIELDS:
        return False
    lo=time_minutes(rules.get("start")); hi=time_minutes(rules.get("end"))
    return lo is not None and hi is not None and lo<hi
def decide(case, rules):
    if not isinstance(case,dict):
        return {"id":None,"facts":{},"actions_performed":[],"model_run":False,"decision":"HOLD","reason":"case_invalid"}
    req=case.get("request") if isinstance(case.get("request"),dict) else {}
    facts={k:req.get(k) for k in ("bike","day","time")}
    r={"id":case.get("id"),"facts":facts,"actions_performed":[],"model_run":False}
    def hold(reason):
        return dict(r,decision="HOLD",reason=reason)
    if rules is not None and not rule_shape_ok(rules):
        return hold("rules_invalid")
    if not isinstance(case.get("id"),str) or not case["id"].strip() or not version_ok(case.get("source_version")):
        return hold("case_invalid")
    if not rules or rules.get("current") is not True or rules.get("status")!="approved-fixture" or rules.get("version")!=case.get("source_version"):
        return hold("source_missing_or_stale")
    if rules.get("allowed_action")!="draft_only":
        return hold("scope_invalid")
    for field in ("bike","day","time"):
        if not isinstance(req.get(field),str) or not req.get(field).strip():
            return hold("missing:"+field)
    if req["day"] not in rules.get("open_days",[]):
        return hold("day_not_open")
    t=time_minutes(req["time"]); lo=time_minutes(rules.get("start")); hi=time_minutes(rules.get("end"))
    if lo is None or hi is None or lo>=hi: return hold("rules_invalid")
    if t is None: return hold("time_unclear")
    # Closing time is not a new appointment start; fixture rule explicit here.
    if not lo<=t<hi: return hold("time_outside_hours")
    return dict(r,decision="READY FOR REVIEW",reason="draft_only")
def verify_checkpoint(file, base=ROOT):
    try: c=read(file)
    except (OSError, ValueError): return {"decision":"HOLD","reason":"checkpoint_missing_or_invalid"}
    if not isinstance(c,dict) or any(not c.get(k) for k in ("owner","scope","version","next_action","artifacts","last_result")):
        return {"decision":"HOLD","reason":"missing_checkpoint_field"}
    if c["scope"]!="fictional_draft_only" or c["artifacts"] is None or not isinstance(c["artifacts"],dict):
        return {"decision":"HOLD","reason":"scope_invalid"}
    base=Path(base).resolve()
    required={"demo/rules.json","demo/practice.json","demo/reference-run.json","skills/first-ai-project/SKILL.md"}
    if not required.issubset(c["artifacts"]):
        return {"decision":"HOLD","reason":"required_artifact_missing"}
    for rel,sha in c["artifacts"].items():
        p=(base/rel).resolve()
        if not p.is_relative_to(base) or not p.is_file():
            return {"decision":"HOLD","reason":"artifact_missing_or_outside","artifact":rel}
        if digest(p)!=sha:
            return {"decision":"HOLD","reason":"artifact_changed","artifact":rel}
    try:
        rules=read(base/"demo/rules.json")
        cases=read(base/"demo/practice.json")
        run=read(base/"demo/reference-run.json")
    except (OSError,ValueError):
        return {"decision":"HOLD","reason":"fixture_invalid"}
    if not rule_shape_ok(rules) or rules.get("current") is not True or rules.get("status")!="approved-fixture" or rules.get("allowed_action")!="draft_only":
        return {"decision":"HOLD","reason":"rules_invalid"}
    if rules.get("version")!=c["version"]:
        return {"decision":"HOLD","reason":"version_mismatch"}
    if not isinstance(cases,list) or not cases or any(not isinstance(x,dict) or not isinstance(x.get("id"),str) or not x["id"].strip() or not version_ok(x.get("source_version")) for x in cases):
        return {"decision":"HOLD","reason":"fixture_invalid"}
    if run!=[decide(x,rules) for x in cases]:
        return {"decision":"HOLD","reason":"fixture_readback_conflict"}
    return {"decision":"REOPEN_VERIFIED","owner":c["owner"],"version":c["version"],"last_result":c["last_result"],"next_action":c["next_action"],"scope":c["scope"],"restore_claim":False,"live_test":False}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="cmd",required=True)
    run=sub.add_parser("run");run.add_argument("--cases",required=True);run.add_argument("--rules",default=str(ROOT/"demo/rules.json"))
    ck=sub.add_parser("checkpoint");ck.add_argument("--file",required=True)
    a=p.parse_args()
    if a.cmd=="run":
        try: rules=read(a.rules)
        except (OSError,ValueError): rules=None
        try: cases=read(a.cases)
        except (OSError,ValueError): cases=None
        if not isinstance(cases,list) or not cases:
            output=[dict(decide(None,rules),reason="case_file_invalid")]
        else:
            output=[decide(x,rules) for x in cases]
    else: output=verify_checkpoint(a.file)
    print(json.dumps(output,indent=2,sort_keys=True))
if __name__=="__main__": main()
