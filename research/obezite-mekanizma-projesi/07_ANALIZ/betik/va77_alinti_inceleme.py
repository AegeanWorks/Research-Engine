"""VA77 — VA76'da acik kalan 136 alintinin incelenmesi (Semantic Scholar
DOI anahtariyla erisildi: 105 kayit, 100'u abstract'li + 5'i baslikli).

Sonuc: insan fruktoz+CNS+leptin UCUlusu YOK. 4 mekanizma yakin-kacirma
baglantisi kuruldu. Brandes betweenness + matris v13 yeniden uretilir.
Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

# Semantic Scholar /paper/DOI:10.1073/pnas.1503358112/citations
# offset=0 limit=100 (abstract'li) + offset=100 (5 baslik) = 105 kayit tarandi.
SCAN = [
    dict(pmid="42269609", year=2026, title="Attenuated hypothalamic response to fructose via a dedicated gut-brain pathway",
         species="MOUSE", components="fructose + hypothalamic AgRP activity + PYY/Y2 vagal",
         missing="leptin YOK; insan YOK", verdict="NEAR_MISS_WRONG_SPECIES"),
    dict(pmid="37108533", year=2023, title="Hypothalamic Reactivity and Connectivity following Intravenous Glucose Administration",
         species="HUMAN", components="31 ozne, IV glukoz/saline crossover, hipotalamik fMRI",
         missing="fruktoz YOK; leptin YOK", verdict="NEAR_MISS_WRONG_SUGAR"),
    dict(pmid="40653085", year=2025, title="Fructose-induced synaptic and neuronal adaptations at NPY/AgRP neurons",
         species="MOUSE", components="fruktoz + arcuate NPY/AgRP patch-clamp",
         missing="leptin YOK; insan YOK", verdict="NEAR_MISS_WRONG_SPECIES"),
    dict(pmid="26478187", year=2016, title="Post-exercise appetite was affected by fructose content but not glycemic index",
         species="HUMAN", components="fruktoz + istah",
         missing="CNS olcumu YOK; leptin YOK", verdict="PARTIAL_MEASUREMENT"),
]

# (kaynak, hedef, kenar tipi, gerekce)
LINKS = [
    ("PMID:42269609", "mek:POMC-AgRP", "ANIMAL_MECHANISM",
     "fare: fruktoz AgRP aktivitesini glukozdan daha az baskiliyor, PYY/Y2 vagal"),
    ("PMID:42269609", "iddia:2263", "NEAR_MISS_PROTOCOL", "dogru kompartman ama fare ve leptin yok"),
    ("PMID:37108533", "mek:hipotalamus", "PARTIAL_MEASUREMENT", "insan hipotalamik fMRI ama glukoz, fruktoz/leptin yok"),
    ("PMID:40653085", "mek:POMC-AgRP", "ANIMAL_MECHANISM", "fare: fruktoz NPY/AgRP sinaptik uyarimi, leptin yok"),
    ("PMID:26478187", "mek:fruktoz", "PARTIAL_MEASUREMENT", "insan fruktoz+istah ama CNS/leptin yok"),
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
    with (C / "VA77-alinti-tarama.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["pmid","year","title","species","components","missing","verdict"])
        w.writeheader(); w.writerows(SCAN)
        w.writerow(dict(pmid="SUMMARY", year="", title="Semantic Scholar DOI citations: 105 works inspected (100 abstract + 5 title)",
                        species="", components="insan fruktoz+CNS+leptin uculusu: 0",
                        missing="OpenAlex 136 / SS 105 / Europe PMC 74 — indeks kapsamalari farkli",
                        verdict="NO_NEW_HUMAN_TRIAD"))

    with ((C / "VA76-kanonik-v3.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(r["source"], r["target"], r["edge_type"]) for r in canon}
    for src, tgt, et, why in LINKS:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA77"))
    with (C / "VA77-kanonik-v4.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA76-matris-v12.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; OpenAlex W1854089373; "
                                           "105 citing works scanned -> no new human triad (VA77)")
    with (C / "VA77-matris-v13.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA77-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["citing_works_inspected",105])
        w.writerow(["new_human_triads",0])
        w.writerow(["notable_near_misses",len(SCAN)])
        w.writerow(["index_counts","OpenAlex=136 / SemanticScholar=105 / EuropePMC=74"])
        w.writerow(["canonical_edges",len(canon)])
        w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"105 citing works inspected; 0 new human triad; {len(LINKS)} new links")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
