"""VA54 — VA53 sonrasi kalan uc belirsizligi kapatir:
  1) 5 tek-dugum bosluk iddiasini tematik olarak karakterize et
  2) 13 NO_KEYWORD kenari genisletilmis alias'larla yeniden siniflandir
  3) 610 'substantive' kararindan deterministik 12 ornek cikar (elle dogrulama icin)

Ledger'a YAZMAZ. Ciktilar: VA54-bosluk-dugumleri.csv, VA54-nokeyword-duzeltme.csv,
VA54-ozsel-ornekler.csv, VA54-ozet.csv
"""
import csv, re, random
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
REG = ROOT / "09_SENTEZ/iddia-register.csv"
SINGLETONS = ["2151", "2214", "2265", "2268", "2336"]

GAP_THEME = [
    ("T578/T588 meta", ["t578", "t588", "merkezi köprü", "üçlü", "açık"]),
    ("kompartman dışı", ["kompartman dışı", "böbrek", "karaciğer", "intestina", "pankreas"]),
    ("maruziyet/enzim yok", ["ölçülmedi", "0 hit", "test edilmemiş", "yok"]),
    ("derleme tavanı", ["derleme", "d3/e3"]),
]
# genisletilmis alias'lar (VA53 KW'si kacirmisti)
ALIAS = {
    "POMC-AgRP": ["pomc", "agrp", "nöropeptit", "cp e", "cpe", "pcsk1", "pcsk2"],
    "fruktoz": ["fruktoz", "fructose", "fruktos", "hfcs", "fruktokinaz", "khk"],
    "hipotalamus": ["hipotalamus", "hypothalam", "hipotalamik"],
    "inflamasyon": ["inflamasyon", "inflammation", "nlrp3", "il-1"],
    "otofaji": ["otofaji", "autophag", "lizozom", "lisozom", "chmp4b"],
    "ER-stres": ["er stres", "grp78", "ire1", "bip/chop"],
    "ferroptozis": ["ferroptoz", "ferroptosis", "gpx4", "slc7a11"],
}
NEG = ["ölçülmedi", "test edilmedi", "0 hit", "kanalı boş", "sonlanımı yok",
       "ölçümü yok", "yok (k12", "değil (k12", "doğrudan çalışma yok"]


