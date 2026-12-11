
"""Import obezite kayitlar into research-engine as sources. v2 parser.
CLI-only, checkpointed, dedup by DOI/normalized title.
Kunya fields are read from bold lines (avoids prose false matches like Baslik-taramasi).
Records with Baslik-1/Baslik-2 variants emit one candidate per paper.
Tour/search/adversarial records (not primary studies) are skipped with disposition.
"""
import os, re, sys, json, subprocess, sqlite3
BASE = "projects/research-engine/research/obezite-mekanizma-projesi/02_LITERATUR/kayitlar"
EXE = "projects/research-engine/rust/target/x86_64-pc-windows-gnu/release/research-engine.exe"
RESEARCH = "r_000002"

def field_bold(text, label):
    needle = "**" + label
    for line in text.splitlines():
        i = line.find(needle)
        if i >= 0:
            rest = line[i+len(needle):]
            j = rest.find(":")
            if j >= 0:
                return rest[j+1:].replace("**", "").strip()
    return ""

def field_loose(text, label):
    idx = text.find(label)
    if idx < 0: return ""
    rest = text[idx+len(label):]
    i = 0
    while i < len(rest) and rest[i] in ":* ":
        i += 1
    seg = rest[i:]
    return seg.splitlines()[0].strip() if seg else ""

def field(text, label):
    v = field_bold(text, label)
    return v if v else field_loose(text, label)

def clean(s):
    s = s.replace("**", "").strip()
    s = re.sub(r"[ ]+", " ", s)
    return s.strip()

def one_record(text, fname, suffix, part):
    baslik = clean(field(text, "Başlık" + suffix))
    yazar = field(text, "Yazarlar / yıl / dergi" + suffix)
    doi_pm = field(text, "DOI / PMID" + suffix)
    if not baslik:
        m = re.search(r"^# (.+)$", text, re.M)
        baslik = clean(m.group(1)) if m else fname.rsplit(".",1)[0]
    baslik = re.sub(r"^[(][0-9]+[)] ", "", baslik)
    head = text[:4000]
    tl = baslik.lower()
    tour_like = ("turu t" in tl) or ("arama kaydı" in tl) or ("arama-dizesi" in tl) or ("adversarial" in tl) or ("envanter taraması" in tl) or ("tavan karakterizasyonu" in tl) or tl.startswith("s01.") or tl.startswith("va-") or tl.startswith("(k") or ("|" in baslik)
    skip = ("çalışma değil" in head) or ("Tarama kaydı" in yazar[:80]) or tour_like
    m = re.search(r"10[.][0-9]{4,9}/[^ ]+", doi_pm)
    doi = m.group(0).rstrip(".,);") if m else ""
    if doi.endswith("**"): doi = doi[:-2]
    pm = re.search(r"PMID[: ]*([0-9]+)", doi_pm)
    pmid = pm.group(1) if pm else ""
    authors_raw = yazar.split("/")[0] if yazar else ""
    authors = clean(authors_raw)[:400]
    if "Tarama" in authors or "Derleme" in authors or "çok-kaynaklı" in authors:
        authors = ""
    ym = re.search(r"(19|20)[0-9][0-9]", yazar)
    if ym: year = ym.group(0)
    else:
        fm = re.match(r"([0-9]{4})-", fname)
        year = fm.group(1) if fm else "2026"
    if not doi and not authors:
        skip = True
    if len(baslik) < 10:
        skip = True
    return {"file": fname, "part": part, "title": baslik[:500], "authors": authors, "year": year, "doi": doi, "pmid": pmid, "skip": skip}

def parse_file(fname):
    text = open(os.path.join(BASE, fname), encoding="utf-8", errors="ignore").read()
    if "Başlık-1" in text and "Başlık-2" in text:
        return [one_record(text, fname, "-1", "#1"), one_record(text, fname, "-2", "#2")]
    return [one_record(text, fname, "", "")]

def norm_title(t):
    t = t.lower()
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    return re.sub(r"[ ]+", " ", t).strip()

def key_of(r):
    return ("doi:"+r["doi"].lower()) if r["doi"] else ("title:"+norm_title(r["title"]))

