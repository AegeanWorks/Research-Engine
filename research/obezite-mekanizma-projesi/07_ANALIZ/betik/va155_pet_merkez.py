"""VA155 — ZAYIF-MERKEZ KURALI 5. UYGULAMA: PET_beyin_metabolizma (8, 0 fulltext).
  4 kayit dogrulandi, 3'u baglandi (7 kenar):
    42123692 fare, %15 fruktoz 8 hafta -> serebral glukoz kullaniminda
             azalma, Abeta42 artisi, bilissel bozulma
    42951206 fare, PET ile intragastrik besin yaniti, egzersiz
             bagirsak-beyin ve tokluk kontrolunu artiriyor
    43041367 FDG-PET metodoloji derlemesi - sinyal sistemik
             glukoz/insulin/tracer kinetigine bagimli (yeni gecerlilik kosulu)
    42369351 dogrulandi AMA karsilik dugum yok -> baglanmadi

  7 yeni kenar, 3 yeni dugum, matris v91. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "42123692": [("mek:fruktoz", "ANIMAL_MECHANISM"),
                 ("mek:PET_beyin_metabolizma", "ANIMAL_MECHANISM"),
                 ("mek:hipokampus", "ANIMAL_MECHANISM")],
    "42951206": [("mek:PET_beyin_metabolizma", "ANIMAL_MECHANISM"),
                 ("mek:bagirsak_beyin_ekseni", "ANIMAL_MECHANISM"),
                 ("mek:istah_davranis", "ANIMAL_MECHANISM")],
    "43041367": [("mek:PET_beyin_metabolizma", "REVIEW_LINK")],
}
UNMAPPED = {"42369351": "PCOS neuroimaging review — no matching node for the specific brain regions"}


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
    with ((C / "VA154-kanonik-v79.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    with (C / "VA155-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "connected", "finding"])
        w.writerow(["42123692", "MOUSE", 1, "15% fructose 8 weeks -> reduced cerebral glucose utilisation, Abeta42, cognitive impairment"])
        w.writerow(["42951206", "MOUSE", 1, "PET brain-wide response to intragastric nutrients; exercise augments gut-brain appetite control"])
        w.writerow(["43041367", "REVIEW", 1, "FDG-PET signal depends on systemic glucose/insulin, tracer kinetics and modelling -> validity condition"])
        w.writerow(["42369351", "HUMAN REVIEW", 0, UNMAPPED["42369351"]])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=et, origin="VA155")); added += 1
    with (C / "VA155-kanonik-v80.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA154-matris-v90.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; PET hub: fructose reduces cerebral glucose utilisation in mice; "
                "FDG-PET signal validity depends on systemic glucose/insulin — VA155")
    with (C / "VA155-matris-v91.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA155-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "weak-evidence hub (application 5)"])
        w.writerow(["target", "mek:PET_beyin_metabolizma"])
        w.writerow(["verified_connected", len(VERIFIED)])
        w.writerow(["verified_unmapped", ";".join(UNMAPPED)])
        w.writerow(["new_validity_condition", "FDG-PET signal depends on systemic glucose/insulin and tracer kinetics"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"PET hub: {len(VERIFIED)} connected, 1 unmapped, edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
