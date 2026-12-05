"""VA380 — 7. KURAL 213. UYGULAMA: mek:PET_beyin_metabolizma (69 kenar, 41 kaynak).
  Denetim SIFIRDAN; 41-kaynak katmaninda PET_beyin_metabolizma
  (alfabetik ilk; son hedef VA356'da 37→40, VA377'de 44'e çıktı).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    43088369 2026 (Brain Sci) — 150 karotis plak + 150 kontrol,
             FDG PET/MRI: bölgesel farklar Bonferroni'yi GEÇMEDİ ->
             EVIDENCE + MEASUREMENT_ABSENT + PARTIAL.
    42855800 2026 (Physiol Rep) — 12 AN + 13 kontrol kadın, hiper-
             insulinemik FDG PET: tüm vücut IS değişmedi, duodenum
             yüksek, GH-beyin ilişkileri AN'da YOK -> MEASUREMENT_
             ABSENT + iştah.
    42667097 2026 (Neuroimage Rep) — 84 karotis stenoz hastası,
             FDG PET: sayısal hipometabolizma ISTATİSTİK ANLAMLI
             DEĞİL -> MEASUREMENT_ABSENT + CBF.

  -> farkli kaynak 41 -> 44; 11 kenar. K13 on-kayit: scratch/k13-va380.md.
  NOT: K5 aleyhte arama 43088369 (Bonferroni sonrası fark yok),
       42855800 (GH-beyin ilişkisi yok), 42667097 (anlamlı olmayan
       hipometabolizma) ve 42780300'ü (PD, düzeltme sonrası korelasyon
       yok) getirdi; 42945313/42395251/41908279/42889396/42757935/
       43076930/42951206 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+PET_beyin_metabolizma+fruktoz+iştah/leptin
       beslisi acik; insan FDG-PET kohortlari; merkezi fruktoz ölçümü
       yok (K12e korundu).
  Dedup uygulanir. Matris v316. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:43088369", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:43088369", "mek:PET_beyin_metabolizma", "MEASUREMENT_ABSENT"),
    ("PMID:43088369", "mek:PET_beyin_metabolizma", "PARTIAL_MEASUREMENT"),
    ("PMID:42855800", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:42855800", "mek:PET_beyin_metabolizma", "MEASUREMENT_ABSENT"),
    ("PMID:42855800", "mek:PET_beyin_metabolizma", "PARTIAL_MEASUREMENT"),
    ("PMID:42855800", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:42667097", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:42667097", "mek:PET_beyin_metabolizma", "MEASUREMENT_ABSENT"),
    ("PMID:42667097", "mek:PET_beyin_metabolizma", "PARTIAL_MEASUREMENT"),
    ("PMID:42667097", "mek:CBF", "EVIDENCE_LINK"),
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
    with ((C / "VA379-kanonik-v304.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:PET_beyin_metabolizma")

    with (C / "VA380-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["43088369", "HUMAN 150 adults with carotid plaques and 150 controls, 18F-FDG PET/MRI 2026 (Brain Sciences)",
                    "regional metabolism differences were small and none survived Bonferroni correction; exploratory higher metabolism in right superior parietal and left superior occipital regions and an uncorrected inverse serum-ApoE association with right temporal-pole metabolism were reported",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no corrected regional difference) + PARTIAL (exploratory findings)"])
        w.writerow(["42855800", "HUMAN 12 women with recent anorexia nervosa and 13 healthy lean controls, hyperinsulinaemic 18F-FDG PET 2026 (Physiological Reports)",
                    "whole-body insulin sensitivity was not altered; glucose uptake under hyperinsulinemia was higher only in the duodenum, and growth-hormone correlations with skeletal-muscle, liver and brain insulin sensitivity present in controls were absent in anorexia nervosa",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no whole-body change and no GH-brain association) + PARTIAL + appetite bridge"])
        w.writerow(["42667097", "HUMAN 84 patients with extracranial carotid stenosis and brain 18F-FDG PET 2026 (NeuroImage: Reports)",
                    "increasing stenosis severity was associated with numerically lower ipsilateral anterior-circulation metabolism and higher odds of sensorimotor hypometabolism, but the results did not reach statistical significance and posterior-circulation associations were attenuated",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (not statistically significant) + PARTIAL + CBF bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA380")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:PET_beyin_metabolizma")
    genuinely_new = after - before

    with (C / "VA380-kanonik-v305.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA379-matris-v315.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 213: brain PET metabolism 41 -> 44 sources; carotid plaques show no multiplicity-corrected FDG regional difference, anorexia nervosa shows unchanged whole-body insulin sensitivity with absent GH-brain coupling, and carotid stenosis shows only nonsignificant numerical hypometabolism — VA380")
    with (C / "VA380-matris-v316.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA380-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 213)"])
        w.writerow(["target", "mek:PET_beyin_metabolizma"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "43088369 no Bonferroni-corrected regional metabolic difference; 42855800 whole-body insulin sensitivity unchanged and GH-brain associations absent; 42667097 hypometabolism not significant; MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "42855800 duodenal glucose uptake was higher in anorexia nervosa while other tissues were comparable; exploratory parietal/occipital metabolism was higher with carotid plaques"])
        w.writerow(["bridges", "42855800 -> appetite; 42667097 -> CBF"])
        w.writerow(["already_in_graph", "42945313, 42395251, 41908279, 42889396, 42757935, 43076930, 42951206 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human FDG-PET cohorts; no hypothalamic PET + fructose + appetite/leptin measurement in one record"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"PET_beyin_metabolizma sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
