"""VA308 — 7. KURAL 141. UYGULAMA: mek:NG2_glia (44 kenar, 29 kaynak).
  Denetim SIFIRDAN; 29-kaynak katmaninda NG2_glia (son hedef VA289'da 26→29).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    41508773 2026 (Glia) — Kuprizone sonrasi Csf1r inhibitoru ile mikroglia
             tüketimi KORTIKAL OLIGODENDROSIT YOĞUNLUĞUNU ARTIRDI;
             reaktif mikroglia OPC farklilasmasini gecici olarak baskiliyor
             -> EVIDENCE + PARTIAL + mikroglia koprusu (KARSI-YON).
    42939313 2026 (Brain Sci) — Siponimod naive farelerde periferik T
             hucre yeniden dagilimi yaratti, CNS'ye girdi AMA oligodendro-
             sit/OPC/mikroglia yoğunlugu ve davranis DEGISMEDI
             -> EVIDENCE + MEASUREMENT_ABSENT + mikroglia/hipokampus.
    42836739 2026 (J Pineal Res) — PWMI fare: melatonin OPC prolif/
             farklilasmayi artirdi, serebral oksijenasyon/KAN AKIMINI
             artirdi, AKT/GSK-3b/b-catenin ile nörokoruma
             -> ANIMAL + PARTIAL + CBF/hipokampus koprusti.

  -> farkli kaynak 29 -> 32; 12 kenar. K13 on-kayit: scratch/k13-va308.md.
  NOT: K5 aleyhte arama 41508773 (mikroglia tüketimi faydali), 42939313
       (glial etki yok) ve 42836739'u (koruyucu) getirdi; 42742406/
       41801572/41957643/42782771/41331284 zaten grafikte, cok sayida
       derleme birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+NG2+fruktoz+iştah/leptin beslisi acik;
       fare/sican MS/PWMI kompartmanlari, merkezi fruktoz yok (K12e).
  Dedup uygulanir. Matris v244. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41508773", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:41508773", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:41508773", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:42939313", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:42939313", "mek:NG2_glia", "MEASUREMENT_ABSENT"),
    ("PMID:42939313", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:42939313", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:42939313", "mek:hipokampus", "EVIDENCE_LINK"),
    ("PMID:42836739", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:42836739", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:42836739", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:42836739", "mek:hipokampus", "EVIDENCE_LINK"),
]


def sources_of(rows, node):
    out = set()
    for e in rows:
        if e['target'] == node and SRC_RE.match(e['source']):
            out.add(e['source'])
        elif e['source'] == node and SRC_RE.match(e['target']):
            out.add(e['target'])
    return out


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
    with ((C / "VA307-kanonik-v232.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:NG2_glia")

    with (C / "VA308-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41508773", "MOUSE cuprizone cortical demyelination, Csf1r inhibitor 2026 (Glia)",
                    "deep cortical microglia adopted a reactive state and transiently reduced differentiating oligodendrocytes; depleting microglia during recovery restored baseline ASPA+ oligodendrocyte density and increased BCAS1+ differentiating cells",
                    "yes - EVIDENCE + PARTIAL (counter-direction) + microglia bridge"])
        w.writerow(["42939313", "MOUSE naive siponimod 19 days 2026 (Brain Sci)",
                    "siponimod induced peripheral T-cell redistribution and penetrated the CNS with hippocampal levels above plasma, yet did not alter oligodendrocyte-lineage density, proliferation, microglial density/morphology or behaviour",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no glial or behavioural effect) + microglia/hippocampus bridges"])
        w.writerow(["42836739", "RAT preterm white-matter injury, melatonin 2026 (J Pineal Res)",
                    "melatonin increased cerebral oxygenation and blood flow, promoted OPC proliferation and differentiation via AKT/GSK-3beta/beta-catenin, and alleviated cognitive and motor impairments",
                    "yes - ANIMAL + PARTIAL (protective) + CBF/hippocampus bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA308")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:NG2_glia")
    genuinely_new = after - before

    with (C / "VA308-kanonik-v233.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA307-matris-v243.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 141: NG2-glia 29 -> 32 sources; transiently reactive microglia impair cortical oligodendrocyte differentiation, siponimod changes peripheral immunity without engaging glia, and melatonin couples perfusion to oligodendrogenesis after white-matter injury — VA308")
    with (C / "VA308-matris-v244.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA308-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 141)"])
        w.writerow(["target", "mek:NG2_glia"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_results", "42939313 CNS-penetrant siponimod produced no glial or behavioural change; MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "41508773 microglia depletion increased cortical oligodendrocyte density, so reactive microglia transiently impair differentiation"])
        w.writerow(["bridges", "41508773 and 42939313 -> microglia; 42836739 -> CBF and hippocampus"])
        w.writerow(["already_in_graph", "42742406, 41801572, 41957643, 42782771, 41331284 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse/rat demyelination models; no human hypothalamic NG2 + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"NG2-glia sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
