"""VA386 — 7. KURAL 219. UYGULAMA: mek:RS_fMRI (74 kenar, 42 kaynak).
  Denetim SIFIRDAN; 42-kaynak katmaninda RS_fMRI (alfabetik ilk; son
  hedef VA369'te 39→42 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42952606 2026 (Front Endocrinol) — 87 Tibetli T2DM + 63 kontrol,
             rs-fMRI: hipokampus/amigdala FC arttı AMA kan glukozuyla
             İLİŞKİ YOK -> MEASUREMENT_ABSENT + PARTIAL + hipokampus.
    42718425 2026 (Front Med) — H-tip hipertansiyon, rs-fMRI+ASL:
             global NVC azaldı, BP/Hcy ile negatif, bilişle pozitif;
             kesitsel -> PARTIAL + CBF.
    42781427 2026 (Brain Commun) — 1621 kişi, 3T/7T fMRI + spatial
             transkriptomik: diyabet ve erkek cinsiyeti aynı ağlarda
             işlevsel düşüş -> PARTIAL (ilişkisel).

  -> farkli kaynak 42 -> 45; 10 kenar. K13 on-kayit: scratch/k13-va386.md.
  NOT: K5 aleyhte arama 42952606 (glukoz ilişkisi yok), 42718425
       (kesitsel NVC), 42781427 (cinsiyet/diyabet örtüşmesi) ve
       42811891'i (EA pilot) getirdi; 42780438/42755846/42280314/
       42058712/42816435/42763643 zaten grafikte, derlemeler birincil
       olmadigi icin elendi.
  NOT: insan+hipotalamus+RS_fMRI+fruktoz+iştah/leptin beslisi acik;
       insan ağ düzeyi MRS; merkezi fruktoz ölçümü yok (K12e korundu).
  Dedup uygulanir. Matris v322. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42952606", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:42952606", "mek:RS_fMRI", "MEASUREMENT_ABSENT"),
    ("PMID:42952606", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
    ("PMID:42952606", "mek:hipokampus", "EVIDENCE_LINK"),
    ("PMID:42718425", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:42718425", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
    ("PMID:42718425", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:42781427", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:42781427", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA385-kanonik-v310.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:RS_fMRI")

    with (C / "VA386-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42952606", "HUMAN 87 Tibetan type-2-diabetes patients and 63 controls at high altitude, seed-based resting-state fMRI 2026 (Frontiers in Endocrinology)",
                    "patients showed increased hippocampal and amygdala functional connectivity with prefrontal regions, and connectivity tracked red-cell count and memory scores, but no significant associations were found with blood-glucose measures",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no glucose association) + PARTIAL + hippocampus bridge"])
        w.writerow(["42718425", "HUMAN 58 H-type hypertension patients and 50 controls, resting-state fMRI plus arterial spin labelling 2026 (Frontiers in Medicine)",
                    "patients had elevated homocysteine and lower MoCA/MMSE with default-mode and basal-ganglia alterations and CBF redistribution; global and local neurovascular coupling were reduced and correlated negatively with systolic pressure and homocysteine and positively with cognition, in a cross-sectional design",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (cross-sectional) + CBF bridge"])
        w.writerow(["42781427", "HUMAN two cohorts totalling 1621 participants with 3T and 7T functional MRI plus spatial transcriptomics from six post-mortem brains 2026 (Brain Communications)",
                    "cingulo-opercular, default-mode, salience and lateral somatomotor networks declined in diabetes and independently in males; vulnerable networks over-expressed insulin-dependent glucose transporters, dopaminergic and GABAergic synaptic genes and VEGFA-VEGFR2 components",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (spatial transcriptomic association, not causal)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA386")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:RS_fMRI")
    genuinely_new = after - before

    with (C / "VA386-kanonik-v311.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA385-matris-v321.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 219: RS-fMRI 42 -> 45 sources; high-altitude type-2 diabetes shows limbic-prefrontal connectivity shifts without glucose associations, H-type hypertension shows reduced neurovascular coupling tied to homocysteine and cognition, and diabetes and male sex converge on the same declining networks — VA386")
    with (C / "VA386-matris-v322.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA386-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 219)"])
        w.writerow(["target", "mek:RS_fMRI"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "42952606 no association between altered connectivity and blood-glucose measures; MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "42952606 limbic connectivity increased in diabetes while glucose relationships were absent; 42781427 convergent decline in diabetes and male sex"])
        w.writerow(["bridges", "42952606 -> hippocampus; 42718425 -> CBF"])
        w.writerow(["already_in_graph", "42780438, 42755846, 42280314, 42058712, 42816435, 42763643 present; reviews/protocols excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human resting-state cohorts; no hypothalamic RS-fMRI + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"RS_fMRI sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
