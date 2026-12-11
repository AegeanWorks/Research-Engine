
"""Link obezite defter claims to questions via Bagli S-codes.
CLI-only: claim link-question --stance supports <claim> <question>.
S00.1 -> q_000009 (the S00.1 framework question; S00.1 (ABD) is q_000020).
S01.9-devam -> S01.9 question. S13.2 has no DB question -> skipped+logged.
"""
import re, sqlite3, subprocess, sys, json, collections
DEFTER="projects/research-engine/research/obezite-mekanizma-projesi/02_LITERATUR/iddia-defteri.md"
EXE="projects/research-engine/rust/target/x86_64-pc-windows-gnu/release/research-engine.exe"
def clean(s): return s.replace("**","").strip()
scode=re.compile(r"S[0-9]+[.][0-9]+[a-zA-Z-]*(?:[-][0-9A-Z]+)?")
# parse defter
claim_by_line={}
for i,l in enumerate(open(DEFTER,encoding="utf-8").read().splitlines()):
    s=l.strip()
    if s.startswith("| **"):
        rest=s[4:]; end=rest.find("**"); num=rest[:end].strip()
        if num.isdigit():
            parts=[x.strip() for x in s.strip().strip("|").split("|")]
            bagli=clean(parts[7]) if len(parts)>7 else ""
            codes=list(dict.fromkeys(scode.findall(bagli)))
            claim_by_line[int(num)]={"line":i+1,"codes":codes}
# DB maps (read from the SAME db path given, via sqlite ro for ids; writes via CLI)
dbpath=sys.argv[1] if len(sys.argv)>1 else "projects/research-engine/research.db"
mode=sys.argv[2] if len(sys.argv)>2 else "dry"
con=sqlite3.connect(f"file:{dbpath}?mode=ro",uri=True)
q_by_code={}
for qid,text in con.execute("SELECT id,text FROM question WHERE research_id='r_000002' ORDER BY id"):
    m=re.match(r"(S[0-9]+[.][0-9]+[a-zA-Z-]*(?:[-][0-9A-Z]+)?)(?: [(][^)]+[)])?:",text)
    if m and m.group(1) not in q_by_code:
        q_by_code[m.group(1)]=qid
# explicit overrides
q_by_code["S00.1"]="q_000009"
q_by_code["S01.9-devam"]=q_by_code.get("S01.9","")
loc={}
for cid,locator,basis in con.execute("SELECT id,locator,basis FROM claim WHERE research_id='r_000002'"):
    hay=(locator or "")+" "+(basis or "")
    m=re.search(r"[(]iddia ([0-9]+)[)]",hay) or re.search(r"iddia ([0-9]+)[)]",hay) or re.search(r"[.]md:([0-9]+)",hay)
    if m: loc[int(m.group(1))]=cid
# fallback by defter line: claims whose basis/locator carries md:<line>
for cid,locator,basis in []:
    pass
con.close()
print("questions by code:",len(q_by_code),"claims by iddia no:",len(loc))
todo=[]; skipped=[]
for n,info in sorted(claim_by_line.items()):
    for code in info["codes"]:
        qid=q_by_code.get(code,"")
        cid=loc.get(n,"")
        if qid and cid: todo.append((n,cid,code,qid))
        else: skipped.append((n,code,cid,qid))
print("links todo:",len(todo),"skipped:",len(skipped))
for s in skipped: print("SKIP",s)
json.dump(todo,open("scratch/question_links_todo.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
if mode!="run":
    print("dry-run only"); sys.exit(0)
done=0; failed=0
for n,cid,code,qid in todo:
    p=subprocess.run([EXE,"--db",dbpath,"claim","link-question","--stance","supports",cid,qid],capture_output=True,text=True,encoding="utf-8",errors="replace",timeout=60)
    if p.returncode==0: done+=1
    else:
        failed+=1; print("FAIL",n,cid,code,qid,(p.stdout+p.stderr).strip()[:200])
print("DONE linked",done,"failed",failed)
