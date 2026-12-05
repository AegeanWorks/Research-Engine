"""VA365 — 7. KURAL 198. UYGULAMA: mek:AMPK (57 kenar, 39 kaynak).
  Denetim SIFIRDAN; 39-kaynak katmaninda AMPK (alfabetik ilk; son
  hedef VA347'de 36→39 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42760849 2026 (Gut Microbes) — L. acidophilus, Western/fruktoz-
             palmitat-kolesterol/HFD/ob-ob modelleri: steatoz ve
             iltihap azaldi, AMPK ile ILIŞKILI sinyal değişti ->
             EVIDENCE + ANIMAL + PARTIAL + bağırsak/fruktoz/iltihap.
    42653692 2026 (Pharmaceuticals) — SSF, HFD + yüksek fruktoz/
             glukoz MASLD: AMPK/ACC fosforilasyonu geri döndü,
             AMPK veya SIRT1 inhibitörleri etkiyi KISMEN geri aldı
             -> ANIMAL + PARTIAL + fruktoz/DNL kopru.
    43081299 2026 (Pathophysiology) — HFD + kalori kisitlamasi,
             Compound C ile AMPK inhibisyonu: CR bazı CBC değişimlerini
             geri çevirdi AMA AMPK inhibisyonu nötrofil ve iltihap
             indekslerini ARTIRDI -> KARŞI-YÖN + PARTIAL + iltihap.

  -> farkli kaynak 39 -> 42; 15 kenar. K13 on-kayit: scratch/k13-va365.md.
  NOT: K5 aleyhte arama 43081299 (AMPK inhibisyonu CR faydasini bozdu),
       42653692 (inhibitörler etkiyi kısmen geri aldı), 38902324
       (dorsomorphin AMPK inhibisyonu follikülleri aktifleştirdi) ve
       43032636'i (metforminin HK1 yolu, AMPK'ya bağlı değil) getirdi;
       43103266/41922933/43024104/42555357/42810392 zaten grafikte,
       derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+AMPK+fruktoz+iştah/leptin beslisi acik;
       fare/sıçan karaciğer/damar/kabin modelleri; merkezi ölçüm yok
       (K12e korundu).
  Dedup uygulanir. Matris v301. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42760849", "mek:AMPK", "EVIDENCE_LINK"),
    ("PMID:42760849", "mek:AMPK", "ANIMAL_MECHANISM"),
    ("PMID:42760849", "mek:AMPK", "PARTIAL_MEASUREMENT"),
    ("PMID:42760849", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
    ("PMID:42760849", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:42760849", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:42653692", "mek:AMPK", "EVIDENCE_LINK"),
    ("PMID:42653692", "mek:AMPK", "ANIMAL_MECHANISM"),
    ("PMID:42653692", "mek:AMPK", "PARTIAL_MEASUREMENT"),
    ("PMID:42653692", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:42653692", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:43081299", "mek:AMPK", "EVIDENCE_LINK"),
    ("PMID:43081299", "mek:AMPK", "ANIMAL_MECHANISM"),
    ("PMID:43081299", "mek:AMPK", "PARTIAL_MEASUREMENT"),
    ("PMID:43081299", "mek:inflamasyon", "EVIDENCE_LINK"),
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
    with ((C / "VA364-kanonik-v289.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:AMPK")

    with (C / "VA365-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42760849", "MOUSE/human cohort Lactobacillus acidophilus across Western, fructose-palmitate-cholesterol, high-fat and ob/ob models 2026 (Gut Microbes)",
                    "supplementation attenuated hepatic steatosis and inflammatory injury in several models and improved glucose tolerance in ob/ob mice, accompanied by reduced pro-inflammatory cytokines, changes in AMPK-associated signalling and lower lipogenic/gluconeogenic gene expression; human cohort analysis showed context-dependent microbial patterns",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (AMPK-associated, not direct causal) + gut-brain/fructose/inflammation bridges"])
        w.writerow(["42653692", "MOUSE high-fat diet plus high-fructose/glucose water MASLD model with Sanzi Sijun Formula and AML12 hepatocytes 2026 (Pharmaceuticals)",
                    "the formula reduced body and liver weight, lipids, transaminases and inflammatory cytokines and restored AMPK/ACC phosphorylation and SIRT1 expression; AMPK or SIRT1 inhibitors only partially abrogated the lipid-lowering and ROS-reducing effects in palmitate-treated hepatocytes",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL_MEASUREMENT (incomplete reversal) + fructose/DNL bridges"])
        w.writerow(["43081299", "RAT high-fat diet with calorie restriction and AMPK inhibition by Compound C 2026 (Pathophysiology)",
                    "HFD altered leukocyte, erythrocyte and platelet indices; calorie restriction reversed only some changes, whereas AMPK inhibition during restriction decreased lymphocytes, increased neutrophils and elevated derived inflammatory indices",
                    "yes - ANIMAL_MECHANISM + PARTIAL_MEASUREMENT (counter-direction: AMPK inhibition worsened inflammatory profile) + inflammation bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA365")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:AMPK")
    genuinely_new = after - before

    with (C / "VA365-kanonik-v290.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA364-matris-v300.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 198: AMPK 39 -> 42 sources; a probiotic improves steatosis with AMPK-associated signalling across fructose and ob/ob models, a herbal formula restores AMPK/ACC phosphorylation with only partial inhibitor reversal, and AMPK inhibition during calorie restriction worsens inflammatory indices — VA365")
    with (C / "VA365-matris-v301.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA365-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 198)"])
        w.writerow(["target", "mek:AMPK"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "43081299 AMPK inhibition during calorie restriction increased neutrophils and inflammatory indices; 38902324 dorsomorphin inhibition activated ovarian follicles (K5)"])
        w.writerow(["null_result", "43081299 calorie restriction reversed only some hematological changes; 42653692 AMPK/SIRT1 inhibitors only partially abrogated effects; PARTIAL_MEASUREMENT"])
        w.writerow(["bridges", "42760849 -> gut-brain/fructose/inflammation; 42653692 -> fructose/DNL; 43081299 -> inflammation"])
        w.writerow(["already_in_graph", "43103266, 41922933, 43024104, 42555357, 42810392 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse/rat liver and blood models plus a human microbial cohort; no hypothalamic AMPK + fructose + appetite/leptin measurement"])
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
