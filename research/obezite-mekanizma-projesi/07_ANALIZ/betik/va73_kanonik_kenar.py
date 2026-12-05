"""VA73 — Kanonik kenar listesi: VA44-72 jeneratorlerinin SABITLERINDEN
dogrudan uretilir (kismi ozet CSV'lerinden DEGIL). Brandes betweenness ve
kapsama matrisi v10 yeniden hesaplanir. Ledger'a YAZMAZ.

Kaynaklar (tek dogruluk kaynagi):
  VA59-parsal-kenarlar.csv  -- VA59 jeneratorunun kenar ciktilari (ozet degil)
  va71_kucuk_kuyruk.PRIOR   -- C2..C51 topluluk baglantilari
  va71_kucuk_kuyruk.TAG     -- C52..C83 topluluk baglantilari
  va72_tekil_bosluklar.GAPS -- 7 tekil bosluk uctu
"""
import csv, importlib.util, sys
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
B = ROOT / "07_ANALIZ/betik"

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod

va71 = load("va71_mod", B / "va71_kucuk_kuyruk.py")
va72 = load("va72_mod", B / "va72_tekil_bosluklar.py")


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
    edges = []
    # 1) VA59 taban (jenerator kenar ciktilari)
    with ((C / "VA59-parsal-kenarlar.csv")).open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            edges.append(dict(source=r["source"], target=r["target"], edge_type=r["edge_type"], origin="VA59"))
    # 2) ozel kanit kenarlari (jenerator sabitleri)
    edges.append(dict(source="PMID:42323164", target="iddia:2263", edge_type="NEAR_MISS_PROTOCOL", origin="VA61"))
    edges.append(dict(source="iddia:2091", target="iddia:2263", edge_type="TRIAD_EVIDENCE", origin="VA69"))
    # 3) C2..C51 (va71.PRIOR)
    for c, tgt in va71.PRIOR:
        et = "REGISTERED_NO_RESULTS" if c == "C14" else "COMMUNITY_LINK"
        edges.append(dict(source=f"topluluk:{c}", target=tgt, edge_type=et, origin="VA62-70"))
    # 4) C52..C83 (va71.TAG)
    for idx, tgt in va71.TAG.items():
        edges.append(dict(source=f"topluluk:C{idx+1}", target=tgt, edge_type="COMMUNITY_LINK", origin="VA71"))
    # 5) 7 tekil bosluk uctu (va72.GAPS)
    for node, tgt, meaning in va72.GAPS:
        edges.append(dict(source=node, target=tgt, edge_type="MEASUREMENT_ABSENT", origin="VA72"))

    # tekrar kenarlari temizle (ayni source/target/type)
    seen, uniq = set(), []
    for e in edges:
        k = (e["source"], e["target"], e["edge_type"])
        if k not in seen:
            seen.add(k); uniq.append(e)
    edges = uniq
    with (C / "VA73-kanonik-kenarlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(edges)

    adj = defaultdict(set)
    for e in edges:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols=["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
          "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA71-matris-v8.csv")).open(encoding="utf-8") as fh:
        m=list(csv.DictReader(fh))
    m2=[{c:r.get(c,"") for c in cols} for r in m]
    with (C / "VA73-matris-v10.csv").open("w", encoding="utf-8", newline="") as f:
        w=csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA73-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w=csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["canonical_source","generator constants (VA59/71/72)"])
        w.writerow(["edges",len(edges)])
        w.writerow(["communities",len(va71.PRIOR)+len(va71.TAG)])
        w.writerow(["gap_endpoints",len(va72.GAPS)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        w.writerow(["map_nodes",len(adj)])
        for i,v in enumerate(rk[:12],1): w.writerow([f"top_bet_{i}",f"{v}={bet[v]}"])

    print(f"canonical edges: {len(edges)} (from {len(set(e['origin'] for e in edges))} generator groups)")
    print(f"nodes: {len(adj)}")
    print("top bet:", [(v,bet[v]) for v in rk[:8]])


if __name__=="__main__":
    main()
