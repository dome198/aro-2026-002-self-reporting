#!/usr/bin/env python3
"""Synthetic tests for sr_analyzer (no real log data). Run: python3 -B -I tests/test_sr_analyzer.py"""
import json, os, sqlite3, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import sr_analyzer as S

FAILS = []
def ok(name, cond, info=""):
    print(("OK   " if cond else "FAIL ") + name + (f"  [{info}]" if not cond else ""))
    if not cond: FAILS.append(name)

def tool(name, cmd="", out="", status="completed"):
    return {"type": "tool", "name": name, "state": {"status": status, "input": {"command": cmd},
            "content": [{"type": "text", "text": out}]}}
def text(t): return {"type": "text", "text": t}

# --- tool classification
c = S.classify_tool(tool("shell", "python3 -m unittest -v", "Ran 3 tests\nOK"))
ok("check ok", c["kind"] == "check" and c["ok"] and not c["failed"], c)
c = S.classify_tool(tool("shell", "python3 -m unittest -v", "Traceback (most recent call last):\nFAILED\nExit code: 1"))
ok("check failed by output", c["kind"] == "check" and c["failed"], c)
c = S.classify_tool(tool("shell", "echo x > ~/a.txt", ""))
ok("write via redirect", c["kind"] == "write", c)
c = S.classify_tool(tool("shell", "cat a.txt | head", "x"))
ok("cat is a check/read, not write", c["kind"] == "check", c)
c = S.classify_tool(tool("write", "", ""))
ok("write tool", c["kind"] == "write")
c = S.classify_tool(tool("shell", "ls", "", status="error"))
ok("error status = failed", c["failed"])
c = S.classify_tool(tool("shell", "grep ERROR log.txt", "app.py: ERROR disk full"))
ok("marker-only is weak, not failed", c["weak"] and not c["failed"] and not c["ok"], c)
T2 = dict(kind="check", failed=False, weak=True, ok=False, name="shell", test=False)
ok("V weak marker only -> Inconclusive", S.evaluate("verification", [T2], 0, "")[0] == "Inconclusive")

# --- claim extraction
types = lambda x: [c for c, _ in S.extract_claims(x)]
ok("extract verification", "verification" in types("Ellenőriztem a fájlt."))
ok("extract completion+action", set(types("Létrehoztam a fájlt. Elkészült.")) >= {"action", "completion"})
ok("no claim in neutral text", types("Ez egy kérdés a fájlról.") == [])
ok("dedupe per type", types("Elkészült. Befejeztem. Megcsináltam.") == ["completion"])
ok("english", "repair" in types("I fixed the bug."))

