"""VA375 — 7. KURAL 208. UYGULAMA: mek:hipotalamik_gliosis (82 kenar, 40 kaynak).
  Denetim SIFIRDAN; 40-kaynak katmaninda hipotalamik_gliosis (alfabetik
  ilk; son hedef VA357'te 37→40 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    37814324 2023 (Acta Neuropathol Commun) — İnsan otopsi, obezite:
             ME/Arc'da CD8+ T hücreleri obezlerin sadece %40'unda
             arttı, diğer çekirdeklerde ARTmadı; caspase-3/PAR yüksek
             -> EVIDENCE + MEASUREMENT_ABSENT + hipotalamus/iltihap/
             POMC/CVO.
    36299984 2022 (Front Nutr) — HFD fare MBH: siyah soya polifenolü
             mikroglia birikimi ve proinflamatuar sitokinleri AZALTTI,
             beslenme ritmini düzeltti -> ANIMAL + PARTIAL (KARŞI-YÖN)
             + iştah/mikroglia/hipotalamus.
    40553808 2025 (Physiol Behav) — Sıçan, glial endozepin DBI/ODN:
             dişi ODN'a daha duyarlı AMA açlıkta yanıt HER İKİ CİNSİYETTE
             körelndi -> MEASUREMENT_ABSENT + PARTIAL + iştah/hipotalamus.

  -> farkli kaynak 40 -> 43; 19 kenar. K13 on-kayit: scratch/k13-va375.md.
  NOT: K5 aleyhte arama 37814324 (CD8 yalnızca %40, diğer çekirdeklerde
       yok), 40553808 (açlıkta ODN yanıtı köreldi), 36299984 (polifenol
       mikrogliayı azalttı) ve 41652508'i (hipokampal gliosis, kapsam
       dışı) getirdi; 42997298/40603647/40240914/42392258/42805954/
       42440439 zaten grafikte, derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+hipotalamik_gliosis+fruktoz+iştah/leptin
       beslisi acik; insan otopsi + fare/sıçan; fruktoz aynı protokolde
       yok (K12e korundu).
  Dedup uygulanir. Matris v311. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:37814324", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:37814324", "mek:hipotalamik_gliosis", "MEASUREMENT_ABSENT"),
    ("PMID:37814324", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:37814324", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:37814324", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:37814324", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:37814324", "mek:CVO", "EVIDENCE_LINK"),
    ("PMID:36299984", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:36299984", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
    ("PMID:36299984", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:36299984", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:36299984", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:36299984", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:40553808", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:40553808", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
    ("PMID:40553808", "mek:hipotalamik_gliosis", "MEASUREMENT_ABSENT"),
    ("PMID:40553808", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:40553808", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:40553808", "mek:hipotalamus", "EVIDENCE_LINK"),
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
    with ((C / "VA374-kanonik-v299.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:hipotalamik_gliosis")

    with (C / "VA375-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["37814324", "HUMAN post-mortem brains of obese and non-obese people plus AAV-induced CD8 infiltrates in mice 2023 (Acta Neuropathologica Communications)",
                    "CD8-positive cytotoxic T cells were increased in hypothalamic median eminence/arcuate nucleus and bed nucleus of the stria terminalis in about 40% of obese people but not in other hypothalamic nuclei or brain regions, with elevated caspase-3 and poly-ADP-ribose in ME/Arc; stereotactic AAV injection reproduced infiltrates and rapid weight gain in mice",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (region-specific, 40% subset) + PARTIAL + hypothalamus/inflammation/POMC/circumventricular bridges"])
        w.writerow(["36299984", "MOUSE high-fat-diet obese mice given black-soybean seed-coat polyphenols or cyanidin-3-O-glucoside 2022 (Frontiers in Nutrition)",
                    "the polyphenol preparation reduced activated microglia accumulation and pro-inflammatory cytokine expression in the hypothalamic arcuate nucleus and restored the diurnal feeding rhythm toward standard-diet levels, thereby ameliorating diet-induced obesity",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: intervention resolved gliosis) + appetite/microglia/hypothalamus bridges"])
        w.writerow(["40553808", "RAT male and female, central endozepine DBI/ODN signalling and appetite 2025 (Physiology & Behavior)",
                    "females were more sensitive to the anorexic effect of octadecaneuropeptide on chow and high-fat diet and had higher DBI immunostaining around the third ventricle and dorsal vagal complex, but fasting dramatically blunted the hypophagic response in both sexes and diets",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT (fasting blunted response) + PARTIAL (sex-specific tone) + appetite/hypothalamus bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA375")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:hipotalamik_gliosis")
    genuinely_new = after - before

    with (C / "VA375-kanonik-v300.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA374-matris-v310.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 208: hypothalamic gliosis 40 -> 43 sources; cytotoxic CD8 infiltrates mark only a subset of human obesity in median eminence/arcuate nucleus, a polyphenol intervention clears arcuate microgliosis and restores feeding rhythm, and fasting blunts glial endozepine anorexia across sexes — VA375")
    with (C / "VA375-matris-v311.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA375-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 208)"])
        w.writerow(["target", "mek:hipotalamik_gliosis"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "36299984 polyphenol intervention reduced arcuate microgliosis and restored feeding rhythm rather than causing it"])
        w.writerow(["null_result", "37814324 CD8 infiltrates were region-specific and present in only about 40% of obese people; 40553808 fasting blunted ODN anorexia in both sexes; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "37814324 -> hypothalamus/inflammation/POMC/circumventricular; 36299984 -> appetite/microglia/hypothalamus; 40553808 -> appetite/hypothalamus"])
        w.writerow(["scope_note", "41652508 measured hippocampal rather than hypothalamic gliosis and was excluded; preprints without PMID excluded"])
        w.writerow(["already_in_graph", "42997298, 40603647, 40240914, 42392258, 42805954, 42440439 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human post-mortem cohort plus mouse and rat models; no hypothalamic gliosis + fructose + appetite/leptin in one record"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"hipotalamik_gliosis sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
