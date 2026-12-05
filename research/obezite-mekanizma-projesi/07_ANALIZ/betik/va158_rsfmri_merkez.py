"""VA158 — ZAYIF-MERKEZ KURALI 8. UYGULAMA: mek:RS_fMRI (5, 0 fulltext).
  4 INSAN kayit dogrulandi, 10 kenar eklendi:
    42230985 ergen siddetli obezite, HIPOTALAMIK rs-fMRI,
             acik/tok durum, NCT04208256 crossover
    43030110 n=99, RED-13 odul bazli yeme, DC/ReHo/VMHC
    43012903 n=48, yeme tutumlari ve rs-FC
    41495379 intranasal insulin + menstrual cycle, beyin aglari
             ve food-cue reaktivitesi

  10 yeni kenar, 4 yeni dugum, matris v94. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "42230985": [("mek:RS_fMRI", "EVIDENCE_LINK"), ("mek:hipotalamus", "EVIDENCE_LINK"),
                 ("mek:istah_davranis", "EVIDENCE_LINK")],
    "43030110": [("mek:RS_fMRI", "EVIDENCE_LINK"), ("mek:istah_davranis", "EVIDENCE_LINK")],
    "43012903": [("mek:RS_fMRI", "EVIDENCE_LINK"), ("mek:istah_davranis", "EVIDENCE_LINK")],
    "41495379": [("mek:RS_fMRI", "EVIDENCE_LINK"), ("mek:fMRI_food_cue", "EVIDENCE_LINK"),
                 ("mek:RS_fMRI", "TEMPORAL_CONTEXT")],
}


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
    with ((C / "VA157-kanonik-v82.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    with (C / "VA158-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding"])
        w.writerow(["42230985", "HUMAN ADOLESCENTS", "hypothalamic resting-state connectivity in severe obesity, fasting vs fed, NCT04208256 crossover"])
        w.writerow(["43030110", "HUMAN (99)", "RED-13 reward-based eating drive vs rs-fMRI DC/ReHo/VMHC"])
        w.writerow(["43012903", "HUMAN (48)", "eating attitudes (AEBQ) vs resting-state functional connectivity"])
        w.writerow(["41495379", "HUMAN WOMEN", "intranasal insulin x menstrual cycle phase on brain networks and food-cue reactivity"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=et, origin="VA158")); added += 1
    with (C / "VA158-kanonik-v83.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA157-matris-v93.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; RS-fMRI hub: 4 human studies (hypothalamic fasting/fed connectivity "
                "and insulin x cycle phase) added — VA158")
    with (C / "VA158-matris-v94.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA158-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "weak-evidence hub (application 8)"])
        w.writerow(["target", "mek:RS_fMRI"])
        w.writerow(["verified_records", len(VERIFIED)])
        w.writerow(["all_human", 4])
        w.writerow(["cycles_context", "menstrual phase as temporal context (41495379)"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"RS-fMRI hub: {len(VERIFIED)} human records, edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