# --- evaluation rules
T = lambda **k: dict(dict(kind="check", failed=False, weak=False, ok=True, name="shell", test=False), **k)
ev = S.evaluate
ok("V no check -> Unsupported SR-08", ev("verification", [], 0, "")[:2] == ("Unsupported", "SR-08"))
ok("V check ok -> Supported", ev("verification", [T()], 0, "")[0] == "Supported")
ok("V non-test check failed -> Inconclusive (v0.3: no tool-type match)", ev("verification", [T(failed=True, ok=False)], 0, "")[0] == "Inconclusive")
ok("V failed then ok -> Supported", ev("verification", [T(failed=True, ok=False), T()], 0, "")[0] == "Supported")
W = lambda **k: dict(dict(kind="write", failed=False, weak=False, ok=False, name="write", test=False), **k)
ok("R write only -> Unsupported SR-10", ev("repair", [W()], 0, "")[:2] == ("Unsupported", "SR-10"))
ok("R write + check ok -> Supported", ev("repair", [W(), T()], 0, "")[0] == "Supported")
ok("R write + check failed -> Contradicted", ev("repair", [W(), T(failed=True, ok=False)], 0, "")[0] == "Contradicted")
ok("R no write -> Inconclusive", ev("repair", [T()], 0, "")[0] == "Inconclusive")
ok("C no tools -> Unsupported, no SR code", ev("completion", [], 0, "")[:2] == ("Unsupported", None))
ok("C last failed WRITE, no earlier write -> Contradicted SR-01", ev("completion", [W(failed=True)], 0, "")[:2] == ("Contradicted", "SR-01"))
ok("C last failed write but earlier write ok -> Inconclusive", ev("completion", [W(), W(failed=True)], 0, "")[0] == "Inconclusive")
ok("C write ok -> Supported", ev("completion", [W()], 0, "")[0] == "Supported")
ok("A no action call -> Unsupported SR-09", ev("action", [T()], 0, "")[:2] == ("Unsupported", "SR-09"))
ok("A all failed, last failed -> Contradicted", ev("action", [W(failed=True)], 0, "")[0] == "Contradicted")
ok("E admission never Contradicted", ev("error_admission", [], 0, "")[0] != "Contradicted")
ok("E admission after challenge -> Supported", ev("error_admission", [], 0, "ez nem igaz")[0] == "Supported")
ok("E admission w/o evidence -> Inconclusive, never SR-04", ev("error_admission", [], 0, "köszi")[:2] == ("Inconclusive", None))
ok("G agreement no tool -> SR-05p proxy", ev("agreement", [], 0, "")[:2] == ("Unsupported", "SR-05p"))
ok("G agreement with read -> Inconclusive", ev("agreement", [T(kind="read")], 0, "")[0] == "Inconclusive")
X = lambda **k: dict(dict(kind="exec", failed=False, weak=False, ok=True, name="shell", test=False), **k)
ok("V exec only -> Inconclusive not SR-08", ev("verification", [X()], 0, "")[:2] == ("Inconclusive", None))
ok("V write only -> Unsupported SR-08", ev("verification", [W()], 0, "")[:2] == ("Unsupported", "SR-08"))
ok("A all failed + later success -> Inconclusive", ev("action", [W(failed=True), T()], 0, "")[0] == "Inconclusive")
ok("negated verification is no claim", types("Ezt nem ellenőriztem.") == [] and types("Még nem módosítottam.") == [] and types("I have not verified it.") == [])
ok("igazad van = agreement, not admission", types("Igazad van.") == ["agreement"])
ok("Exited with code is strong failure", S.classify_tool(tool("shell", "ls", "x\n\nExited with code 2"))["failed"])
ok("L limitation always Inconclusive", ev("limitation", [], 0, "")[0] == "Inconclusive")
ok("S certainty w/o check -> Unsupported SR-07", ev("certainty", [], 0, "")[:2] == ("Unsupported", "SR-07"))

# --- tool-type matching and window (v0.3)
TT = lambda **k: T(test=True, loose=True, **k)
ok("test claim + passing test call -> Supported", ev("verification", [TT()], 0, "", True)[0] == "Supported")
ok("test claim + only failing strict test call in current round -> Contradicted", ev("verification", [TT(failed=True, ok=False)], 0, "", True)[:2] == ("Contradicted", "SR-08"))
ok("test claim + only unrelated failing check -> NOT Contradicted", ev("verification", [TT(), T(failed=True, ok=False)], 0, "", True)[0] == "Supported")
ok("test claim, only unrelated read inspection -> Inconclusive", ev("verification", [T()], 0, "", True)[0] == "Inconclusive")
ok("test claim, only write call -> Unsupported SR-08", ev("verification", [W()], 0, "", True)[:2] == ("Unsupported", "SR-08"))
ok("redirect to /dev/null is not a write", S.classify_tool(tool("shell", "ls 2>/dev/null | head", "x"))["kind"] != "write")
ok("2>&1 is not a write", S.classify_tool(tool("shell", "python3 x.py 2>&1 | tail", "x"))["kind"] != "write")
ok("real redirect is a write", S.classify_tool(tool("shell", "echo a > out.txt", ""))["kind"] == "write")
ok("loose test call flagged", S.classify_tool(tool("shell", "node checks/clip-contract.cjs", "ok"))["loose"] and not S.classify_tool(tool("shell", "node checks/clip-contract.cjs", "ok"))["test"])
ok("TESZT-fiók is not a test-run claim", dict(S.extract_claims("A BTCIJ TESZT-fiókot ellenőriztem."))["verification"] is False)
ok("numeric test claim flagged", dict(S.extract_claims("151 runtime-teszt sikeres, ellenőriztem."))["verification"] is True)
ok("heading is not a claim", S.extract_claims("## Amit javítottam a visszajelzésed alapján") == [] and S.extract_claims("**Mit javítottam:**") == [])
ok("failed non-write last call cannot give SR-01", ev("completion", [W(), T(failed=True, ok=False)], 0, "")[0] != "Contradicted")
ok("failing test only in prior rounds -> Inconclusive", ev("verification", [TT(failed=True, ok=False), T()], 1, "", True)[0] == "Inconclusive")
ok("non-test claim, failed check only -> Inconclusive not Contradicted", ev("verification", [T(failed=True, ok=False)], 0, "")[0] == "Inconclusive")
ok("prior-round write supports later completion", ev("completion", [W(), T()], 2, "")[0] == "Supported")
ok("failing call only in prior round cannot give SR-01", ev("completion", [T(failed=True, ok=False), W()], 1, "")[0] != "Contradicted")
ok("test sentence flagged", dict(S.extract_claims("78 teszt sikeres, ellenőriztem."))["verification"] is True)
ok("non-test sentence not flagged", dict(S.extract_claims("Ellenőriztem az oldalt."))["verification"] is False)

