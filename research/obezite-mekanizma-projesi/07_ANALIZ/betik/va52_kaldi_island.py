"""VA52 — VA51'de filtre sonrasi kopan 12 dugumluk mastositoz/DXA adasini
substantive paylasilan varliklarla (dxa / fibrat / mastositoz) yeniden baglar
ve non-leptin mekanizma kenarlarini 'arama-dizesi' artefaktlari acisindan denetler.

Ledger'a YAZMAZ. Ciktilar:
  VA52-ada-baglama.csv        -- ada -> varlik -> ana iddia kenarlari (kanitli)
  VA52-mekanizma-denetim.csv  -- non-leptin mekanizma kenar denetimi
  VA52-baglanti-ozet.csv      -- once/sonra
"""
import csv, re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
REG = ROOT / "09_SENTEZ/iddia-register.csv"
ISLAND = ["1943", "1944", "1947", "1948", "1960", "1980", "1981", "1989", "2016"]
# Substantive varliklar: dxa (19 ana iddia buyuk bilesende), fibrat (33), mastositoz (diger MCAS toplulugu)
ENTITIES = ["dxa", "fibrat", "mastositoz"]


def build_adj():
    adj = defaultdict(set)
    with ((C / "VA46-birlesik-kenarlar.csv")).open(encoding="utf-8") as fh:
        for e in csv.DictReader(fh):
            adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    with ((C / "VA48-yeniden-baglama.csv")).open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            a, b, e = r["isolated_claim"], r["entity"], r["main_claim"]
            adj[a].add(e); adj[e].add(a); adj[e].add(b); adj[b].add(e)
    for bad in ["iddia:1943", "iddia:2258", "iddia:2718"]:
        adj[bad].discard("mek:leptin"); adj["mek:leptin"].discard(bad)
    return adj


def comps(adj):
    seen, out = set(), []
    for n in sorted(adj):
        if n in seen: continue
        q, c = deque([n]), []; seen.add(n)
        while q:
            u = q.popleft(); c.append(u)
            for v in sorted(adj[u]):
                if v not in seen: seen.add(v); q.append(v)
        out.append(set(c))
    out.sort(key=len, reverse=True)
    return out


def main():
    with (REG).open(encoding="utf-8-sig") as fh:
        rows = {x["id"]: x for x in csv.DictReader(fh)}
    adj0 = build_adj()
    c0 = comps(adj0)
    big0 = c0[0]
    print(f"before: components={len(c0)} sizes={[len(c) for c in c0[:4]]}")

    # 1) adayi buyuk bilesene bagla: varlik uzerinden
    links = []
    adj1 = {k: set(v) for k, v in adj0.items()}
    for ent in ENTITIES:
        main_targets = [cid for cid, r in rows.items()
                        if ent in (r["claim"] or "").lower() and f"iddia:{cid}" in big0 and cid not in ISLAND]
        for cid in ISLAND:
            if ent in (rows[cid]["claim"] or "").lower():
                for t in main_targets[:8]:
                    links.append(dict(island_claim=f"iddia:{cid}", entity=ent, main_claim=f"iddia:{t}",
                                      evidence=(rows[t]["claim"] or "")[:90]))
                    a, b, n = f"iddia:{cid}", ent, f"iddia:{t}"
                    adj1[a].add(n); adj1[n].add(a)
    with (C / "VA52-ada-baglama.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["island_claim", "entity", "main_claim", "evidence"])
        w.writeheader(); w.writerows(links)
    print(f"reattachment edges: {len(links)}")

    # 2) non-leptin mekanizma denetimi -- 'arama-dizesi' belirtegi (muhafazakar)
    with ((C / "VA46-birlesik-kenarlar.csv")).open(encoding="utf-8") as fh:
        mrows = [r for r in csv.DictReader(fh)
             if r["edge_type"] == "mechanism_claim" and r["source"] != "mek:leptin"]
    audit = []
    for r in mrows:
        cid = r["target"][6:]; txt = rows[cid]["claim"] or "" if cid in rows else ""
        mech = r["source"][4:]
        # arama-dizesi: backtick ici query + mekanizma kelimesi
        queries = re.findall(r"`([^`]+)`", txt)
        search_only = any(mech.lower() in q.lower() for q in queries) and not any(
            mech.lower() in txt[m.start():m.start()+80].lower().replace("and (", "")
            for m in re.finditer(r"[. ]" + re.escape(mech), txt, re.I))
        tight = ["ölçülmedi", "sonlanımı yok", "yok (k12", "değil (k12",
                 "erlölçmedi", "yok (t578", "yok (t588"]
        neg_hit = [m for m in tight if m in txt.lower()]
        audit.append(dict(edge=f"{r['source']}->{r['target']}",
                          search_query_present="yes" if any(mech.lower() in q.lower() for q in queries) else "no",
                          negation_marker=";".join(neg_hit) if neg_hit else "none",
                          verdict="search_string_only" if search_only else "substantive_or_mixed"))
    with (C / "VA52-mekanizma-denetim.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["edge", "search_query_present", "negation_marker", "verdict"])
        w.writeheader(); w.writerows(audit)
    from collections import Counter
    print("mechanism audit:", dict(Counter(a["verdict"] for a in audit)))

    c1 = comps(adj1)
    print(f"after:  components={len(c1)} sizes={[len(c) for c in c1[:4]]}")

    with (C / "VA52-baglanti-ozet.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "before", "after"])
        w.writerow(["components", len(c0), len(c1)])
        w.writerow(["largest", len(c0[0]), len(c1[0])])
        w.writerow(["mastocytosis_island", "detached(12)", "reattached" if len(c1) == 1 else "partial"])
        w.writerow(["reattachment_edges", 0, len(links)])
        w.writerow(["non_leptin_edges_audited", 0, len(audit)])


if __name__ == "__main__":
    main()
