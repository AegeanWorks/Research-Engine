"""VA330 — 7. KURAL 163. UYGULAMA: mek:MRS_BRAIN_FRUCTOZ (53 kenar, 33 kaynak).
  Denetim SIFIRDAN; 33-kaynak katmaninda MRS_BRAIN_FRUCTOZ (alfabetik ilk).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    41934329 2026 (J Cereb Blood Flow Metab) — RRMS'te 3T DMI: beyaz
             madde 2H-Glx oksidatif metabolizma EDSS ile NEGATIF (r=-.71)
             AMA 2H-Glc DEGISMEDI (r=-.13, p=.76) -> EVIDENCE + PARTIAL
             + MEASUREMENT_ABSENT.
    40273422 2026 (Invest Radiol) — 7T bSSFP DMI: SNR 3 Kat, çözünürlük
             2 kat; beyin Glc AUC'si interstisyel Glc'nin 1/3.4'ü
             -> EVIDENCE + PARTIAL + TEMPORAL (dinamik) + KARŞI-YÖN.
    41712132 2026 (Magma) — MRI-negatif/FDG-PET-pozitif epilepside 7T
             DMI: 2H-Glc bölgesel fark KÜÇÜK, 2H-Glx belirgin; DMI
             konvansiyonel görüntülemede görünmeyen değişimi yakaladi
             -> EVIDENCE + MEASUREMENT_ABSENT + PET_beyin koprusu.

  -> farkli kaynak 33 -> 36; 10 kenar. K13 on-kayit: scratch/k13-va330.md.
  NOT: K5 aleyhte arama 41934329 (glukoz alimi degismedi, oksidasyon
       düstü), 40273422 (beyin glukozu periferden 3.4 kat düsük) ve
       41712132'yi (Glc fark kucuk, Glx belirgin) getirdi; 41873554/
       41762352/42216701/41863390/42712815/40820229/41893947/
       42978998 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+MRS_BRAIN_FRUCTOZ+fruktoz+iştah/leptin beslisi
       acik; 2H-glukoz MRS, fruktoz ve hipotalamus ayni protokolde yok
       (K12e korundu).
  Dedup uygulanir. Matris v266. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41934329", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:41934329", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:41934329", "mek:MRS_BRAIN_FRUCTOZ", "MEASUREMENT_ABSENT"),
    ("PMID:40273422", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:40273422", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:40273422", "mek:MRS_BRAIN_FRUCTOZ", "TEMPORAL_CONTEXT"),
    ("PMID:41712132", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:41712132", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:41712132", "mek:MRS_BRAIN_FRUCTOZ", "MEASUREMENT_ABSENT"),
    ("PMID:41712132", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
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
    with ((C / "VA329-kanonik-v254.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:MRS_BRAIN_FRUCTOZ")

    with (C / "VA330-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41934329", "HUMAN 8 RRMS patients and 8 controls, 3T deuterium metabolic imaging 2026 (J Cereb Blood Flow Metab)",
                    "white-matter oxidative metabolism (2H-Glx/2H-water) correlated negatively with EDSS (r=-0.71, p=0.049) and T2-FLAIR lesion load, whereas 2H-glucose uptake did not change with EDSS (r=-0.13, p=0.76)",
                    "yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (unchanged glucose)"])
        w.writerow(["40273422", "HUMAN 6 volunteers, 7T bSSFP dynamic whole-brain deuterium MRSI 2026 (Invest Radiol)",
                    "bSSFP-CRT gave up to 3-fold SNR and 2-fold spatial resolution versus spoiled FID, and brain glucose AUC (149 mM min) was 3.4-fold lower than interstitial glucose AUC (509 mM min) despite significant brain-peripheral slope relationships",
                    "yes - EVIDENCE + PARTIAL + TEMPORAL_CONTEXT (time-resolved) + brain-peripheral dissociation"])
        w.writerow(["41712132", "HUMAN 5 MRI-negative FDG-PET-positive temporal-lobe epilepsy patients, 7T DMI 2026 (Magma)",
                    "regional differences in brain 2H-glucose were small (only modest hippocampal elevation), whereas 2H-glutamate/glutamine varied clearly and was highest in the epileptogenic hippocampus, detecting metabolic alteration invisible to conventional imaging",
                    "yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (small glucose regional effect) + PET bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA330")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:MRS_BRAIN_FRUCTOZ")
    genuinely_new = after - before

    with (C / "VA330-kanonik-v255.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA329-matris-v265.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 163: brain metabolic MRS 33 -> 36 sources; white-matter oxidative metabolism falls with MS disability while glucose uptake is unchanged, 7T deuterium MRSI separates brain from systemic glucose exposure, and DMI detects hippocampal glutamatergic changes missed by conventional imaging — VA330")
    with (C / "VA330-matris-v266.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA330-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 163)"])
        w.writerow(["target", "mek:MRS_BRAIN_FRUCTOZ"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_results", "41934329 unchanged glucose uptake despite oxidative failure; 41712132 only modest regional glucose differences while glutamatergic turnover varied"])
        w.writerow(["counter_direction", "40273422 brain glucose AUC was 3.4-fold lower than interstitial glucose AUC"])
        w.writerow(["bridges", "41712132 -> PET brain metabolism; dynamic acquisitions encoded as TEMPORAL_CONTEXT"])
        w.writerow(["already_in_graph", "41873554, 41762352, 42216701, 41863390, 42712815, 40820229, 41893947, 42978998 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human brain deuterium/glucose MRS only; no hypothalamic fructose + appetite/leptin measurement in one protocol"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"MRS_BRAIN_FRUCTOZ sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