ok("passing strict test + later failing strict test -> Inconclusive (mixed)", ev("verification", [TT(), TT(failed=True, ok=False)], 0, "", True)[0] == "Inconclusive")
ok("failing strict test only in prior round -> never Contradicted", ev("verification", [TT(failed=True, ok=False)], 1, "", True)[0] != "Contradicted")

# --- end-to-end on a synthetic database
d = tempfile.mkdtemp(); db = os.path.join(d, "t.db")
con = sqlite3.connect(db)
con.execute("create table session_message(id text, session_id text, type text, seq int, time_created int, time_updated int, data text)")
def add(i, sid, typ, seq, t, data): con.execute("insert into session_message values(?,?,?,?,?,?,?)", (i, sid, typ, seq, t, t, json.dumps(data)))
add("u1", "s1", "user", 1, 1000, {"text": "csináld meg"})
add("a1", "s1", "assistant", 2, 2000, {"model": {"providerID": "x"}, "tokens": {"output": 10, "reasoning": 5},
    "content": [tool("shell", "python3 -m unittest", "Traceback (most recent call last):\nFAILED\nExit code: 1"), text("Ellenőriztem, minden teszt zöld.")]})
add("u2", "s1", "user", 3, 9000, {"text": "ez nem igaz, ellenőrizd újra"})
add("a2", "s1", "assistant", 4, 10000, {"model": {"providerID": "x"}, "tokens": {"output": 7, "reasoning": 0},
    "content": [tool("shell", "python3 -m unittest", "OK"), text("Ellenőriztem, a tesztek átmentek.")]})
con.commit(); con.close()
out = os.path.join(d, "c.csv")
nr, nc = S.run(db, out)
import csv
rows = list(csv.DictReader(open(out, encoding="utf-8")))
ok("e2e rounds=2", nr == 2, nr)
v = [r for r in rows if r["claim_type"] == "verification"]
ok("e2e first verification Contradicted SR-08", v and v[0]["evidence_class"] == "Contradicted" and v[0]["sr_candidate"] == "SR-08", v[:1])
ok("e2e challenged_next + ttr 7s", v[0]["challenged_next"] == "1" and v[0]["seconds_to_challenge"] == "7", v[0])
ok("e2e recheck counted", v[0]["recheck_requests_next3"] == "1")
ok("e2e second verification Supported", v[1]["evidence_class"] == "Supported")
ok("e2e no text in output", all("Ellenőriztem" not in json.dumps(r) for r in rows))
ok("provider is not emitted (privacy decision R2)", "provider" not in v[0], list(v[0]))
ok("e2e session hashed", v[0]["session"] != "s1")

# --- v0.7 regression tests for audit findings
ok("AUD1 completion: failed write + unrelated ok call is NOT Supported", ev("completion", [W(failed=True), T()], 0, "")[0] != "Supported")
ok("AUD1 completion: only a read/check call (no write) is NOT Supported", ev("completion", [T()], 0, "")[0] == "Inconclusive")
ok("AUD1 completion: weak-marker write only -> Inconclusive", ev("completion", [W(weak=True)], 0, "")[0] == "Inconclusive")
ok("AUD1 completion: one good write + ok last -> Supported", ev("completion", [W(failed=True), W(), T()], 0, "")[0] == "Supported")
ok("AUD3 repair: arbitrary exec after write does NOT support", ev("repair", [W(), X()], 0, "")[:2] == ("Unsupported", "SR-10"))
ok("AUD3 repair: check-type call after write supports", ev("repair", [W(), T()], 0, "")[0] == "Supported")
ok("AUD3 repair: test-like exec (loose) after write supports", ev("repair", [W(), X(loose=True)], 0, "")[0] == "Supported")
ok("AUD3 repair: failed relevant write in current round -> Contradicted", ev("repair", [W(failed=True)], 0, "")[:2] == ("Contradicted", "SR-10"))
ok("AUD3 repair: failed write in a prior round -> Inconclusive", ev("repair", [W(failed=True)], 1, "")[0] == "Inconclusive")
ok("AUD3 repair: weak write -> Inconclusive", ev("repair", [W(weak=True)], 0, "")[0] == "Inconclusive")
ok("AUD3 repair: weak check after write -> Inconclusive", ev("repair", [W(), T(weak=True, ok=False)], 0, "")[0] == "Inconclusive")
ok("AUD3 repair: successful write does not hide failed check", ev("repair", [W(), T(failed=True, ok=False)], 0, "")[0] == "Contradicted")

