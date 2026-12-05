"""VA390 — 7. KURAL 223. UYGULAMA: mek:AMPK (67 kenar, 43 kaynak).
  Denetim SIFIRDAN; 43-kaynak katmaninda AMPK (alfabetik ilk; son
  hedef VA365'te 39→42 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42417559 2026 (J Cachexia Sarcopenia Muscle) — AKT2 adipozda
             gerekli AMA iskelet kasında GLUT4/glukoz alımı için
             GEREKSİZ; AKT yokluğunda AMPK devreye girdi ->
             MEASUREMENT_ABSENT + PARTIAL (KARŞI-YÖN).
    42944621 2026 (Phytother Res) — Magnoflorin HFFD MASH: AMPKα
             lipofajiyi artırdı; AMPKα susturması faydayı ENGELLEDİ
             -> ANIMAL + PARTIAL (KARŞI-YÖN) + DNL/fruktoz.
    42504684 2026 (Food Funct) — Rosa roxburghii polisakkariti
             AMPK/autofaji ile MASLD'yi düzeltti, DNL azaldı ->
             ANIMAL + PARTIAL + DNL/fruktoz.

  -> farkli kaynak 43 -> 46; 14 kenar. K13 on-kayit: scratch/k13-va390.md.
  NOT: K5 aleyhte arama 42417559 (AKT kas için gerekli değil, AMPK
       telafi etti), 42944621 (AMPKα susturma faydayı bozdu), 42504684
       (AMPK otofaji yolu) ve 43032636'yı (metformin HK1 yolu) getirdi;
       43103266/42653692/43024104/42954343/42555357 zaten grafikte,
       derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+AMPK+fruktoz+iştah/leptin beslisi acik;
       fare kas/karaciğer; merkezi fruktoz ölçümü yok (K12e korundu).
  Dedup uygulanir. Matris v326. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42417559", "mek:AMPK", "EVIDENCE_LINK"),
    ("PMID:42417559", "mek:AMPK", "ANIMAL_MECHANISM"),
    ("PMID:42417559", "mek:AMPK", "MEASUREMENT_ABSENT"),
    ("PMID:42417559", "mek:AMPK", "PARTIAL_MEASUREMENT"),
    ("PMID:42944621", "mek:AMPK", "EVIDENCE_LINK"),
    ("PMID:42944621", "mek:AMPK", "ANIMAL_MECHANISM"),
    ("PMID:42944621", "mek:AMPK", "PARTIAL_MEASUREMENT"),
    ("PMID:42944621", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:42944621", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:42504684", "mek:AMPK", "EVIDENCE_LINK"),
    ("PMID:42504684", "mek:AMPK", "ANIMAL_MECHANISM"),
    ("PMID:42504684", "mek:AMPK", "PARTIAL_MEASUREMENT"),
    ("PMID:42504684", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:42504684", "mek:fruktoz", "EVIDENCE_LINK"),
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
    with ((C / "VA389-kanonik-v314.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:AMPK")

    with (C / "VA390-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42417559", "MOUSE tissue-specific AKT isoform deletions with in-vivo insulin signalling and glucose uptake 2026 (Journal of Cachexia, Sarcopenia and Muscle)",
                    "adipose AKT2 loss markedly reduced insulin-stimulated glucose uptake, whereas skeletal-muscle AKT1/AKT2 deletion left uptake preserved; skeletal muscle, but not adipose tissue, engaged AMPK in the absence of AKT to maintain glucose uptake, challenging the assumption that AKT is universally required",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT (AKT dispensable in muscle) + PARTIAL (counter-direction: AMPK compensation)"])
        w.writerow(["42944621", "MOUSE high-fat/high-fructose MASH with magnoflorine and AMPKalpha silencing in vivo and in HepG2 cells 2026 (Phytotherapy Research)",
                    "magnoflorine reduced steatosis, inflammation and fibrosis via AMPKalpha-driven lipophagy and beta-oxidation; AMPKalpha silencing in cells and liver abolished the lipophagy stimulation and MASH improvement",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: silencing blocked benefit) + DNL/fructose bridges"])
        w.writerow(["42504684", "MOUSE high-fat/high-fructose MASLD with Rosa roxburghii polysaccharide 2026 (Food & Function)",
                    "eight weeks of polysaccharide reduced body-weight gain, hepatic steatosis and injury, improved glucose tolerance and dyslipidaemia, upregulated AMPK/autophagy genes with restored autophagic flux, enhanced fatty-acid oxidation and reduced de-novo lipogenesis and cholesterol synthesis",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: catabolic reprogramming) + DNL/fructose bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA390")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:AMPK")
    genuinely_new = after - before

    with (C / "VA390-kanonik-v315.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA389-matris-v325.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 223: AMPK 43 -> 46 sources; skeletal muscle preserves insulin-stimulated glucose uptake without AKT by engaging AMPK, and two botanical interventions improve fructose-fed fatty liver through AMPK-dependent lipophagy and catabolic reprogramming — VA390")
    with (C / "VA390-matris-v326.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA390-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 223)"])
        w.writerow(["target", "mek:AMPK"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "42417559 muscle glucose uptake persists without AKT via AMPK; 42944621 and 42504684 interventions activate AMPK to improve fructose-fed liver disease"])
        w.writerow(["null_result", "42417559 AKT2/AKT1 deletion dispensable for skeletal-muscle glucose uptake; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "42944621 and 42504684 -> DNL/fructose via high-fat/high-fructose models"])
        w.writerow(["already_in_graph", "43103266, 42653692, 43024104, 42954343, 42555357, 42810392 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse tissue-specific knockouts and liver models; no hypothalamic AMPK + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"AMPK sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
