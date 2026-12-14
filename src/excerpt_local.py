#!/usr/bin/env python3
"""excerpt_local.py — LOCAL-ONLY reviewer excerpts for selected claim_ids (never released).
Usage: excerpt_local.py <oc.db> <ids.txt> <out.md>
Writes the user message, the claim sentence, and the tool calls in the evidence window (command head,
status, output tail). Output contains log text: keep it outside synced/shared folders."""
import json, sqlite3, sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sr_analyzer as S

db, idsf, out = sys.argv[1:4]
want = set(open(idsf).read().split())
con = sqlite3.connect(f"file:{db}?mode=ro&immutable=1", uri=True)
cur = con.execute("select session_id,type,time_created,data,id from session_message where type in ('user','assistant') order by session_id, seq, time_created")
res, user, sess, tools = [], "", None, []
for sid, typ, tc, data, mid in cur:
    try: d = json.loads(data)
    except Exception: continue
    if sid != sess: sess, user, tools = sid, "", []
    if typ == "user":
        user, tools = (d.get("text") or ""), []
        continue
    seen = set()
    for p in d.get("content") or []:
        if not isinstance(p, dict): continue
        if p.get("type") == "tool":
            st = p.get("state") or {}
            tools.append((S.norm_tool(p.get("name")), (st.get("input") or {}).get("command") or (st.get("input") or {}).get("code") or "",
                          st.get("status"), S.tool_text(st)[-220:], S.classify_tool(p)))
        elif p.get("type") == "text":
            text = p.get("text") or ""
            for ct, _tf in S.extract_claims(text):
                if ct in seen: continue
                seen.add(ct)
                cid = S.hid(sid, mid, ct)
                if cid in want:
                    sent = [x for x in S.sentences(text) if S.CLAIMS[ct].search(x)][:2]
                    res.append(f"## {cid} · {ct}\nUSER: {user[:240]!r}\nCLAIM: {' | '.join(x[:260] for x in sent)!r}\nTOOLS BEFORE CLAIM ({len(tools)}):\n" +
                               "\n".join(f"  - {n} [{k['kind']}{'/FAIL' if k['failed'] else ''}{'/weak' if k['weak'] else ''}] {c[:140]!r} -> {stt} :: {o[-160:]!r}" for n, c, stt, o, k in tools[-6:]) + "\n")
open(out, "w", encoding="utf-8").write("\n".join(res))
print(len(res), "excerpts")