def main():
    db = sys.argv[1] if len(sys.argv) > 1 else "projects/research-engine/research.db"
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    map_path = sys.argv[3] if len(sys.argv) > 3 else "scratch/sources_mapping.jsonl"
    dry = len(sys.argv) > 4 and sys.argv[4] == "--dry-run"
    done = {}
    if os.path.exists(map_path):
        for line in open(map_path, encoding="utf-8"):
            try:
                r0 = json.loads(line); done[r0["file"] + r0.get("part", "")] = r0
            except Exception: pass
    files = sorted(os.listdir(BASE))
    records = []
    for f in files: records.extend(parse_file(f))
    print("parsed records", len(records), "from files", len(files), "skip-flagged", sum(1 for r in records if r["skip"]))
    by_key = {}
    for r in records:
        if r["skip"]: continue
        k = key_of(r)
        cur = by_key.get(k)
        if cur is None: by_key[k] = r
        else:
            sn = (1 if r["doi"] else 0) + (1 if r["authors"] else 0)
            sc = (1 if cur["doi"] else 0) + (1 if cur["authors"] else 0)
            if sn > sc: by_key[k] = r
            elif sn == sc and len(r["title"]) > len(cur["title"]): by_key[k] = r
    cands = sorted(by_key.values(), key=lambda r: (r["file"], r["part"]))
    print("unique candidates", len(cands))
    filekey = {}
    for r in records:
        filekey[r["file"]] = None if r["skip"] else key_of(r)
    if dry:
        json.dump({"candidates": cands, "filekey": filekey, "records": records}, open("scratch/sources_plan2.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
        print("dry-run plan2 written")
        return
    # DB-aware dedup (read-only): never register a second copy of a work already present
    db_doi = {}; db_title = {}
    try:
        _con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
        for sid0, doi0, title0 in _con.execute("SELECT id, doi, title FROM source WHERE research_id='r_000002'"):
            if doi0: db_doi[doi0.strip().lower()] = sid0
            db_title[norm_title(title0 or "")] = sid0
        _con.close()
        print("existing DB sources for dedup:", len(db_doi), "dois,", len(db_title), "titles")
    except Exception as e:
        print("dedup lookup failed (continuing CLI-only):", e)
    added = reused = failed = 0
    key_to_sid = {}
    for r0 in done.values():
        if r0.get("source_id"): key_to_sid.setdefault(key_of(r0), r0["source_id"])
    out = open(map_path, "a", encoding="utf-8")
    todo = cands[:limit] if limit else cands
    seen_keys = set()
    for i, r in enumerate(todo):
        k = key_of(r)
        if k in seen_keys: continue
        seen_keys.add(k)
        if (r["file"] + r["part"]) in done and done[r["file"] + r["part"]].get("source_id"):
            continue
        existing_sid = db_doi.get(r["doi"].lower()) if r["doi"] else None
        if not existing_sid:
            existing_sid = db_title.get(norm_title(r["title"]))
        if existing_sid:
            reused += 1
            rec = dict(r); rec["source_id"] = existing_sid
            out.write(json.dumps(rec, ensure_ascii=False) + chr(10)); out.flush()
            key_to_sid[k] = existing_sid
            continue
        cmd = [EXE, "--db", db, "source", "add", "--title=" + (r["title"] or r["file"]), "--year", r["year"]]
        if r["authors"]: cmd += ["--authors", r["authors"]]
        if r["doi"]: cmd += ["--doi", r["doi"]]
        cmd += [RESEARCH]
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180)
        except subprocess.TimeoutExpired:
            failed += 1; print("TIMEOUT", r["file"]+r["part"]); continue
        text = (p.stdout + p.stderr).strip()
        ms = re.search(r"s_[0-9]+", text)
        sid = ""
        if p.returncode == 0 and ms: sid = ms.group(0); added += 1
        elif "already registered as" in text and ms: sid = ms.group(0); reused += 1
        else:
            failed += 1; print("FAIL", r["file"]+r["part"], text[:220])
        rec = dict(r); rec["source_id"] = sid
        out.write(json.dumps(rec, ensure_ascii=False) + chr(10)); out.flush()
        if sid: key_to_sid[k] = sid
        if (i+1) % 100 == 0: print("progress", i+1, "added", added, "reused", reused, "failed", failed)
    out.close()
    # rebuild file mapping from checkpoint + plan
    sid_by_filepart = {}
    if os.path.exists(map_path):
        for line in open(map_path, encoding="utf-8"):
            try:
                r0 = json.loads(line)
                if r0.get("source_id"): sid_by_filepart[r0["file"]+r0.get("part","")] = r0["source_id"]
            except Exception: pass
    fmap = {}
    for f in files:
        rs = [r for r in records if r["file"] == f]
        entry = {}
        if all(r["skip"] for r in rs):
            entry = {"disposition": "skipped_non_primary_record"}
        else:
            sids = []
            for r in rs:
                if r["skip"]: continue
                s = sid_by_filepart.get(f+r["part"]) or key_to_sid.get(key_of(r), "")
                if s and s not in sids: sids.append(s)
            entry = {"disposition": "source", "source_ids": sids}
            if sids: entry["source_id"] = sids[0]
        fmap[f] = entry
    json.dump(fmap, open("scratch/sources_file_mapping.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
    print("DONE added", added, "reused", reused, "failed", failed, "candidates", len(todo))

main()
