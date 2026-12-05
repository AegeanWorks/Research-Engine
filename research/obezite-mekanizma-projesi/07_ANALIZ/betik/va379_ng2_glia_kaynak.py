"""VA379 — 7. KURAL 212. UYGULAMA: mek:NG2_glia (79 kenar, 41 kaynak).
  Denetim SIFIRDAN; 41-kaynak katmaninda NG2_glia (alfabetik ilk;
  son hedef VA362'de 38→41 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    41496652 2026 (Glia) — Oligodendroglia eksogen miyelini içine aldı,
             OPC proliferasyonu/soy ilerlemesi ARTTI, kolesterol/yağ
             asidi sentezi ve lipid damlacıkları -> KARŞI-YÖN +
             DNL/mikroglia.
    42329180 2026 (CNS Neurosci Ther) — GDF11 OPC farklılaşmasını
             artırdı AMA proliferasyonu ETKİLEMEDİ ve aktif demiyelinasyonu
             ENGELLEMEDİ; remiyelinasyonu hızlandırdı ->
             MEASUREMENT_ABSENT + PARTIAL + iltihap.
    42426932 2026 (Acta Neuropathol Commun) — CSF1R inhibisyonu
             mikrogliayı azalttı AMA lezyon iyileşmesini ETKİLEMEDİ;
             pre-OPC popülasyonları değişti -> MEASUREMENT_ABSENT +
             mikroglia.

  -> farkli kaynak 41 -> 44; 14 kenar. K13 on-kayit: scratch/k13-va379.md.
  NOT: K5 aleyhte arama 41496652 (miyelin inhibits yerine destekliyor),
       42329180 (proliferasyon/demiyelinasyon null'ları), 42426932
       (mikrogliaya rağmen iyileşme yok) ve 42930359'i (BCL11A yaşlı
       OPC) getirdi; 41957643/42936164/39325695/40774956/42522778/
       42493540 zaten grafikte, derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+NG2_glia+fruktoz+iştah/leptin beslisi acik;
       fare/zebrafish/myelin modelleri; merkezi fruktoz ölçümü yok
       (K12e korundu).
  Dedup uygulanir. Matris v315. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41496652", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:41496652", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:41496652", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:41496652", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:41496652", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:42329180", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:42329180", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:42329180", "mek:NG2_glia", "MEASUREMENT_ABSENT"),
    ("PMID:42329180", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:42329180", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:42426932", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:42426932", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:42426932", "mek:NG2_glia", "MEASUREMENT_ABSENT"),
    ("PMID:42426932", "mek:mikroglia", "EVIDENCE_LINK"),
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
    with ((C / "VA378-kanonik-v303.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:NG2_glia")

    with (C / "VA379-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41496652", "MOUSE and zebrafish, exogenous myelin internalisation by oligodendroglia 2026 (Glia)",
                    "oligodendrocytes internalised exogenous myelin in vitro and in vivo, increasing OPC proliferation and lineage progression without changing the OPC-to-mature ratio; myelin debris suppressed immune pathways, induced de novo cholesterol and fatty-acid biosynthesis and lipid droplets, challenging the view that myelin debris inhibits OPC proliferation",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: myelin trophic rather than inhibitory) + DNL/microglia bridges"])
        w.writerow(["42329180", "MOUSE OPC cultures, neonatal myelination, cuprizone and EAE models with systemic GDF11 2026 (CNS Neuroscience & Therapeutics)",
                    "GDF11 directly promoted OPC differentiation and maturation without affecting proliferation, enhanced developmental myelination and accelerated remyelination and functional recovery, but did not prevent active demyelination; remyelination was accompanied by reduced neuroinflammation",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT (no proliferation or active-demyelination effect) + PARTIAL + inflammation bridge"])
        w.writerow(["42426932", "MOUSE PLP1c-antibody demyelination model with CSF1R inhibition 2026 (Acta Neuropathologica Communications)",
                    "complement-dependent lesions resolved over four weeks; CSF1R inhibition significantly reduced total microglia yet microglia/macrophage density stayed high in recovering lesions and gross lesion recovery was unaffected, while premyelinating oligodendrocyte populations were altered",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT (no change in gross recovery despite microglia depletion) + microglia bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA379")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:NG2_glia")
    genuinely_new = after - before

    with (C / "VA379-kanonik-v304.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA378-matris-v314.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 212: NG2 glia 41 -> 44 sources; myelin debris supports oligodendroglial self-renewal with lipid biosynthesis, circulating GDF11 drives differentiation without changing proliferation or active demyelination, and microglia depletion leaves gross lesion repair unchanged — VA379")
    with (C / "VA379-matris-v315.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA379-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 212)"])
        w.writerow(["target", "mek:NG2_glia"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "41496652 myelin debris promotes rather than inhibits OPC lineage progression with de novo lipid biosynthesis"])
        w.writerow(["null_result", "42329180 no effect on OPC proliferation or active demyelination; 42426932 microglia depletion did not change gross lesion recovery; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "41496652 -> DNL/microglia; 42329180 -> inflammation; 42426932 -> microglia"])
        w.writerow(["already_in_graph", "41957643, 42936164, 39325695, 40774956, 42522778, 42493540 present; reviews and preprints excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse and zebrafish myelin models; no hypothalamic NG2 + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"NG2_glia sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
