"""VA103 — PMID 21205113 core abstract (ledger'da VAR): 9 insan, IV
glukoz/fruktoz/saline, BOLD fMRI; kortikal BOLD glukozda↑ fruktozda↓;
HIPOTALAMIK BOLD degismedi (ikisi de). Kan: glukoz/fruktoz/laktat/insulin;
LEPTIN OLCULMEDI. Yeni CNS+fruktoz ama leptin YOK ornegi.

Ayrica konsolide absent-deseni istatistigi:
  - mek:leptin'e gelen MEASUREMENT_ABSENT kenari sayisi
  - mek:hipotalamus'a gelen FULLTEXT_VERIFIED sayisi

3 yeni kenar, matris v39. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

FINDINGS = [
    dict(item="design", detail="9 healthy subjects, IV glucose/fructose/saline 0.3 mg/kg over 2 min, randomized double-blind crossover, BOLD fMRI", verdict="CONFIRMED"),
    dict(item="cortical BOLD", detail="glucose increased cortical control areas (p=0.002); fructose decreased them (p=0.006) — opposite responses", verdict="CONFIRMED"),
    dict(item="hypothalamic BOLD", detail="neither infusion significantly altered hypothalamic BOLD signal", verdict="NULL_HYPOTHALAMIC"),
    dict(item="blood", detail="glucose, fructose, lactate, insulin measured; LEPTIN NOT MEASURED", verdict="LEPTIN_ABSENT"),
    dict(item="pattern", detail="another human fructose+CNS study without leptin arm; consistent complementarity", verdict="CONFIRMED"),
]
EDGES = [
    ("PMID:21205113", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:21205113", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:21205113", "mek:leptin", "MEASUREMENT_ABSENT"),
]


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
    with (C / "VA103-iv-fmri.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["item","detail","verdict"])
        for r in FINDINGS: w.writerow([r["item"], r["detail"], r["verdict"]])

    with ((C / "VA102-kanonik-v29.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA103")); added += 1
    with (C / "VA103-kanonik-v30.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    lept_abs = sum(1 for e in canon if e["target"] == "mek:leptin" and e["edge_type"] == "MEASUREMENT_ABSENT")
    hypo_full = sum(1 for e in canon if e["target"] == "mek:hipotalamus" and e["edge_type"] == "FULLTEXT_VERIFIED")
    hypo_abs = sum(1 for e in canon if e["target"] == "mek:hipotalamus" and e["edge_type"] == "MEASUREMENT_ABSENT")

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA102-matris-v38.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; 21205113 human IV fructose fMRI — cortical signal, "
                                           "hypothalamic null, no leptin — VA103")
    with (C / "VA103-matris-v39.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA103-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["verified","PMID 21205113 (core abstract)"])
        w.writerow(["no_leptin_arm_added",1])
        w.writerow(["leptin_measurement_absent_edges_total",lept_abs])
        w.writerow(["hypothalamus_fulltext_edges",hypo_full])
        w.writerow(["hypothalamus_absent_edges",hypo_abs])
        w.writerow(["new_human_triads",0])
        w.writerow(["edges_added",added])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"IV fMRI verified; leptin-absent edges total={lept_abs}, hypothalamic fulltext={hypo_full}")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes (+{added})")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
