"""VA256 — 7. KURAL 89. UYGULAMA: mek:fNIRS (27 kenar, 20 kaynak).
  Denetim SIFIRDAN; 20 kaynakli son mek dugumu: fNIRS (son hedef VA234).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    41407205 2026 (Appetite) — INSAN kadin n=46: yeme sirasinda dikkat
             manipulasyonu, mPFC fNIRS ve gercek yem alimi (gram); CR
             grubunda reklam kosulunda yem ARTMADI ama mPFC aktivitesi
             alimla pozitif iliskili -> EVIDENCE + PARTIAL + istah koprusu.
    35209961 2023 (Psychol Med) — INSAN BN n=23 + HC n=23: yeme-Response
             inhibisyonunda vmPFC/vlPFC altgruplarda azaldi AMA TUM
             orneklemde grup farki YOK -> EVIDENCE + MEASUREMENT_ABSENT
             + istah koprusu.
    43020207 2026 (Psychol Sport Exerc) — INSAN obez ogrenci n=18: sag
             OFC aktivasyonu dusuk, egzersiz sonrasi artti; dlPFC ve pasif
             izleme karsilastirmalari anlamsiz -> EVIDENCE + PARTIAL
             (pozitif duygulanim, yeme degil; tek kollu).

  -> farkli kaynak 20 -> 23; 8 kenar. K13 on-kayit: scratch/k13-va256.md.
  NOT: K5 aleyhte arama fNIRS+hypothalamus 0 hit verdi; yontem korteksi
       gorur -> merkezi hipotalamus iddiasina aktarim YASAK (K12e).
       36995567/37512521/33375315/42545988 zaten grafikte, sayilmadi.
  NOT: insan+fNIRS+fruktoz+iştah/leptin dortlüsü acik.
  Dedup uygulanir. Matris v192. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41407205", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:41407205", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:41407205", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:35209961", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:35209961", "mek:fNIRS", "MEASUREMENT_ABSENT"),
    ("PMID:35209961", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:43020207", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:43020207", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA255-kanonik-v180.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fNIRS")

    with (C / "VA256-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41407205", "HUMAN women n=46 2026 (Appetite)",
                    "mPFC fNIRS during ad libitum high-fat/high-sugar food intake; group-by-video-condition interaction predicted grams consumed; cognitively restrained women did not eat more under food-advertisement video but mPFC HbO correlated positively with intake",
                    "yes - EVIDENCE + PARTIAL + appetite bridge"])
        w.writerow(["35209961", "HUMAN bulimia nervosa n=23 + controls 2023 (Psychol Med)",
                    "fNIRS eating-response go/no-go: severe loss-of-control subgroups showed reduced vmPFC/right vlPFC activation; NO activation group differences in the full BN versus HC comparison",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (full sample) + appetite bridge"])
        w.writerow(["43020207", "HUMAN obese students n=18 2026 (Psychol Sport Exerc)",
                    "lower baseline positive affect and right OFC activation during active picture description; post-exercise both increased; left OFC, dlPFC and passive-viewing comparisons non-significant after FDR; single-arm, minimum detectable effect d~0.71",
                    "yes - EVIDENCE + PARTIAL (positive-emotion task, not food)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA256")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:fNIRS")
    genuinely_new = after - before

    with (C / "VA256-kanonik-v181.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA255-matris-v191.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 89: fNIRS 20 -> 23 sources; restrained women show mPFC-intake coupling without intake increase, bulimia subgroups show PFC reductions with no full-sample group effect, and obesity OFC findings are region-specific and inconclusive — VA256")
    with (C / "VA256-matris-v192.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA256-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 89)"])
        w.writerow(["target", "mek:fNIRS"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "35209961 full BN versus HC fNIRS activation comparison showed NO group differences; MEASUREMENT_ABSENT"])
        w.writerow(["partial", "41407205 mPFC-intake coupling without intake increase; 43020207 positive-emotion task, not food, single-arm"])
        w.writerow(["bridges", "41407205 and 35209961 both measured eating behaviour -> appetite node"])
        w.writerow(["modality_limit", "fNIRS sees cortex only; fNIRS+hypothalamus query returned 0 hits (K12e boundary)"])
        w.writerow(["already_in_graph", "36995567, 37512521, 33375315, 42545988 present; not re-counted"])
        w.writerow(["human_triad", "all human studies but no fructose exposure or hypothalamic measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"fNIRS sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
