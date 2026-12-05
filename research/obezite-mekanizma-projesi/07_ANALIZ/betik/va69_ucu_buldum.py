"""VA69 — Kritik bulgu: 25941364 (Luo 2015, PNAS) ledger'da IDDIA 2091'de
yalnizca CNS+istah bileseni icin kayitli. FULL TEXT dogruladi: ayni 24
gonullude fruktoz/glukoz crossover, fMRI, plazma LEPTIN (Luminex, AUC)
VE istah VAS + yemek secimi OLculdu -> uculu TEK PROTOKOLDE OLCOLDU.

Bu bir AIKit ic-isleyis bulgusudur: bosluk kaydi (iddia 2263) kendi
ledger'indaki bir calismanin leptin bilesenini gormemistir.

Ledger'a YAZMAZ. Ciktilar: VA69-uculu-kanit.csv, VA69-matris-v6.csv,
VA69-yapi.csv
"""
import csv, importlib.util
from collections import defaultdict, deque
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
    proof = [
        ("PMID:25941364", "Luo et al. 2015 PNAS, PMC4443321", "fruktoz 75g vs glukoz, 24 saglikli gonullu, cift-kor crossover",
         "fMRI (beyin) + plazma leptin (Luminex, 0/30/60 dk, AUC) + istah VAS + yemek-odak secim gorevi",
         "AYNI PROTOKOLDE HEPSI VAR", "leptin AUC fruktoz/glukoz arasinda FARK YOK; fruktozda beyin odul yaniti + istah + YAP gorevde artan yemek tercihi"),
    ]
    with (C / "VA69-uculu-kanit.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["source", "study", "design", "components_measured", "verdict", "result"])
        w.writerows(proof)

    # matris v6: ucu hucresi ARTIK DOLU (2915 sayili)
    cols = ["claim", "pmid", "primary_component", "CNS-fruktoz/poliyol", "istah-ornegi",
            "leptin-veya-ogl-Ahormon", "same_protocol_triad", "supporting_communities"]
    with ((C / "VA65-matris-v5.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    m2.append({"claim": "iddia:2091", "pmid": "25941364", "primary_component": "Luo 2015 PNAS — fruktoz+beyin+leptin+istah",
               "CNS-fruktoz/poliyol": "MEASURED", "istah-ornegi": "MEASURED",
               "leptin-veya-ogl-Ahormon": "MEASURED (Luminex, AUC)",
               "same_protocol_triad": "YES — 24 ozne, ayni crossover protokol; sonuc: leptin AUC fark YOK, beyin/istah fruktozda YUKSEK",
               "supporting_communities": "C1 (ana ag)"})
    with (C / "VA69-matris-v6.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    # harita: gercek EVIDENCE_LINK 2091 -> 2263
    with ((C / "VA59-parsal-kenarlar.csv")).open(encoding="utf-8") as fh:
        edges = list(csv.DictReader(fh))
    edges.append(dict(source="PMID:42323164", target="iddia:2263", edge_type="NEAR_MISS_PROTOCOL"))
    edges.append(dict(source="iddia:2091", target="iddia:2263", edge_type="TRIAD_EVIDENCE"))
    prior = [("C2","mek:POMC-AgRP"),("C3","mek:leptin"),("C4","iddia:2258"),("C5","mek:leptin"),
             ("C6","mek:POMC-AgRP"),("C7","mek:hipotalamus"),("C8","iddia:961"),("C9","iddia:1046"),
             ("C10","mek:POMC-AgRP"),("C11","katman:ACOT"),("C12","mek:POMC-AgRP"),
             ("C13","iplik:A_purinergik_ATP_adenozin"),("C14","iddia:2263"),("C15","mek:inflamasyon"),
             ("C16","mek:hipotalamus"),("C17","iddia:1943"),("C18","mek:leptin"),("C19","iddia:2787"),
             ("C20","mek:POMC-AgRP"),("C21","katman:ACOT"),("C22","iddia:929"),("C23","iddia:929"),
             ("C24","mek:POMC-AgRP"),("C25","mek:inflamasyon"),("C26","iddia:2263"),("C27","mek:leptin"),
             ("C28","katman:GLS"),("C29","katman:TFE3"),("C30","mek:POMC-AgRP"),("C31","katman:ACOT"),
             ("C32","iddia:2707"),("C33","katman:TMAO"),("C34","mek:POMC-AgRP"),("C35","mek:hipotalamus"),
             ("C36","mek:fruktoz"),("C37","mek:inflamasyon"),("C38","iddia:1943"),("C39","mek:POMC-AgRP")]
    for c, tgt in prior:
        et = "REGISTERED_NO_RESULTS" if c == "C14" else "COMMUNITY_LINK"
        edges.append(dict(source=f"topluluk:{c}", target=tgt, edge_type=et))
    adj = defaultdict(set)
    for e in edges:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))
    with (C / "VA69-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["triad_evidence_found", 1])
        w.writerow(["triad_claim", "iddia:2091 / PMID 25941364"])
        w.writerow(["matrix_v6_triad_cell", "FILLED — same-protocol human measurement"])
        w.writerow(["map_nodes", len(adj)]); w.writerow(["map_edges", len(edges)])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("TRIAD EVIDENCE FOUND: PMID 25941364 (iddia 2091)")
    print("matrix v6 triad cell: FILLED")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
