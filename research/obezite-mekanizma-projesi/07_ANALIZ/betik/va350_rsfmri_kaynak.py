"""VA350 — 7. KURAL 183. UYGULAMA: mek:RS_fMRI (58 kenar, 36 kaynak).
  Denetim SIFIRDAN; 36-kaynak katmaninda RS_fMRI (alfabetik ilk; son
  hedef VA331'de 33→36 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42265316 2026 (Commun Biol) — Film izleme FC, 5 kat daha fazla
             veriye karsin BILE rest FC'yi ASTTI -> EVIDENCE + PARTIAL
             + KARŞI-YÖN.
    42477887 2026 (Sleep) — 39 saat uykusuzluk, 6 RS-fMRI: dayanikli
             katilimcida bağlantiłar AZ NEGATIF, dayaniksizda ilerleyen
             düşüş -> EVIDENCE + TEMPORAL + PARTIAL + KARŞI-YÖN.
    42637707 2026 (Nat Commun) — Uyku yoksunluğu imzasi iyileşme
             gecesi sonrasi KALICI; bazı ağlar dirençli/normal
             -> EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (dirençli ağlar).

  -> farkli kaynak 36 -> 39; 8 kenar. K13 on-kayit: scratch/k13-va350.md.
  NOT: K5 aleyhte arama 42265316 (rest yerine film üstün), 42477887
       (bireysel dayanıklılık yönü), 42637707 (bazı ağlar etkilenmedi)
       ve 41947425'i (görev topolojisi rest'i astti) getirdi; 43030110/
       43012903/42230985/41128009/40893427/39914619 zaten grafikte,
       derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+RS_fMRI+fruktoz+iştah/leptin beslisi acik;
       insan kortikal/ağ RS-fMRI; hipotalamus çözünürlüğü/fruktoz yok
       (K12e korundu).
  Dedup uygulanir. Matris v286. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42265316", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:42265316", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
    ("PMID:42477887", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:42477887", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
    ("PMID:42477887", "mek:RS_fMRI", "TEMPORAL_CONTEXT"),
    ("PMID:42637707", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:42637707", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
    ("PMID:42637707", "mek:RS_fMRI", "MEASUREMENT_ABSENT"),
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
    with ((C / "VA349-kanonik-v274.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:RS_fMRI")

    with (C / "VA350-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42265316", "HUMAN naturalistic movie-watching versus resting-state fMRI 2026 (Communications Biology)",
                    "a deep-network framework predicted cognitive scores and sex from functional connectivity; movie-watching connectivity generally outperformed resting-state connectivity even with five times more resting-state temporal data, with sensory and higher-order networks most informative",
                    "yes - EVIDENCE + PARTIAL (counter-direction: resting-state underperforms)"])
        w.writerow(["42477887", "HUMAN 16 adults with six resting-state fMRI sessions across ~32 hours of 39-hour sleep deprivation 2026 (Sleep)",
                    "thalamocortical and perceptual-memory subnetworks showed time-by-resilience interactions; higher-resilience participants had less negative connectivity trajectories while lower-resilience participants showed progressive declines",
                    "yes - EVIDENCE + TEMPORAL_CONTEXT (dense longitudinal sampling) + PARTIAL (counter-direction across resilience)"])
        w.writerow(["42637707", "HUMAN machine-learning neural signature across multiple independent neuroimaging datasets 2026 (Nature Communications)",
                    "a candidate signature distinguished sleep-deprived from rested brains, detected residual disturbances after a recovery night and partial deprivation, and identified distributed connectivity patterns that were vulnerable, resistant or rapidly normalised",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (resistant/normalised networks) + PARTIAL"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA350")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:RS_fMRI")
    genuinely_new = after - before

    with (C / "VA350-kanonik-v275.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA349-matris-v285.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 183: resting-state fMRI 36 -> 39 sources; movie-watching connectivity outperforms rest even with more resting data, sleep-deprivation connectivity trajectories diverge by resilience, and a neural signature persists after recovery while some networks resist change — VA350")
    with (C / "VA350-matris-v286.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA350-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 183)"])
        w.writerow(["target", "mek:RS_fMRI"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "42637707 identified connectivity patterns resistant to or rapidly normalised after sleep manipulation; MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "42265316 movie-watching FC outperformed resting-state FC; 42477887 connectivity trajectories diverged by behavioural resilience"])
        w.writerow(["bridges", "none - human cortical/network resting-state fMRI without hypothalamic or fructose measurement"])
        w.writerow(["already_in_graph", "43030110, 43012903, 42230985, 41128009, 40893427, 39914619 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human resting-state fMRI; no hypothalamic RS-fMRI + fructose + appetite/leptin measurement"])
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
