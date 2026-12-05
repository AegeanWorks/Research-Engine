"""VA313 — 7. KURAL 146. UYGULAMA: mek:PET_beyin_metabolizma (44 kenar, 30 kaynak).
  Denetim SIFIRDAN; 30-kaynak katmaninda PET_beyin_metabolizma
  (son hedef VA296'da 27→30 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    43076930 2026 (Eur J Nucl Med Mol Imaging) — n=29 T2D + n=46 kontrol
             tam vücut FDG-PET/MR: beyin içi korelasyonlar ve beyin-
             çevre eşleşmesi FDR sonrasi ANLAMLI DEGIL; aracılık kaniti yok
             -> EVIDENCE + MEASUREMENT_ABSENT + PARTIAL.
    42889396 2026 (Front Radiol) — Metformin FDG alimi: farede akut
             HIPOKAMPUS/talamus hiper-metabolizma, kronik sadece korteks;
             hastalarda temporal lob hiper-metabolizma
             -> EVIDENCE + PARTIAL + hipokampus koprusu.
    41334957 2025 (Hum Brain Mapp) — n=35, glukoz yüklemesi sonrasi
             striatal DAT kullanılabilirliği ARTTI ve tatlı gida tutumu
             ile ilişkili -> EVIDENCE + PARTIAL + istah koprusu.

  -> farkli kaynak 30 -> 33; 9 kenar. K13 on-kayit: scratch/k13-va313.md.
  NOT: K5 aleyhte arama 43076930 (FDR sonrasi fark yok) ve 43104713'ü
       (mevsimsellik/frontal metabolizma) getirdi; 43041367/42978998/
       41882925/42762879/42816435/42271173 zaten grafikte, derlemeler
       birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+PET+fruktoz+iştah/leptin beslisi acik;
       glukoz/FDG ölçüldü, fruktoz ve hipotalamus yok (K12e).
  Dedup uygulanir. Matris v249. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:43076930", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:43076930", "mek:PET_beyin_metabolizma", "MEASUREMENT_ABSENT"),
    ("PMID:43076930", "mek:PET_beyin_metabolizma", "PARTIAL_MEASUREMENT"),
    ("PMID:42889396", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:42889396", "mek:PET_beyin_metabolizma", "PARTIAL_MEASUREMENT"),
    ("PMID:42889396", "mek:hipokampus", "EVIDENCE_LINK"),
    ("PMID:41334957", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:41334957", "mek:PET_beyin_metabolizma", "PARTIAL_MEASUREMENT"),
    ("PMID:41334957", "mek:istah_davranis", "EVIDENCE_LINK"),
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
    with ((C / "VA312-kanonik-v237.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:PET_beyin_metabolizma")

    with (C / "VA313-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["43076930", "HUMAN n=29 T2D and n=46 controls, whole-body FDG PET/MR 2026 (Eur J Nucl Med)",
                    "intra-brain metabolic correlations and brain-peripheral couplings did not survive FDR correction; mediation provided no evidence that decoupling links T2DM to cognition",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no FDR-significant group effect) + PARTIAL"])
        w.writerow(["42889396", "MOUSE and HUMAN metformin FDG-PET translational study 2026 (Front Radiol)",
                    "acute metformin induced hypermetabolism in mouse hippocampus and thalamus, chronic treatment only in cortex, and treated patients showed temporal-lobe hypermetabolism",
                    "yes - EVIDENCE + PARTIAL (region-dependent) + hippocampus bridge"])
        w.writerow(["41334957", "HUMAN n=35 glucose-loading FP-CIT and FDG PET 2025 (Hum Brain Mapp)",
                    "glucose loading raised striatal dopamine-transporter availability versus placebo, and this change correlated with sweet-food attitude questionnaires",
                    "yes - EVIDENCE + PARTIAL + appetite bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA313")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:PET_beyin_metabolizma")
    genuinely_new = after - before

    with (C / "VA313-kanonik-v238.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA312-matris-v248.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 146: brain PET 30 -> 33 sources; T2DM whole-body metabolic coupling differences fail FDR correction, metformin changes FDG uptake in a region- and time-dependent way, and glucose loading raises striatal DAT availability linked to sweet-food attitude — VA313")
    with (C / "VA313-matris-v249.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA313-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 146)"])
        w.writerow(["target", "mek:PET_beyin_metabolizma"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "43076930 no FDR-significant group differences in metabolic covariance or mediation; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "42889396 -> hippocampus; 41334957 -> appetite"])
        w.writerow(["already_in_graph", "43041367, 42978998, 41882925, 42762879, 42816435, 42271173 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human PET cohorts; glucose/FDG measured, not fructose; no hypothalamic appetite/leptin PET"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"brain PET sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
