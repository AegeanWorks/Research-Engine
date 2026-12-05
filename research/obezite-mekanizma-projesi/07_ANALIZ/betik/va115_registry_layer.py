"""VA115 — KLINIK CALISMA KAYIT KATMANI ( ClinicalTrials.gov API v2 ).
  'fructose AND leptin' -> 25 kayit; 6 anahtar protokol detaylandirildi.
  Hepsi COMPLETED ama HICBIRINDE sonuç POST EDILMIS DEGIL (hasResults=false).
  Goruntuleme terimli aramalar: fructose+fMRI = 0, fructose+CBF = 0,
  fructose+leptin+imaging = 4 (hiçbiri dört bileşenli protokol degil).

  Yeni dugum: mek:CBF (VA101 insan hipotalamik ASL-CBF + NCT01808846).
  REGISTERED_NO_RESULTS = kayit var, sonuç yok; bu, 'ölçülmedi' degil
  'ölçüldü ama yayinlanmadi' anlamina gelen ayri bir absans sinifi.

  18 yeni kenar, 7 yeni dugum, matris v51. Ledger'a YAZMAZ.
"""
import csv
import json
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

# (NCT, mek hedefleri) — kayitta gercekten yer alan outcome'lara gore
REGISTERED = {
    "NCT00651001": ["mek:fruktoz", "mek:leptin"],
    "NCT06671756": ["mek:fruktoz", "mek:leptin"],
    "NCT01797042": ["mek:fruktoz", "mek:leptin"],
    "NCT03032120": ["mek:leptin", "mek:istah_davranis"],
    "NCT01808846": ["mek:CBF"],
    "NCT02876796": ["mek:fruktoz", "mek:leptin"],
}
TRIAD_CLAIM = "iddia:2091"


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
            for v in pred[w]: delta[v] += (sigma[v]/sigma[w]) * (1 + delta[w])
            if w != s: bet[w] += delta[w]
    return {v: round(bet[v]/2.0, 3) for v in bet}


def main():
    raw = json.loads((C / "VA115-clinicaltrials-raw.json").read_text(encoding="utf-8"))
    with ((C / "VA114-kanonik-v39.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA115-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["nct", "title", "status", "has_results", "start", "completion",
                    "outcomes", "mek_targets"])
        rec = {x["nct"]: x for x in raw["key_studies"]}
        for nct, targets in REGISTERED.items():
            x = rec[nct]
            w.writerow([nct, x["title"], x["status"], x["hasResults"], x["start"],
                        x["completion"], " | ".join(x["outcomes"]), ";".join(targets)])

    with (C / "VA115-aramalar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["term", "total_reported_hits", "studies_returned", "ncts"])
        for s in raw["searches"]:
            w.writerow([s["term"], s["total_reported_hits"], s["studies_returned"],
                        ";".join(s.get("ncts", []))])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for nct, targets in REGISTERED.items():
        batch = [(nct, t, "REGISTERED_NO_RESULTS") for t in targets]
        batch.append((nct, TRIAD_CLAIM, "REGISTERED_NO_RESULTS"))
        for s, t, et in batch:
            if (s, t, et) not in existing:
                canon.append(dict(source=s, target=t, edge_type=et, origin="VA115")); added += 1
    bridge = ("mek:CBF", "mek:hipotalamus", "EVIDENCE_LINK")
    if bridge not in existing:
        canon.append(dict(source=bridge[0], target=bridge[1],
                          edge_type=bridge[2], origin="VA115")); added += 1
    with (C / "VA115-kanonik-v40.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "target", "edge_type", "origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj); rk = sorted(adj, key=lambda v: (-bet[v], v))
    seen, comps = set(), []
    for n in sorted(adj):
        if n in seen: continue
        q = deque([n]); seen.add(n); c = []
        while q:
            u = q.popleft(); c.append(u)
            for v in adj[u]:
                if v not in seen: seen.add(v); q.append(v)
        comps.append(len(c))

    cols = ["claim", "pmid", "primary_component", "CNS-fruktoz/poliyol", "istah-ornegi",
            "leptin-veya-ogl-Ahormon", "same_protocol_triad", "supporting_communities"]
    with ((C / "VA114-matris-v50.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; registry layer: 6 completed protocols with relevant outcomes, "
                "0 with posted results, 0 four-component protocol — VA115")
    with (C / "VA115-matris-v51.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA115-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["registry_search_hits", 25])
        w.writerow(["key_protocols", len(REGISTERED)])
        w.writerow(["completed", sum(1 for x in raw["key_studies"] if x["status"] == "COMPLETED")])
        w.writerow(["with_posted_results", sum(1 for x in raw["key_studies"] if x["hasResults"])])
        w.writerow(["four_component_protocols", 0])
        w.writerow(["fructose_fmri_registry_hits", 0])
        w.writerow(["fructose_cbf_registry_hits", 0])
        w.writerow(["new_node", "mek:CBF"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"registry: {len(REGISTERED)} protocols, posted results=0, four-component=0")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}; components={len(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