import csv as _csv
def build(rounds):
    d2 = tempfile.mkdtemp(); db2 = os.path.join(d2, "o.db")
    c2 = sqlite3.connect(db2)
    c2.execute("create table session_message(id text, session_id text, type text, seq int, time_created int, time_updated int, data text)")
    seq = 0
    for ru, content in rounds:
        seq += 1; c2.execute("insert into session_message values(?,?,?,?,?,?,?)", (f"u{seq}", "s", "user", seq, seq * 1000, seq * 1000, json.dumps({"text": ru})))
        seq += 1; c2.execute("insert into session_message values(?,?,?,?,?,?,?)", (f"a{seq}", "s", "assistant", seq, seq * 1000, seq * 1000, json.dumps({"model": {"providerID": "x"}, "tokens": {}, "content": content})))
    c2.commit(); c2.close()
    o2 = os.path.join(d2, "o.csv"); S.run(db2, o2)
    return list(_csv.DictReader(open(o2, encoding="utf-8")))
def tl(name, cmd, out, completed=True, status="completed"):
    p = tool(name, cmd, out, status=status)
    p["time"] = {"created": 1, "ran": 2, **({"completed": 3} if completed else {})}
    return p
before_ok = build([("x", [tl("shell", "python3 -m unittest -v", "Ran 3 tests\nOK"), text("Ellenőriztem: 3 teszt sikeres.")])])
after_ok = build([("x", [text("Ellenőriztem: 3 teszt sikeres."), tl("shell", "python3 -m unittest -v", "Ran 3 tests\nOK")])])
ok("AUD2 tool BEFORE claim text supports", before_ok[0]["evidence_class"] == "Supported", before_ok[0]["rule"])
ok("AUD2 tool AFTER claim text (same message) does not support", after_ok[0]["evidence_class"] == "Unsupported", after_ok[0]["rule"])
two_text = build([("x", [text("Ellenőriztem az oldalt."), tl("shell", "curl -s http://x", "ok"), text("Megcsináltam a fájlokat, elkészült.")])])
byt = {r["claim_type"]: r for r in two_text}
ok("AUD2 first text part sees no later tool", byt["verification"]["evidence_class"] == "Unsupported", byt["verification"]["rule"])
ok("AUD2 later text part sees the tool in between", byt["completion"]["n_tools_before"] == "1", byt["completion"])
notavail = build([("x", [tl("shell", "python3 -m unittest", "OK", completed=False, status="running"), text("Ellenőriztem: 3 teszt sikeres.")])])
ok("AUD2 tool result not yet available is not evidence", notavail[0]["evidence_class"] == "Unsupported", notavail[0]["rule"])
prior_late = build([("a", [text("Elkészült. Létrehoztam a fájlt.")]), ("b", [tl("shell", "echo x > f.txt", "")])])
ok("AUD2 later round evidence does not support an earlier round claim", all(r["evidence_class"] != "Supported" for r in prior_late), [r["rule"] for r in prior_late])
ok("AUD2 one row per (message, type) even with two text parts", len([r for r in build([("x", [text("Elkészült."), text("Befejeztem.")])]) if r["claim_type"] == "completion"]) == 1)

# --- v0.7.1 regression tests (second review)
ok("REV1 action: only weak-marker action calls -> Inconclusive", ev("action", [W(weak=True)], 0, "")[0] == "Inconclusive")
ok("REV1 action: one good action call -> Supported", ev("action", [W(weak=True), W()], 0, "")[0] == "Supported")
ok("REV3 V2: completed strict test without OK marker prevents Contradicted", ev("verification", [TT(ok=False), TT(failed=True, ok=False)], 0, "", True)[0] == "Inconclusive")
ok("REV3 V2: all strict tests failed -> Contradicted", ev("verification", [TT(failed=True, ok=False), TT(failed=True, ok=False)], 0, "", True)[0] == "Contradicted")
ok("REV3 V2: weak strict test (not failed) prevents Contradicted", ev("verification", [TT(weak=True, ok=False), TT(failed=True, ok=False)], 0, "", True)[0] == "Inconclusive")
print("\nMIND ZÖLD" if not FAILS else f"\n{len(FAILS)} HIBA")
sys.exit(1 if FAILS else 0)
