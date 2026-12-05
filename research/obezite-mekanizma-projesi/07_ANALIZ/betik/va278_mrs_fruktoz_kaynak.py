"""VA278 — 7. KURAL 111. UYGULAMA: mek:MRS_BRAIN_FRUCTOZ (30 kenar, 24 kaynak).
  Denetim SIFIRDAN; 24-kaynak katmaninda MRS_BRAIN_FRUCTOZ (son hedef VA264).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    29868598 2018 (Front Nutr) — Sican, 6 hafta yuzde 20 fruktoz diyeti,
             13C-NMR beyin ekstraktlari: fruktoz oksidatif metabolizmayi
             glikolize gore artirdi ve laktati etkiledi
             -> EVIDENCE + PARTIAL + fruktoz koprusu (ex-vivo NMR).
    42480881 2026 (NeuroImage) — Dinamik DMI/MRSI: dusuk SNR nedeniyle
             voxel bazli metabolit nicemlemesi kararsiz; self-supervised
             denoising LCModel uyumunu guclendirdi
             -> EVIDENCE + MEASUREMENT_ABSENT + PARTIAL (yontem siniri;
             glukoz DMI olcumu, fruktoz degil).
    41085037 2026 (Int J Eat Disord) — İnsan AN n=16 vs kontrol n=16,
             duzenlenmis MRS: dACC myo-inositol AN'de dusuk ve yuksek enerji
             yogunluklu yemeklere yonelik yeme anksiyetesini negatif ongordu
             -> EVIDENCE + PARTIAL + istah koprusu (myo-inositol, fruktoz degil).

  -> farkli kaynak 24 -> 27; 9 kenar. K13 on-kayit: scratch/k13-va278.md.
  NOT: K5 aleyhte arama 42480881'i (SNR siniri) ve zaten grafikteki
       41873554'u (HOD sinyali 'cautionary tale') getirdi. Cok sayida 'beyin
       fruktoz' adayi zaten grafikte (42123692, 42429375, 43043510,
       40297675, 40089786, 41205649, 41843684); tekrar sayilmadi.
  NOT: insan+hipotalamus+MRS+fruktoz+istah/leptin beslisi acik; hicbir
       kayitta MRS ile hipotalamik fruktoz olcumu yok (K12e).
  Dedup uygulanir. Matris v214. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:29868598", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:29868598", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:29868598", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:42480881", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:42480881", "mek:MRS_BRAIN_FRUCTOZ", "MEASUREMENT_ABSENT"),
    ("PMID:42480881", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:41085037", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:41085037", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:41085037", "mek:istah_davranis", "EVIDENCE_LINK"),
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
    with ((C / "VA277-kanonik-v202.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:MRS_BRAIN_FRUCTOZ")

    with (C / "VA278-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["29868598", "RAT 20% fructose diet 6 wk, 13C-NMR brain extracts 2018 (Front Nutr)",
                    "fructose produced the largest brain metabolic changes, shifting toward oxidative metabolism over glycolysis and altering lactate; brain vulnerable to fructose during late adolescence",
                    "yes - EVIDENCE + PARTIAL (ex vivo NMR extracts) + fructose bridge"])
        w.writerow(["42480881", "HUMAN dynamic deuterium MRSI n=6 + brain-tumour patient 2026 (NeuroImage)",
                    "low intrinsic SNR makes voxel-wise metabolite quantification unstable, especially at early repetitions; self-supervised denoising improved LCModel fit stability for weak metabolites",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (method limit; glucose DMI not fructose) + PARTIAL"])
        w.writerow(["41085037", "HUMAN females AN n=16 vs controls n=16, edited MRS 2026 (Int J Eat Disord)",
                    "dACC myo-inositol was lower in anorexia nervosa and negatively predicted anxiety-to-eat for high-energy-density foods independent of BMI and general anxiety",
                    "yes - EVIDENCE + PARTIAL (myo-inositol, not fructose) + appetite bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA278")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:MRS_BRAIN_FRUCTOZ")
    genuinely_new = after - before

    with (C / "VA278-kanonik-v203.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA277-matris-v213.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 111: brain MRS/fructose 24 -> 27 sources; ex-vivo 13C-NMR shows fructose shifts brain metabolism, dynamic DMI has low-SNR quantification limits, and human edited MRS links dACC myo-inositol to eating anxiety — VA278")
    with (C / "VA278-matris-v214.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA278-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 111)"])
        w.writerow(["target", "mek:MRS_BRAIN_FRUCTOZ"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["method_limit", "42480881 low-SNR dynamic DMI/MRSI quantification instability; MEASUREMENT_ABSENT (glucose DMI, not fructose)"])
        w.writerow(["partial", "29868598 ex-vivo 13C-NMR brain extracts (not in vivo MRS); 41085037 myo-inositol not fructose"])
        w.writerow(["bridges", "29868598 -> fructose (fructose diet); 41085037 -> appetite (eating-anxiety task)"])
        w.writerow(["already_in_graph", "41873554, 42123692, 42429375, 43043510, 40297675, 40089786, 41205649, 41843684 present; not re-counted"])
        w.writerow(["human_triad", "no human hypothalamic MRS + fructose + appetite/leptin measurement in any record"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"MRS-brain-fructose sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