def main():
    with (REG).open(encoding="utf-8-sig") as fh:
        rows = {x["id"]: x for x in csv.DictReader(fh)}
    with ((C / "VA53-siniflandirma.csv")).open(encoding="utf-8") as fh:
        cls = list(csv.DictReader(fh))

    # 1) singleton'larin temasi
    gap_rows = []
    for cid in SINGLETONS:
        low = (rows[cid]["claim"] or "").lower()
        themes = [name for name, keys in GAP_THEME if any(k in low for k in keys)]
        gap_rows.append(dict(node=f"iddia:{cid}", themes=";".join(themes) if themes else "other",
                             snippet=(rows[cid]["claim"] or "")[:120]))
    with (C / "VA54-bosluk-dugumleri.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["node", "themes", "snippet"])
        w.writeheader(); w.writerows(gap_rows)
    print("gap nodes:")
    for r in gap_rows: print(f"  {r['node']}: {r['themes']}")

    # 2) NO_KEYWORD'leri alias ile yeniden siniflandir
    nk = [x for x in cls if x["verdict"] == "NO_KEYWORD"]
    fix = []
    for x in nk:
        src, tgt = x["edge"].split(">")
        mech = src[4:].rstrip("-")
        cid = tgt[6:]
        low = (rows[cid]["claim"] or "").lower()
        hits = [a for a in ALIAS.get(mech, []) if a in low]
        # pozisyonel: olumsuzlama alias'in 80 karakter yakininda mi?
        adj_neg = False
        for a in hits:
            for m in re.finditer(re.escape(a), low):
                w = low[max(0, m.start()-80):m.start()+100]
                if any(n in w for n in NEG):
                    adj_neg = True
        if not hits:
            verdict = "STILL_UNRESOLVED"
        elif adj_neg:
            verdict = "RESOLVED_ARTIFACT"
        else:
            verdict = "RESOLVED_SUBSTANTIVE"
        fix.append(dict(edge=x["edge"], alias_hits=";".join(hits[:4]), verdict=verdict,
                        snippet=(rows[cid]["claim"] or "")[:110]))
    with (C / "VA54-nokeyword-duzeltme.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["edge", "alias_hits", "verdict", "snippet"])
        w.writeheader(); w.writerows(fix)
    print("\nNO_KEYWORD resolved:", dict(Counter(r["verdict"] for r in fix)))
    for r in fix: print(f"  {r['edge']}: {r['verdict']} [{r['alias_hits']}]")

    # 3) 610 substantive'den deterministik 12 ornek (elle dogrulama icin)
    subst = [x for x in cls if x["verdict"] == "SUBSTANTIVE"]
    random.seed(54)
    sample = random.sample(subst, 12)
    ex = []
    for x in sample:
        cid = x["edge"].split(">")[1][6:]
        txt = rows[cid]["claim"] or ""
        # mekanizma kelimesinin ilk gecisini bul, baglam cikar
        src = x["edge"].split(">")[0][4:].rstrip("-")
        aliases = ALIAS.get(src, [src.lower()])
        pos = min((txt.lower().find(a) for a in aliases if txt.lower().find(a) >= 0), default=0)
        ex.append(dict(edge=x["edge"], context=txt[max(0, pos - 80):pos + 140].replace("\n", " ")))
    with (C / "VA54-ozsel-ornekler.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["edge", "context"])
        w.writeheader(); w.writerows(ex)
    print(f"\nsubstantive sampled for manual verification: {len(ex)}")

    with (C / "VA54-ozet.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["gap_nodes_characterized", len(gap_rows)])
        w.writerow(["nokeyword_resolved", sum(1 for r in fix if r["verdict"].startswith("RESOLVED"))])
        w.writerow(["nokeyword_still_unresolved", sum(1 for r in fix if r["verdict"] == "STILL_UNRESOLVED")])
        w.writerow(["substantive_total", len(subst)])
        w.writerow(["substantive_sampled", len(ex)])


    # 4) 610 'substantive' kenarini backtick-arama-dizesi acisindan yeniden denetle
    #    (VA52'nin alias hatasi: query'ler Ingilizce, aliaslar Turkceydi)
    EN_ALIAS = {
        "fruktoz": ["fructose", "fruktoz", "hfcs"],
        "hipotalamus": ["hypothalamus", "hipotalamus", "hypothalamic"],
        "POMC-AgRP": ["pomc", "agrp", "POMC", "AgRP"],
        "inflamasyon": ["inflammation", "inflamasyon"],
        "ER-stres": ["er stress", "grp78", "ire1"],
        "otofaji": ["autophag", "otofaji", "lysosom", "lizozom"],
        "ferroptozis": ["ferroptosis", "ferroptoz"],
    }
    reaudit = []
    for x in cls:
        if x["verdict"] != "SUBSTANTIVE":
            continue
        src, tgt = x["edge"].split(">")
        mech = src[4:].rstrip("-")
        cid = tgt[6:]
        txt = rows[cid]["claim"] or ""
        low = txt.lower()
        aliases = EN_ALIAS.get(mech, [mech.lower()])
        # backtick icindeki ve disindaki gecisler
        query_spans = [(m.start(), m.end()) for m in re.finditer(r"`([^`]+)`", txt)]
        in_q = out_q = 0
        for a in aliases:
            for m in re.finditer(re.escape(a), low):
                inside = any(s <= m.start() < e for s, e in query_spans)
                if inside:
                    in_q += 1
                else:
                    out_q += 1
        verdict = "QUERY_ONLY_ARTIFACT" if in_q > 0 and out_q == 0 else (
            "MIXED" if in_q > 0 and out_q > 0 else "PROSE_ONLY")
        reaudit.append(dict(edge=x["edge"], in_query=str(in_q), in_prose=str(out_q), verdict=verdict))
    with (C / "VA54-substantive-reaudit.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["edge", "in_query", "in_prose", "verdict"])
        w.writeheader(); w.writerows(reaudit)
    print("\nsubstantive re-audit:", dict(Counter(r["verdict"] for r in reaudit)))

    with (C / "VA54-ozet.csv").open("a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["substantive_query_only", sum(1 for r in reaudit if r["verdict"] == "QUERY_ONLY_ARTIFACT")])
        w.writerow(["substantive_mixed", sum(1 for r in reaudit if r["verdict"] == "MIXED")])
        w.writerow(["substantive_prose_only", sum(1 for r in reaudit if r["verdict"] == "PROSE_ONLY")])


    # 5) kesin query-only (83) + NO_KEYWORD artefakt (4) kenarlarini cikar, grafi yeniden olc
    import csv as _csv
    from collections import defaultdict as _dd, deque as _dq

    def _build(remove):
        adj = _dd(set)
        base = C / "VA46-birlesik-kenarlar.csv"
        with (base).open(encoding="utf-8") as fh:
            for e in _csv.DictReader(fh):
                adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
        with ((C / "VA48-yeniden-baglama.csv")).open(encoding="utf-8") as fh:
            for r in _csv.DictReader(fh):
                a, b, e = r["isolated_claim"], r["entity"], r["main_claim"]
                adj[a].add(e); adj[e].add(a); adj[e].add(b); adj[b].add(e)
        for bad in ["iddia:1943", "iddia:2258", "iddia:2718"]:
            adj[bad].discard("mek:leptin"); adj["mek:leptin"].discard(bad)
        with ((C / "VA52-ada-baglama.csv")).open(encoding="utf-8") as fh:
            for r in _csv.DictReader(fh):
                a, e, b = r["island_claim"], r["entity"], r["main_claim"]
                adj[a].add(e); adj[e].add(a); adj[e].add(b); adj[b].add(e)
        with ((C / "VA53-kalici-artefakt.csv")).open(encoding="utf-8") as fh:
            for r in _csv.DictReader(fh):
                adj[r["source"]].discard(r["target"]); adj[r["target"]].discard(r["source"])
        for r in remove:
            adj[r[0]].discard(r[1]); adj[r[1]].discard(r[0])
        return adj

    def _comps(adj):
        seen, out = set(), []
        for n in sorted(adj):
            if n in seen: continue
            q, c = _dq([n]), []; seen.add(n)
            while q:
                u = q.popleft(); c.append(u)
                for v in sorted(adj[u]):
                    if v not in seen: seen.add(v); q.append(v)
            out.append(sorted(c))
        out.sort(key=len, reverse=True)
        return out

    remove2 = [(r["edge"].split(">")[0].rstrip("-"), r["edge"].split(">")[1])
               for r in reaudit if r["verdict"] == "QUERY_ONLY_ARTIFACT"]
    remove2 += [(r["edge"].split(">")[0].rstrip("-"), r["edge"].split(">")[1])
                for r in fix if r["verdict"] == "RESOLVED_ARTIFACT"]
    adj_v54 = _build(remove2)
    cc = _comps(adj_v54)
    print(f"\nVA54 final: removed {len(set(remove2))} edges; components={len(cc)} sizes={[len(c) for c in cc[:6]]}")
    with (C / "VA54-ozet.csv").open("a", encoding="utf-8", newline="") as f:
        w = _csv.writer(f)
        w.writerow(["final_edges_removed", len(set(remove2))])
        w.writerow(["final_components", len(cc)])
        w.writerow(["final_largest", len(cc[0])])


if __name__ == "__main__":
    main()
