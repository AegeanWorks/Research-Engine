"""VA304 — 7. KURAL 137. UYGULAMA: mek:mikroglia (44 kenar, 28 kaynak).
  Denetim SIFIRDAN; 28-kaynak katmaninda mikroglia (son hedef VA281'de 25→28).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42799071 2026 (Brain Behav Immun Health) — Jüvenil/siçan HFD: jüvenil
             BLA'da IL-1β/Iba-1+ miyeloid reaktivite, D2R↑/dopamin
             turnover↓; erişkinde MOLEKÜLER nöroinflamasyon YOK. Iki
             grubun hiperfajisi BENZER -> EVIDENCE + MEASUREMENT_ABSENT
             + iltihap/istah koprusti (yaşa bağlı ayrışma).
    42575451 2026 (Brain Behav Immun) — RGS5 KO: HFD'ye karşın OBEZİTE/
             insulin direnci SÜRDÜ ama BBB kaçağı, mikroglial aktivasyon
             ve bellek bozukluğu ÖNLENDİ -> EVIDENCE + MEASUREMENT_ABSENT
             + BBB/iltihap/hipokampus koprusti.
    42884014 2026 (IJMS) — Akkermansia muciniphila takviyesi orta yaşlı
             HFD farelerde kilo artışını azaltti, hipokampal glial
             hiperaktivasyonu/sitokinleri baskıladı
             -> EVIDENCE + PARTIAL + bağırsak-beyin/hipokampus/iltihap.

  -> farkli kaynak 28 -> 31; 16 kenar. K13 on-kayit: scratch/k13-va304.md.
  NOT: K5 aleyhte arama 42799071 (benzer hiperfaji), 42575451 (metabolik
       bozukluk sürdü) ve 42884014'ü (koruyucu) getirdi; 42722379/
       43024513/42997298/42392258/42440439/42224300/42457861/
       42429375/42942979 zaten grafikte, derlemeler elendi.
       Baski ÖNCESI postprandiyal TG-mikroglia kaydi PMID'siz elendi.
  NOT: insan+hipotalamus+mikroglia+fruktoz+iştah/leptin beslisi acik;
       fare/sican, fruktoz verilmedi (K12e korundu).
  Dedup uygulanir. Matris v240. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42799071", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:42799071", "mek:mikroglia", "MEASUREMENT_ABSENT"),
    ("PMID:42799071", "mek:mikroglia", "PARTIAL_MEASUREMENT"),
    ("PMID:42799071", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:42799071", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:42575451", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:42575451", "mek:mikroglia", "MEASUREMENT_ABSENT"),
    ("PMID:42575451", "mek:mikroglia", "PARTIAL_MEASUREMENT"),
    ("PMID:42575451", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:42575451", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:42575451", "mek:hipokampus", "EVIDENCE_LINK"),
    ("PMID:42884014", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:42884014", "mek:mikroglia", "PARTIAL_MEASUREMENT"),
    ("PMID:42884014", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
    ("PMID:42884014", "mek:hipokampus", "EVIDENCE_LINK"),
    ("PMID:42884014", "mek:inflamasyon", "EVIDENCE_LINK"),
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
    with ((C / "VA303-kanonik-v228.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:mikroglia")

    with (C / "VA304-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42799071", "RAT juvenile vs adult HFD, amygdala 2026 (Brain Behav Immun Health)",
                    "juvenile HFD elevated circulating IL-1beta, amygdalar cytokines and Iba-1-positive myeloid reactivity with reduced dopamine turnover and increased D2R; adults showed glial morphological changes without the molecular neuroinflammation profile; both age groups developed comparable hyperphagia",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (hyperphagia comparable) + inflammation/appetite bridges"])
        w.writerow(["42575451", "MOUSE RGS5 knockout, 23-week HFD 2026 (Brain Behav Immun)",
                    "HFD caused obesity, glucose intolerance and insulin resistance in all mice, but RGS5 deletion prevented BBB leakage, immature angiogenesis, pericyte activation, microglial activation and spatial-memory impairment",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (metabolic dysfunction persists) + BBB/inflammation/hippocampus bridges"])
        w.writerow(["42884014", "MOUSE midlife HFD plus Akkermansia muciniphila 2026 (IJMS)",
                    "midlife HFD depleted intestinal Akk and caused cognitive deficits; oral Akk supplementation attenuated weight gain, suppressed hippocampal glial hyperactivation and proinflammatory factors, preserved neurons and synaptic integrity",
                    "yes - EVIDENCE + PARTIAL (protective) + gut-brain/hippocampus/inflammation bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA304")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:mikroglia")
    genuinely_new = after - before

    with (C / "VA304-kanonik-v229.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA303-matris-v239.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 137: microglia 28 -> 31 sources; juvenile amygdala shows molecular neuroinflammation with equal hyperphagia, RGS5 deletion protects barrier and memory despite persistent metabolic dysfunction, and Akkermansia suppresses hippocampal glial activation — VA304")
    with (C / "VA304-matris-v240.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA304-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 137)"])
        w.writerow(["target", "mek:mikroglia"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_results", "42799071 comparable hyperphagia despite age-dependent amygdalar inflammation; 42575451 metabolic dysfunction persisted while microglial/BBB/memory outcomes improved; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "42799071 -> inflammation/appetite; 42575451 -> BBB/inflammation/hippocampus; 42884014 -> gut-brain/hippocampus/inflammation"])
        w.writerow(["already_in_graph", "42722379, 43024513, 42997298, 42392258, 42440439, 42224300, 42457861, 42429375, 42942979 present; preprint excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "rat/mouse; no fructose; no human hypothalamic microglia + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"microglia sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
