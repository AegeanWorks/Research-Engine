"""VA62 — Yeni CT.gov v2 sorgulari uculusu bulamadi; fallback olarak VA56'nin
karakterize edilmemis 2. buyuk toplulugunu (C2, 216 dugum) haritaya baglar.
C2 = POMC/AgRP nöropeptit toplulugu (PMID/katman yok, sadece mekanizma kenarlari).

Ledger'a YAZMAZ. Ciktilar: VA62-ctgov.csv, VA62-topluluk.csv, VA62-yapi.csv
"""
import csv, importlib.util
from collections import defaultdict, deque, Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
spec = importlib.util.spec_from_file_location("va56", ROOT / "07_ANALIZ/betik/va56_son_graf_metrikleri.py")
va56 = importlib.util.module_from_spec(spec); spec.loader.exec_module(va56)


def brandes(adj):
    bet = {v: 0.0 for v in adj}
    for s in sorted(adj):
        stack, pred = [], defaultdict(list)
        dist, sigma = {s: 0}, {s: 1}
        q = deque([s])
        while q:
            u = q.popleft(); stack.append(u)
            for w in sorted(adj[u]):
                if w not in dist:
                    dist[w] = dist[u] + 1; sigma[w] = 0; q.append(w)
                if dist[w] == dist[u] + 1:
                    sigma[w] += sigma[u]; pred[w].append(u)
        delta = defaultdict(float)
        while stack:
            w = stack.pop()
            for v in pred[w]:
                delta[v] += (sigma[v] / sigma[w]) * (1 + delta[w])
            if w != s: bet[w] += delta[w]
    return {v: round(bet[v] / 2.0, 3) for v in bet}


def main():
    # 1) CT.gov v2 sonuclari
    with (C / "VA62-ctgov.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["query", "total_count", "triad_found", "note"])
        w.writerow(["AREA[InterventionName]fructose AND AREA[OutcomeMeasureTitle](leptin) AND AREA[OutcomeMeasureTitle](appetite OR hypothalamic OR brain)", 0, "NO", "CT.gov v2 API, 0 kayit"])
        w.writerow(["fructose AND (fMRI OR magnetic resonance OR hypothalamic)", 65, "NO", "en yakinlar karaciger/kas MRS, egzersiz, gebelik — uculu yok"])
        w.writerow(["kumulatif", "", 0, "T578/T588 + VA59(12) + VA61(10) + VA62(2 CT.gov) = 24 arama, 0 uculu"])

    # 2) C2 toplulugunu karakterize et
    adj = va56.build()
    groups = sorted(va56.communities(adj).items(), key=lambda kv: -len(kv[1]))
    c2 = groups[1][1]
    with ((ROOT / "09_SENTEZ/iddia-register.csv")).open(encoding="utf-8-sig") as fh:
        rows = {x["id"]: x for x in csv.DictReader(fh)}
    claim_ids = [x[6:] for x in c2 if x.startswith("iddia:")]
    kw = {"POMC": 0, "AgRP": 0, "tokluk": 0, "otofaji/lizozom": 0}
    for cid in claim_ids:
        t = (rows[cid]["claim"] or "").lower() if cid in rows else ""
        if "pomc" in t: kw["POMC"] += 1
        if "agrp" in t: kw["AgRP"] += 1
        if "tokluk" in t or "satiety" in t: kw["tokluk"] += 1
        if "otofaji" in t or "lizozom" in t: kw["otofaji/lizozom"] += 1
    with (C / "VA62-topluluk.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["community", "C2 (2. en buyuk)"]); w.writerow(["nodes", len(c2)])
        w.writerow(["claims", len(claim_ids)])
        w.writerow(["mechanism_nodes", ";".join(sorted(x for x in c2 if x.startswith("mek:")))])
        w.writerow(["pmids", sum(1 for x in c2 if x.startswith("PMID:"))])
        w.writerow(["layers", sum(1 for x in c2 if x.startswith("katman:"))])
        for k, v in kw.items(): w.writerow([f"keyword_{k}", v])
        w.writerow(["label", "POMC/AgRP nöropeptit+iştah topluluğu"])

    # 3) haritaya COMMUNITY_LINK ile bagla (mek:POMC-AgRP zaten haritada)
    with ((C / "VA61-yakin-kacan.csv")).open(encoding="utf-8") as fh:
        edges = list(csv.DictReader(fh))  # sadece kayit; asil kenarlar VA59
    with ((C / "VA59-parsal-kenarlar.csv")).open(encoding="utf-8") as fh:
        edges = list(csv.DictReader(fh))
    edges.append(dict(source="topluluk:C2_POMC_AgRP", target="mek:POMC-AgRP", edge_type="COMMUNITY_LINK"))
    adj2 = defaultdict(set)
    for e in edges:
        adj2[e["source"]].add(e["target"]); adj2[e["target"]].add(e["source"])
    bet = brandes(adj2)
    rk = sorted(adj2, key=lambda v: (-bet[v], v))
    with (C / "VA62-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["community_nodes_characterized", len(c2)])
        w.writerow(["community_attached", "topluluk:C2_POMC_AgRP -> mek:POMC-AgRP"])
        w.writerow(["map_nodes", len(adj2)]); w.writerow(["map_edges", len(edges)])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("C2:", len(c2), "nodes |", kw)
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
