"""VA72 — 28. arama (CSF fructose + plasma leptin + human crossover) 0 hit.
7 tekil bosluk-kayit dugumunu MEASUREMENT_ABSENT ucu olarak konsolide grafa
baglar; Brandes betweenness + kapsama matrisi v9 uretir. Ledger'a YAZMAZ.
"""
import csv, importlib.util
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
spec = importlib.util.spec_from_file_location("va56", ROOT / "07_ANALIZ/betik/va56_son_graf_metrikleri.py")
va56 = importlib.util.module_from_spec(spec); spec.loader.exec_module(va56)

# (tekil dugum, baglanacagi bosluk/hedef, anlam)
GAPS = [
 ("iddia:2250", "iddia:2091", "aldolaz/G3BP1 beta-hucre — fruktoz/hipotalamus okulmadi"),
 ("iddia:2265", "iddia:2091", "T578/T588 meta: olcum var, ucu ayni protokolde YOK (VA69'da bulundu)"),
 ("iddia:2268", "iddia:2258", "kloroid/BOS fruktoz-spesifik salinim olcumu yok"),
 ("iddia:2336", "iddia:2091", "ChREBP bile hipotalamus x fruktozda olculmedi"),
 ("iddia:2632", "iddia:1943", "chemerin/RARRES2/CMKLR1 fruktoz kesismi 0 hit"),
 ("iddia:2151", "iddia:2250", "HFCS→serotonin/striatum, hipotalamus DEGIL"),
 ("iddia:2214", "iddia:2632", "HFCS→bobrek NLRP3/karaciger fruktokinaz, kompartman disi"),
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
            for v in pred[w]:
                delta[v] += (sigma[v] / sigma[w]) * (1 + delta[w])
            if w != s: bet[w] += delta[w]
    return {v: round(bet[v]/2.0, 3) for v in bet}


def main():
    with (C / "VA72-arama.csv").open("w", encoding="utf-8", newline="") as f:
        w=csv.writer(f); w.writerow(["query","hits","triad","note"])
        w.writerow(['"CSF fructose" AND "plasma leptin" AND human AND (cross-over OR within-subject)',0,"NO",
                    "28. arama: 0 kayit — ama VA69 kaniti baska bir yolla bulunmustu"])
        w.writerow(["kumulatif",28,0,"27 Europe PMC/CT.gov/preprint + 1 OPENALEX 429 (sayilmadi) + web"])

    # VA71 tum kenarlarini yeniden kur (VA59 + ozel + 51+32 topluluk)
    with ((C / "VA59-parsal-kenarlar.csv")).open(encoding="utf-8") as fh:
        edges = list(csv.DictReader(fh))
    edges.append(dict(source="PMID:42323164", target="iddia:2263", edge_type="NEAR_MISS_PROTOCOL"))
    edges.append(dict(source="iddia:2091", target="iddia:2263", edge_type="TRIAD_EVIDENCE"))
    # VA62-71 topluluk baglantilari: onceki jenerator CSV'lerinden oku
    for f, tcol in [("VA66-topluluklar.csv","attach_target"),("VA67-topluluklar.csv","attach_target")]:
        with ((C / f)).open(encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                edges.append(dict(source=f"topluluk:{r['community']}", target=r[tcol], edge_type="COMMUNITY_LINK"))
    for f in ["VA68-topluluklar.csv","VA70-topluluklar.csv","VA71-topluluklar.csv"]:
        with ((C / f)).open(encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                edges.append(dict(source=f"topluluk:{r['community']}", target=r["attach_target"], edge_type="COMMUNITY_LINK"))
    # VA63-65 topluluklari (CSV'lerinden)
    for f in ["VA63-topluluklar.csv","VA64-topluluklar.csv","VA65-topluluklar.csv"]:
        if (C / f).exists():
            with ((C / f)).open(encoding="utf-8") as fh:
                for r in csv.DictReader(fh):
                    tg = r.get("attach_target") or r.get("hedef") or ""
                    if tg: edges.append(dict(source=f"topluluk:{r['community']}", target=tg, edge_type="COMMUNITY_LINK"))
    # VA62 CSV'si tekil dosya (metric/value) — C2 elle eklenir
    edges.append(dict(source="topluluk:C2", target="mek:POMC-AgRP", edge_type="COMMUNITY_LINK"))
    # VA63 CSV'sinde attach_target yok (sample var) — C3/C4 elle eklenir
    edges.append(dict(source="topluluk:C3", target="mek:leptin", edge_type="COMMUNITY_LINK"))
    edges.append(dict(source="topluluk:C4", target="iddia:2258", edge_type="COMMUNITY_LINK"))
    # 7 tekil bosluk ucu
    for node, tgt, meaning in GAPS:
        edges.append(dict(source=node, target=tgt, edge_type="MEASUREMENT_ABSENT"))
    with (C / "VA72-bosluk-uclari.csv").open("w", encoding="utf-8", newline="") as f:
        w=csv.writer(f); w.writerow(["node","attach_target","edge_type","meaning"])
        for node,tgt,meaning in GAPS: w.writerow([node,tgt,"MEASUREMENT_ABSENT",meaning])

    adj=defaultdict(set)
    for e in edges:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet=brandes(adj)
    rk=sorted(adj,key=lambda v:(-bet[v],v))
    cols=["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
          "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA71-matris-v8.csv")).open(encoding="utf-8") as fh:
        m=list(csv.DictReader(fh))
    m2=[{c:r.get(c,"") for c in cols} for r in m]
    with (C / "VA72-matris-v9.csv").open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA72-yapi.csv").open("w",encoding="utf-8",newline="") as f:
        w=csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["singleton_gap_nodes_attached",len(GAPS)])
        w.writerow(["total_communities_in_map",90])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        w.writerow(["map_nodes",len(adj)]); w.writerow(["map_edges",len(edges)])
        for i,v in enumerate(rk[:10],1): w.writerow([f"top_bet_{i}",f"{v}={bet[v]}"])

    print("attached 7 singleton gap nodes")
    print(f"map nodes={len(adj)} edges={len(edges)}")
    print("top bet:", [(v,bet[v]) for v in rk[:6]])


if __name__=="__main__":
    main()
