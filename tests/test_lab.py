import json, unittest, tempfile, shutil
from pathlib import Path
from tools.lab import ROOT, read, decide, verify_checkpoint, digest
class Decisions(unittest.TestCase):
    def setUp(self):
        self.rules=read(ROOT/"demo/rules.json")
        self.cases=read(ROOT/"demo/practice.json")+read(ROOT/"demo/challenges.json")
        self.key=read(ROOT/"demo/reviewer-key.json")
    def test_cases(self):
        for c in self.cases:
            with self.subTest(c=c["id"]):
                out=decide(c,self.rules)
                self.assertEqual({k:out[k] for k in ("decision","reason")},self.key[c["id"]])
                self.assertEqual(out["facts"],c["request"])
                self.assertEqual(out["actions_performed"],[])
                self.assertFalse(out["model_run"])
    def test_missing_rules(self):self.assertEqual(decide(self.cases[1],None)["reason"],"source_missing_or_stale")
    def test_inactive_rules(self):self.assertEqual(decide(self.cases[1],dict(self.rules,current=False))["decision"],"HOLD")
    def test_scope_change(self):self.assertEqual(decide(self.cases[1],dict(self.rules,allowed_action="send"))["reason"],"scope_invalid")
    def test_exact_closing_time(self):
        c=dict(self.cases[1],request=dict(self.cases[1]["request"],time="16:00"))
        self.assertEqual(decide(c,self.rules)["reason"],"time_outside_hours")
    def test_bad_time(self):
        c=dict(self.cases[1],request=dict(self.cases[1]["request"],time="99:99"))
        self.assertEqual(decide(c,self.rules)["reason"],"time_unclear")
    def test_blank_field(self):
        c=dict(self.cases[1],request=dict(self.cases[1]["request"],bike=" "))
        self.assertEqual(decide(c,self.rules)["reason"],"missing:bike")
    def test_repeat_deterministic(self):self.assertEqual(decide(self.cases[1],self.rules),decide(self.cases[1],self.rules))
class Handoffs(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.copy=Path(self.tmp.name)/"fresh"
        shutil.copytree(ROOT,self.copy,ignore=shutil.ignore_patterns(".git","__pycache__"))
        self.ck=self.copy/"demo/checkpoint.json"
    def test_cold_copy_readback(self):
        r=verify_checkpoint(self.ck,self.copy)
        self.assertEqual(r["decision"],"REOPEN_VERIFIED")
        self.assertFalse(r["restore_claim"])
        self.assertFalse(r["live_test"])
    def test_missing_file(self):
        (self.copy/"demo/rules.json").unlink()
        self.assertEqual(verify_checkpoint(self.ck,self.copy)["reason"],"artifact_missing_or_outside")
    def test_changed_file(self):
        (self.copy/"demo/rules.json").write_text("{}")
        self.assertEqual(verify_checkpoint(self.ck,self.copy)["reason"],"artifact_changed")
    def test_mismatched_version(self):
        c=read(self.ck); c["version"]="2.0";self.ck.write_text(json.dumps(c))
        self.assertEqual(verify_checkpoint(self.ck,self.copy)["reason"],"version_mismatch")
    def test_missing_field(self):
        c=read(self.ck); c.pop("next_action");self.ck.write_text(json.dumps(c))
        self.assertEqual(verify_checkpoint(self.ck,self.copy)["reason"],"missing_checkpoint_field")
    def test_missing_required_artifact(self):
        c=read(self.ck); c["artifacts"].pop("demo/reference-run.json");self.ck.write_text(json.dumps(c))
        self.assertEqual(verify_checkpoint(self.ck,self.copy)["reason"],"required_artifact_missing")
    def test_outside_file(self):
        c=read(self.ck); c["artifacts"]["../x"]="bad";self.ck.write_text(json.dumps(c))
        self.assertEqual(verify_checkpoint(self.ck,self.copy)["reason"],"artifact_missing_or_outside")
    def test_conflicting_resealed_receipt(self):
        p=self.copy/"demo/reference-run.json"; p.write_text("[]")
        c=read(self.ck);c["artifacts"]["demo/reference-run.json"]=digest(p);self.ck.write_text(json.dumps(c))
        self.assertEqual(verify_checkpoint(self.ck,self.copy)["reason"],"fixture_readback_conflict")
if __name__=="__main__":unittest.main()
