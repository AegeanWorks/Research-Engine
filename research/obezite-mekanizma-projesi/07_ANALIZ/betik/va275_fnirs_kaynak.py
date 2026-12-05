"""VA275 — 7. KURAL 108. UYGULAMA: mek:fNIRS (34 kenar, 23 kaynak).
  Denetim SIFIRDAN; 23 kaynakli mek grubunda fNIRS (son hedef VA268).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    38779512 2024 (Front Neurosci) — 15 saglikli ogrenci, ac/glukoz yuklemesi:
             fNIRS PFC aktivitesi kan glukozuyla r=0.995 (p<0.000) iliskili
             -> EVIDENCE + PARTIAL (kesif n=15, 10 ozellik/PCA-KNN, yontem
             ihtiyati; yuksek korelasyon tek basta dogrulama degil).
    37633356 2023 (Brain Res) — 64 yetiskin RCT crossover: palatinoz 10 g,
             glukozdan daha kisa DVT tepki suresi ve fNIRS serebral kan akimi
             -> EVIDENCE + PARTIAL + CBF koprusu (karsi-yon: yavas glukoz
             hizli glukozu BILGISEL/CBF acisindan geride birakmadi).
    41386336 2026 (Appetite) — 21 yetiskin, lezzetli/lezzetsiz yemek:
             sol DLPFC duygusal valansla iliskili; pozitif/negatif valans
             ayri altbolgeler -> EVIDENCE + PARTIAL + istah koprusu.

  -> farkli kaynak 23 -> 26; 8 kenar. K13 on-kayit: scratch/k13-va275.md.
  NOT: K5 aleyhte arama 42435898 (protokol, sonuc yok), 41386336 ve 
       30483085'i getirdi; 42545988/42189484/40770924/36995567/33375315
       zaten grafikte, tekrar sayilmadi. 42068457 sistematik derleme -> elendi.
  NOT: insan+hipotalamus+fNIRS+fruktoz+istah/leptin beslisi acik; fNIRS
       korteksi gorur, hipotalamusu gormez (K12e).
  Dedup uygulanir. Matris v211. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:38779512", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:38779512", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:37633356", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:37633356", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:37633356", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:41386336", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:41386336", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:41386336", "mek:istah_davranis", "EVIDENCE_LINK"),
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
    with ((C / "VA274-kanonik-v199.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fNIRS")

    with (C / "VA275-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["38779512", "HUMAN n=15 healthy students, fasting/glucose-load 2024 (Front Neurosci)",
                    "wearable fNIRS PFC activity correlated with blood glucose (r=0.995, p<0.000) under fasting and glucose loading; 10 features with PCA/KNN models",
                    "yes - EVIDENCE + PARTIAL (exploratory small sample, method caution: very high r with feature selection)"])
        w.writerow(["37633356", "HUMAN n=64 adults, randomized double-blind placebo-controlled crossover 2023 (Brain Res)",
                    "10 g palatinose produced shorter Digit Vigilance Task reaction times than glucose at 60/120/180 min; cerebral blood flow measured by wearable 2-channel fNIRS",
                    "yes - EVIDENCE + PARTIAL (slow glucose not inferior to fast glucose) + CBF bridge"])
        w.writerow(["41386336", "HUMAN n=21 healthy adults, palatable/unpalatable food 2026 (Appetite)",
                    "left DLPFC activation tracked emotional-valence intensity for both foods; positive and negative valence engaged distinct prefrontal subregions",
                    "yes - EVIDENCE + PARTIAL (qualitative valence distinction, not mere intensity) + appetite bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA275")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:fNIRS")
    genuinely_new = after - before

    with (C / "VA275-kanonik-v200.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA274-matris-v210.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 108: fNIRS 23 -> 26 sources; wearable fNIRS tracks blood glucose in an exploratory sample, palatinose outperforms glucose on attention and cerebral blood flow, and food-valence is encoded in distinct DLPFC subregions — VA275")
    with (C / "VA275-matris-v211.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA275-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 108)"])
        w.writerow(["target", "mek:fNIRS"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["method_limit", "38779512 exploratory n=15 with r=0.995 after 10-feature PCA/KNN selection; PARTIAL_MEASUREMENT, not standalone validation"])
        w.writerow(["counter_direction", "37633356 slow-release palatinose gave shorter reaction times than glucose; not a simple glucose-bolus benefit"])
        w.writerow(["bridges", "37633356 -> CBF (cerebral blood flow measured); 41386336 -> appetite (food-valence ingestion)"])
        w.writerow(["rejected", "42068457 systematic review excluded; 42435898 protocol has no outcomes; preprint (doi 10.64898) excluded"])
        w.writerow(["already_in_graph", "42545988, 42189484, 40770924, 36995567, 33375315 present; not re-counted"])
        w.writerow(["human_triad", "all cortical fNIRS; no human hypothalamic fNIRS + fructose + appetite/leptin measurement"])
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
