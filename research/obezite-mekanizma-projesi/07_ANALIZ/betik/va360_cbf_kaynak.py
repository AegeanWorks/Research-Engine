"""VA360 — 7. KURAL 193. UYGULAMA: mek:CBF (66 kenar, 38 kaynak).
  Denetim SIFIRDAN; 38-kaynak katmaninda CBF (alfabetik ilk; son
  hedef VA342'de 35→38 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    40388716 2025 (J Alzheimers Dis) — 29 yasli yetiskin, 100 mL agir
             krema sonrasi global CBF %7.1 AZALDI (1-3 sa), hipokampus/
             arka singulat/temporal ROI'lerde de; APOE4 + yüksek BP
             surukledi -> EVIDENCE + PARTIAL (KARŞI-YÖN) + hipokampus.
    41499921 2026 (Clin Nutr) — BMI 28.3 overweight/obez yasli, 6 hafta
             AME RCT: onceden tanimli bolgelerde CBF DEĞİŞMEDİ (null),
             sag insulada bolgesel CBF AZALDI, bilis iyilesti ->
             MEASUREMENT_ABSENT + PARTIAL (KARŞI-YÖN).
    42454744 2026 (J Cereb Blood Flow Metab) — Tie2hsEH fare, MCAO:
             sEH asiri ifadesi 14,15-EET %65/73 ve kapiller akisi
             %44/39 AZALTTI, infarkti buyuttu; DM2 disi etkilemedi
             -> ANIMAL + PARTIAL + MEASUREMENT_ABSENT (cinsiyet/DM2 null).

  -> farkli kaynak 38 -> 41; 10 kenar. K13 on-kayit: scratch/k13-va360.md.
  NOT: K5 aleyhte arama CBF不变/null ve artiş sorgulari 40388716
       (karsi-yon: yag yuklemesi CBF'yi azaltti), 41499921 (onceden
       tanimli bolgelerde etki yok), 42454744 (DM2 disi etkilemedi)
       ve zaten grafikteki 42642765/42755846/42554911/42978998'u
       getirdi; derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+CBF+fruktoz+iştah/leptin beslisi acik;
       insan yag yukleme/RCT ve fare inme; hipotalamus olcumu yok
       (K12e korundu).
  Dedup uygulanir. Matris v296. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:40388716", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:40388716", "mek:CBF", "PARTIAL_MEASUREMENT"),
    ("PMID:40388716", "mek:hipokampus", "EVIDENCE_LINK"),
    ("PMID:41499921", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:41499921", "mek:CBF", "MEASUREMENT_ABSENT"),
    ("PMID:41499921", "mek:CBF", "PARTIAL_MEASUREMENT"),
    ("PMID:42454744", "mek:CBF", "ANIMAL_MECHANISM"),
    ("PMID:42454744", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:42454744", "mek:CBF", "PARTIAL_MEASUREMENT"),
    ("PMID:42454744", "mek:CBF", "MEASUREMENT_ABSENT"),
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
    with ((C / "VA359-kanonik-v284.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CBF")

    with (C / "VA360-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40388716", "HUMAN 29 older adults (mean 66.8 y), ASL-MRI before and 1-3 h after 100 mL heavy cream 2025 (J Alzheimers Dis)",
                    "global CBF fell 7.11% across 1, 2 and 3 h post-ingestion (p<0.01), recapitulated in 3 of 4 ROIs including hippocampus, posterior cingulate and temporal lobe; mean arterial pressure predicted CBF and the effect was driven largely by APOE4 carriers with higher blood pressure",
                    "yes - EVIDENCE + PARTIAL (counter-direction: fat loading lowers CBF) + hippocampus bridge"])
        w.writerow(["41499921", "HUMAN 30 older adults with overweight/obesity (BMI 28.3), 6-week randomised double-blind placebo-controlled cross-over of Aronia melanocarpa extract 2026 (Clin Nutr)",
                    "CBF in predefined brain regions was unaffected (relevant null); one right-insular cluster showed decreased regional CBF versus placebo while spatial working-memory errors fell 20%; cerebral perfusion and peripheral vascular measures were unchanged",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (null in predefined regions) + PARTIAL (regional decrease)"])
        w.writerow(["42454744", "MOUSE endothelial human soluble epoxide hydrolase overexpression (Tie2hsEH), 60-min MCAO, with/without type-2 diabetes 2026 (J Cereb Blood Flow Metab)",
                    "sEH overexpression depleted 14,15-EET by 65%/73% and reduced brain capillary erythrocyte flux (a CBF measure) by 44%/39% and enlarged infarct by 27%/35% in DM2 and nondiabetic females; in males capillary flux fell without infarct change, and DM2 itself did not alter female capillary flux or infarct size",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT (sex-/DM2-specific null) + PARTIAL"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA360")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CBF")
    genuinely_new = after - before

    with (C / "VA360-kanonik-v285.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA359-matris-v295.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 193: CBF 38 -> 41 sources; heavy-cream fat loading lowers global CBF in older adults, an anthocyanin RCT shows no CBF change in predefined regions with a small regional decrease, and endothelial sEH overexpression reduces cerebral capillary flux in female mice — VA360")
    with (C / "VA360-matris-v296.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA360-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 193)"])
        w.writerow(["target", "mek:CBF"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "40388716 heavy-cream ingestion lowered global CBF by 7.11%; 41499921 right-insular CBF decreased versus placebo"])
        w.writerow(["null_result", "41499921 no CBF change in predefined regions; 42454744 diabetes itself did not alter female capillary flux or infarct size; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "40388716 -> hippocampus (hippocampal ROI); cerebral perfusion ASL/MCAO capillary-flux measures kept method-specific"])
        w.writerow(["already_in_graph", "42642765, 42755846, 42554911, 42978998 present; reviews and narrative overviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human ASL fat-loading study and overweight/obesity RCT plus mouse MCAO; no hypothalamic CBF + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"CBF sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
