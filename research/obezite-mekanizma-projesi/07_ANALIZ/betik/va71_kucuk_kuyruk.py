"""VA71 — C52..C83 kucuk kuyruk topluluklarini baglar, betweenness ve
kapsama matrisi v8'i yeniden uretir. Ledger'a YAZMAZ.
"""
import csv, importlib.util
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
spec = importlib.util.spec_from_file_location("va56", ROOT / "07_ANALIZ/betik/va56_son_graf_metrikleri.py")
va56 = importlib.util.module_from_spec(spec); spec.loader.exec_module(va56)

TAG = {
 51:"mek:hipotalamus",52:"mek:fruktoz",53:"mek:leptin",54:"mek:POMC-AgRP",
 55:"mek:POMC-AgRP",56:"mek:POMC-AgRP",57:"mek:POMC-AgRP",58:"mek:POMC-AgRP",
 59:"mek:fruktoz",60:"mek:fruktoz",61:"mek:POMC-AgRP",62:"mek:fruktoz",
 63:"mek:leptin",64:"mek:POMC-AgRP",65:"mek:fruktoz",66:"mek:POMC-AgRP",
 67:"mek:leptin",68:"mek:POMC-AgRP",69:"mek:hipotalamus",70:"mek:POMC-AgRP",
 71:"mek:inflamasyon",72:"mek:leptin",73:"mek:leptin",74:"mek:fruktoz",
 75:"iddia:1943",76:"mek:fruktoz",77:"mek:fruktoz",78:"mek:fruktoz",
 79:"mek:fruktoz",80:"mek:fruktoz",81:"mek:fruktoz",82:"mek:inflamasyon",
}
LABEL = {
 51:"kan-hipotalamus bariyeri/glukoz kapisi",52:"BHB/SCD1-mTORC1",53:"bariatrik cerrahi",
 54:"tanisit laktat-HCAR1-POMC",55:"telafi edici acilik tetikleyicileri",56:"Korgan E_GABA preprint",
 57:"POMC TSC1 hiperfaji",58:"retinoid matris/agrekan",59:"GLP-1 fruktoz-ozgulluk (insanda yok)",
 60:"endokanabinoid enzimleri",61:"spexin/GALR2 + TH",62:"GLO1/glikoksalaz",
 63:"PPARα fibrat + BOS leptini",64:"D2 agonist/somatostatin",65:"FXR katmani",
 66:"NR4A1/mAChR",67:"yuksek-protein sibling",68:"rapamisin tek doz",
 69:"S1P kanalı + kafeterya proteom",70:"enkefalIN/PNOC",71:"CMC/P80 mukus mikrobiyota",
 72:"insan BOS/serum leptini orani (Rodrigues)",73:"retratutid",74:"Hall K mekanigi",
 75:"SINTER preprint durumu",76:"NR4A1 katmani",77:"glikojen/PPP/TKFC",
 78:"TRP kanallari + visfatin/NAMPT",79:"urokortin/UCN",80:"tiyoredoksin/peroksiredoksin",
 81:"LXR/DAG-PKC",82:"kalsinourin",
}
PRIOR = [("C2","mek:POMC-AgRP"),("C3","mek:leptin"),("C4","iddia:2258"),("C5","mek:leptin"),
 ("C6","mek:POMC-AgRP"),("C7","mek:hipotalamus"),("C8","iddia:961"),("C9","iddia:1046"),
 ("C10","mek:POMC-AgRP"),("C11","katman:ACOT"),("C12","mek:POMC-AgRP"),
 ("C13","iplik:A_purinergik_ATP_adenozin"),("C14","iddia:2263"),("C15","mek:inflamasyon"),
 ("C16","mek:hipotalamus"),("C17","iddia:1943"),("C18","mek:leptin"),("C19","iddia:2787"),
 ("C20","mek:POMC-AgRP"),("C21","katman:ACOT"),("C22","iddia:929"),("C23","iddia:929"),
 ("C24","mek:POMC-AgRP"),("C25","mek:inflamasyon"),("C26","iddia:2263"),("C27","mek:leptin"),
 ("C28","katman:GLS"),("C29","katman:TFE3"),("C30","mek:POMC-AgRP"),("C31","katman:ACOT"),
 ("C32","iddia:2707"),("C33","katman:TMAO"),("C34","mek:POMC-AgRP"),("C35","mek:hipotalamus"),
 ("C36","mek:fruktoz"),("C37","mek:inflamasyon"),("C38","iddia:1943"),("C39","mek:POMC-AgRP"),
 ("C40","mek:leptin"),("C41","katman:AKR1B10"),("C42","katman:DGAT"),("C43","katman:FOXA2"),
 ("C44","katman:seipin"),("C45","mek:POMC-AgRP"),("C46","mek:fruktoz"),("C47","mek:fruktoz"),
 ("C48","mek:fruktoz"),("C49","mek:hipotalamus"),("C50","iddia:2263"),("C51","iddia:1943")]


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
    gs = sorted(va56.communities(va56.build()).items(), key=lambda kv: -len(kv[1]))
    with ((C / "VA59-parsal-kenarlar.csv")).open(encoding="utf-8") as fh:
        edges = list(csv.DictReader(fh))
    edges.append(dict(source="PMID:42323164", target="iddia:2263", edge_type="NEAR_MISS_PROTOCOL"))
    edges.append(dict(source="iddia:2091", target="iddia:2263", edge_type="TRIAD_EVIDENCE"))
    for c, tgt in PRIOR:
        et = "REGISTERED_NO_RESULTS" if c == "C14" else "COMMUNITY_LINK"
        edges.append(dict(source=f"topluluk:{c}", target=tgt, edge_type=et))
    adj0 = defaultdict(set)
    for e in edges:
        adj0[e["source"]].add(e["target"]); adj0[e["target"]].add(e["source"])

    out = []
    for idx in sorted(TAG):
        lab, mem = gs[idx]
        tgt = TAG[idx]
        assert tgt in adj0, f"target not in map: {tgt}"
        out.append(dict(community=f"C{idx+1}", size=len(mem), claims=sum(1 for x in mem if x.startswith("iddia:")),
                        label=LABEL.get(idx,"?"), attach_target=tgt,
                        non_claim_nodes=";".join(sorted(x for x in mem if not x.startswith("iddia:"))[:4])))
        edges.append(dict(source=f"topluluk:C{idx+1}", target=tgt, edge_type="COMMUNITY_LINK"))
    with (C / "VA71-topluluklar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["community","size","claims","label","attach_target","non_claim_nodes"])
        w.writeheader(); w.writerows(out)

    adj = defaultdict(set)
    for e in edges:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))
    cols=["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
          "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA70-matris-v7.csv")).open(encoding="utf-8") as fh:
        m=list(csv.DictReader(fh))
    m2=[{c:r.get(c,"") for c in cols} for r in m]
    for r in m2:
        if r["claim"]=="iddia:2091":
            r["supporting_communities"]="TRIAD_EVIDENCE; C1; C52-C83"
    with (C / "VA71-matris-v8.csv").open("w", encoding="utf-8", newline="") as f:
        w=csv.DictWriter(f,fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA71-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w=csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["communities_attached_this_turn",len(out)])
        w.writerow(["total_communities_in_map",len(PRIOR)+len(out)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        w.writerow(["map_nodes",len(adj)]); w.writerow(["map_edges",len(edges)])
        for i,v in enumerate(rk[:10],1): w.writerow([f"top_bet_{i}",f"{v}={bet[v]}"])

    print("attached:", len(out), "communities C52-C83")
    print(f"map nodes={len(adj)} edges={len(edges)}")
    print("top bet:", [(v,bet[v]) for v in rk[:6]])


if __name__=="__main__":
    main()
