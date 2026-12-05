"""VA403 — 7. KURAL 238. UYGULAMA: mek:RS_fMRI (45 kaynak).
  Denetim SIFIRDAN; dalga-4 raporları geliş sırasıyla işlendi.
  Adaylar alt-ajan (ses_dd844b50dffeZ7XB2S2a6HnNlo), EPMC core
  EXT_ID ile ana oturumda yeniden dogrulandi:
    40840855 2025 (Brain Res) — obezitede sol palid熵 azaldı, FC
             parietal'e AZALDI sağ paliduma ARTTI -> KARŞI-YÖN.
    42436276 2026 (Neuropsychopharmacology) — intranazal insulin
             ΔrsFC depresyonda KÖRELDI -> MEASUREMENT_ABSENT + PET.
    41443113 2026 (J Psychosom Res) — mobil yaşam müdahalesiyle
             kilo düştü, insula FC ARTTI, bingering azalmayla ilişkili
             -> KARŞI-YÖN + iştah.

  -> farkli kaynak 45 -> 48; 10 kenar. K13: scratch/k13-va403.md.
  NOT: 41520930 sinyal gücü, 40072905/40991106 yöntem/prediktif,
       42811891 karışık, 41647109 protokol, 42895595 derleme;
       zaten grafikteki rs-fMRI kayıtları elendi.
  NOT: insan+hipotalamus+RS_fMRI+fruktoz+iştah/leptin beslisi acik;
       insan kortikal/subkortikal ağlar; merkezi fruktoz ölçümü yok.
  Dedup uygulanir. Matris v341. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:40840855", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:40840855", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
    ("PMID:40840855", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:42436276", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:42436276", "mek:RS_fMRI", "MEASUREMENT_ABSENT"),
    ("PMID:42436276", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
    ("PMID:42436276", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:41443113", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:41443113", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
    ("PMID:41443113", "mek:istah_davranis", "EVIDENCE_LINK"),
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
    with ((C / "VA404-kanonik-v329.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:RS_fMRI")

    with (C / "VA403-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40840855", "HUMAN 23 obese and 36 controls, resting-state fMRI with brain entropy and seed connectivity 2025 (Brain Research)",
                    "left-pallidum brain entropy was reduced in obesity and BMI fully mediated its relation to memory quotient, while seed connectivity from that region decreased to right superior parietal cortex and cerebellar Crus II/VIIB but increased to right pallidum, showing a bidirectional rather than uniformly lower pattern",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (cross-sectional, mediation not causal) + counter-direction + appetite bridge"])
        w.writerow(["42436276", "HUMAN adolescents with and without depression, intranasal insulin challenge with resting-state functional connectivity 2026 (Neuropsychopharmacology)",
                    "a significant group by condition interaction showed that controls had greater insulin-induced connectivity change than depressed cases in cognitive and emotional regions, indicating a blunted central insulin response in the cases",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (blunted connectivity response) + PARTIAL (pilot) + brain-metabolic-imaging bridge"])
        w.writerow(["41443113", "HUMAN 37 adults with metabolic abnormalities including overweight, eight-week mobile lifestyle intervention with resting-state fMRI 2026 (Journal of Psychosomatic Research)",
                    "BMI fell significantly with compliance, posterior-insula connectivity with inferior parietal lobule and ventrolateral prefrontal cortex increased after the intervention, and the parietal increase correlated with reduced binge-eating scores",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (single-arm) + counter-direction (connectivity rose with weight loss) + appetite bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA403")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:RS_fMRI")
    genuinely_new = after - before

    with (C / "VA403-kanonik-v330.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA404-matris-v340.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 238: RS-fMRI 45 -> 48 sources; obesity lowers pallidal entropy with bidirectional seed connectivity changes, adolescent depression blunts the resting-state response to intranasal insulin, and a mobile lifestyle intervention raises insula connectivity as binge eating falls — VA403 (subagent research re-verified in main session)")
    with (C / "VA403-matris-v341.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA403-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 238)"])
        w.writerow(["target", "mek:RS_fMRI"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "40840855 connectivity decreased to parietal regions but increased to right pallidum; 41443113 insula connectivity rose with weight loss and lower binge scores"])
        w.writerow(["null_result", "42436276 blunted insulin-induced connectivity change in depressed adolescents; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "40840855 and 41443113 -> appetite; 42436276 -> brain metabolic imaging"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd844b50dffeZ7XB2S2a6HnNlo; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "42780438, 42952606, 40392946, 43012903, 42058712, 41794671 present; signal-power/protocol/predictive papers excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human rs-fMRI cohorts; no hypothalamic RS-fMRI + fructose + appetite/leptin measurement"])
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
