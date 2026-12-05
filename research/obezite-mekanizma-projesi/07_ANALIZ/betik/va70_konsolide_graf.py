"""VA70 — Konsolide kopru->bosluk grafi:
  - C40..C51 topluluklari baglanir
  - VA69 ucu kaniti (PMID 25941364 / iddia 2091) TRIAD_EVIDENCE olarak merkeze alinir
  - Brandes betweenness + kapsama matrisi v7 yeniden uretilir

Ledger'a YAZMAZ. Ciktilar: VA70-topluluklar.csv, VA70-matris-v7.csv,
VA70-yapi.csv, VA70-konsolide.dot
"""
import csv, importlib.util
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
spec = importlib.util.spec_from_file_location("va56", ROOT / "07_ANALIZ/betik/va56_son_graf_metrikleri.py")
va56 = importlib.util.module_from_spec(spec); spec.loader.exec_module(va56)

NEW = [
    (39, "TEE/AEE enerji harcama (Speakman 2023)", "mek:leptin"),
    (40, "AKR1B10 hipotalamik kanal (katman:AKR1B10)", "katman:AKR1B10"),
    (41, "DGAT / ER-stres ipligi (katman:DGAT)", "katman:DGAT"),
    (42, "FOXA2 gelisimsel TF (katman:FOXA2)", "katman:FOXA2"),
    (43, "seipin/BSCL2 (katman:seipin)", "katman:seipin"),
    (44, "insan AgRP hucre kaynagi / E_GABA olcumu yok", "mek:POMC-AgRP"),
    (45, "KHK inhibitörü PF-06835919 klinik (kilo sonlanimi yok)", "mek:fruktoz"),
    (46, "izokalorik fruktoz kilo aldirmiyor (Sievenpiper)", "mek:fruktoz"),
    (47, "AR/AKR1B1 poliyol + ChREBP/SREBP1c derlemeleri", "mek:fruktoz"),
    (48, "sarkozin/folat dongusu NADPH", "mek:hipotalamus"),
    (49, "Severi 2021 figür duzeyi veri sorunu", "iddia:2263"),
    (50, "SINTER mastositoz DXA (alt küme)", "iddia:1943"),
]
PRIOR = [("C2","mek:POMC-AgRP"),("C3","mek:leptin"),("C4","iddia:2258"),("C5","mek:leptin"),
 ("C6","mek:POMC-AgRP"),("C7","mek:hipotalamus"),("C8","iddia:961"),("C9","iddia:1046"),
 ("C10","mek:POMC-AgRP"),("C11","katman:ACOT"),("C12","mek:POMC-AgRP"),
 ("C13","iplik:A_purinergik_ATP_adenozin"),("C14","iddia:2263"),("C15","mek:inflamasyon"),
 ("C16","mek:hipotalamus"),("C17","iddia:1943"),("C18","mek:leptin"),("C19","iddia:2787"),
 ("C20","mek:POMC-AgRP"),("C21","katman:ACOT"),("C22","iddia:929"),("C23","iddia:929"),
 ("C24","mek:POMC-AgRP"),("C25","mek:inflamasyon"),("C26","iddia:2263"),("C27","mek:leptin"),
 ("C28","katman:GLS"),("C29","katman:TFE3"),("C30","mek:POMC-AgRP"),("C31","katman:ACOT"),
 ("C32","iddia:2707"),("C33","katman:TMAO"),("C34","mek:POMC-AgRP"),("C35","mek:hipotalamus"),
 ("C36","mek:fruktoz"),("C37","mek:inflamasyon"),("C38","iddia:1943"),("C39","mek:POMC-AgRP")]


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
    gs = sorted(va56.communities(va56.build()).items(), key=lambda kv: -len(kv[1]))
    out = []
    for idx, label, target in NEW:
        lab, mem = gs[idx]
        out.append(dict(community=f"C{idx+1}", size=len(mem), claims=sum(1 for x in mem if x.startswith("iddia:")),
                        label=label, attach_target=target,
                        non_claim_nodes=";".join(sorted(x for x in mem if not x.startswith("iddia:"))[:5])))
    with (C / "VA70-topluluklar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["community","size","claims","label","attach_target","non_claim_nodes"])
        w.writeheader(); w.writerows(out)

    # kenarlar: VA59 taban + tum ozel kenarlar + VA69 ucu kaniti
    with ((C / "VA59-parsal-kenarlar.csv")).open(encoding="utf-8") as fh:
        edges = list(csv.DictReader(fh))
    edges.append(dict(source="PMID:42323164", target="iddia:2263", edge_type="NEAR_MISS_PROTOCOL"))
    edges.append(dict(source="iddia:2091", target="iddia:2263", edge_type="TRIAD_EVIDENCE"))
    for c, tgt in PRIOR:
        et = "REGISTERED_NO_RESULTS" if c == "C14" else "COMMUNITY_LINK"
        edges.append(dict(source=f"topluluk:{c}", target=tgt, edge_type=et))
    for r in out:
        edges.append(dict(source=f"topluluk:{r['community']}", target=r["attach_target"], edge_type="COMMUNITY_LINK"))
    adj = defaultdict(set)
    for e in edges:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    # matris v7 = v6 + ucu kanit satiri (zaten v6'da) + yeni topluluk destekleri
    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA69-matris-v6.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE (PMID 25941364); C1; C40-C51"
    with (C / "VA70-matris-v7.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    dot = ["digraph VA70_consolidated {", "  rankdir=LR;", "  node[shape=box,fontsize=8];",
           '  graph[label="VA70 triad found in own ledger + all communities"];']
    colors = {"TRIAD_EVIDENCE":"green,bold", "MEASUREMENT_ABSENT":"gray,dashed",
              "PARTIAL_MEASUREMENT":"blue,dashed", "NEAR_MISS_PROTOCOL":"orange,dashed",
              "REGISTERED_NO_RESULTS":"red,dashed", "COMMUNITY_LINK":"black"}
    for n in sorted(adj):
        col = "lightgreen" if n in ("iddia:2091","iddia:2263","PMID:25941364") else "white"
        dot.append(f'  "{n}" [style=filled,fillcolor={col}];')
    for e in edges:
        dot.append(f'  "{e["source"]}" -> "{e["target"]}" [{colors.get(e["edge_type"],"black")}];')
    dot.append("}")
    (C / "VA70-konsolide.dot").write_text("\n".join(dot), encoding="utf-8")

    with (C / "VA70-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["communities_attached_this_turn", len(out)])
        w.writerow(["total_communities_in_map", len(PRIOR)+len(out)])
        w.writerow(["triad_evidence_integrated", "PMID 25941364 / iddia 2091"])
        w.writerow(["triad_cell", "FILLED (VA69) — leptin AUC null, brain/appetite favor fructose"])
        w.writerow(["map_nodes", len(adj)]); w.writerow(["map_edges", len(edges)])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("attached:", [r['community'] for r in out])
    print(f"map nodes={len(adj)} edges={len(edges)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
