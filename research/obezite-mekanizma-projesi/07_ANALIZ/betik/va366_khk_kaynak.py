"""VA366 — 7. KURAL 199. UYGULAMA: mek:KHK (73 kenar, 39 kaynak).
  Denetim SIFIRDAN; 39-kaynak katmaninda KHK (alfabetik ilk; son
  hedef VA348'de 36→39 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    39633044 2024 (Nature) — Fruktoz tümör büyümesini KHK-C'li
             hepatositlerden salinan LPC'lerle ARTIRDI; kanser
             hücreleri KHK-C ifade etmedi, inhibitörün doğrudan
             etkisi YOK -> MEASUREMENT_ABSENT + KARŞI-YÖN + DNL.
    41138206 2025 (Am J Physiol GI Liver Physiol) — KHK-IRE1α/XBP1
             adaptif ekseni; Khk knockdown proteotoksik stres ve
             PERK-CHOP apoptozuna kaydırdı -> KARŞI-YÖN (KHK koruyucu)
             + insan MASLD biyopsisi + fruktoz kopru.
    32694791 2020 (Nat Metab) — Bağırsak KHK-C silinmesi fruktozun
             karaciğere geçişini artırıp steatozu DUYARLILAŞTIRDI;
             aşırı ifade korudu -> KARŞI-YÖN + fruktoz/DNL/bağırsak.

  -> farkli kaynak 39 -> 42; 13 kenar. K13 on-kayit: scratch/k13-va366.md.
  NOT: K5 aleyhte arama 39633044 (kanser hücresinde doğrudan etki yok),
       41138206 (Khk kaybı ER stresini bozdu), 32694791 (KO koruyucu
       etkiyi kaybetti) ve 41276502'yi getirdi; 43019150/41555787/
       42336330/41214144/42664326/36822479/37230214 zaten grafikte,
       derlemeler/önbaskılar birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+KHK+fruktoz+iştah/leptin beslisi acik;
       fare/insan karaciğer ve tümör modelleri; merkezi ölçüm yok
       (K12e korundu).
  Dedup uygulanir. Matris v302. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:39633044", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:39633044", "mek:KHK", "MEASUREMENT_ABSENT"),
    ("PMID:39633044", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:39633044", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:41138206", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:41138206", "mek:KHK", "ANIMAL_MECHANISM"),
    ("PMID:41138206", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:41138206", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:32694791", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:32694791", "mek:KHK", "ANIMAL_MECHANISM"),
    ("PMID:32694791", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:32694791", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:32694791", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:32694791", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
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
    with ((C / "VA365-kanonik-v290.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:KHK")

    with (C / "VA366-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["39633044", "MOUSE melanoma/breast/cervical tumour models with hepatocyte KHK-C and KHK inhibition 2024 (Nature)",
                    "fructose enhanced tumour growth without weight gain or insulin resistance; cancer cells lacked KHK-C and could not use fructose readily, whereas hepatocytes expressing KHK-C released lysophosphatidylcholines that fed tumour membrane synthesis; pharmacological KHK inhibition had no direct effect on cancer cells but lowered circulating LPCs and prevented fructose-driven tumour growth",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no direct cancer-cell effect) + PARTIAL (cell non-autonomous mechanism) + DNL bridge"])
        w.writerow(["41138206", "MOUSE/human HepG2, primary hepatocytes, GAN-diet mice and human MASLD biopsies, KHK knockdown 2025 (American Journal of Physiology-Gastrointestinal and Liver Physiology)",
                    "steatogenic conditions induced KHK alongside IRE1alpha-XBP1 adaptive signalling across cells, mice and patient biopsies; Khk knockdown or deficiency disrupted the adaptation, accumulating misfolded and ubiquitinated proteins and shifting toward PERK-CHOP apoptosis, so complete KHK loss destabilised ER proteostasis",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: KHK protective) + fructose bridge"])
        w.writerow(["32694791", "MOUSE intestine-specific KHK-C deletion and overexpression with fructose dosing 2020 (Nature Metabolism)",
                    "intestinal KHK-C deletion increased fructose transit to liver and gut microbiota and sensitised mice to hyperlipidaemia and hepatic steatosis, while intestinal overexpression increased clearance and reduced lipogenesis; the same fructose dose was more lipogenic when drunk quickly than spread over 45 minutes",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: intestinal KHK protective) + fructose/DNL/gut-brain bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA366")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:KHK")
    genuinely_new = after - before

    with (C / "VA366-kanonik-v291.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA365-matris-v301.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 199: KHK 39 -> 42 sources; hepatocyte KHK-C supplies tumour lipids without cancer-cell fructolysis, KHK loss destabilises hepatocyte ER proteostasis, and intestinal KHK-C protects the liver from fructose spillover — VA366")
    with (C / "VA366-matris-v302.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA366-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 199)"])
        w.writerow(["target", "mek:KHK"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "41138206 KHK knockdown shifts hepatocytes toward PERK-CHOP apoptosis; 32694791 intestinal KHK-C deletion worsens hepatic steatosis; KHK is protective in these compartments"])
        w.writerow(["null_result", "39633044 KHK inhibition had no direct effect on cancer cells lacking KHK-C; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "39633044 -> DNL via hepatocyte lipid transfer; 41138206 -> fructose; 32694791 -> fructose/DNL/gut-brain"])
        w.writerow(["already_in_graph", "43019150, 41555787, 42336330, 41214144, 42664326, 36822479, 37230214 present; preprints and reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse tumour/liver models plus human MASLD biopsies; no hypothalamic KHK + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"KHK sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
