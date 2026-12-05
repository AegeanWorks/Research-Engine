"""VA248 — 7. KURAL 81. UYGULAMA: mek:hipotalamik_gliosis (29 kenar, 19 kaynak).
  Denetim SIFIRDAN; 19 kaynakli son mek dugumu: hipotalamik_gliosis.

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    38273035 2024 (Int J Obes) — INSAN cocuk n=306 ABCD: in utero maternal
             diyabet MBH/AMY T2 oranini artirdi, HTN maruziyeti ANLAMLI
             DEGIL, adiposity'den bagimsiz -> EVIDENCE + PARTIAL.
    40741982 2025 (Am J Physiol Cell Physiol) — FARE time-restricted feeding
             glukoz toleransini iyilestirdi AMA hipotalamik gliosis ARTTI;
             BHB uygulamasi ne gliosis ne glukozu degistirdi
             -> ANIMAL + MEASUREMENT_ABSENT + gecici yem azalmesi koprusu.
    37053049 2023 (Am J Physiol Endocrinol Metab) — ERKEK fare ORX+HFHS:
             astrogliosis artti; santral DHT onledi; insan n=41'de MBH
             gliosis LDL ile iliskili -> ANIMAL + PARTIAL (cinsiyet/tersinme).

  -> farkli kaynak 19 -> 22; 7 kenar. K13 on-kayit: scratch/k13-va248.md.
  NOT: K5 aleyhte arama 24914942 (geri donusum), 37572666 (paradoksik
       iyilestirici mikroglia) ve 38273035'i getirdi; ilk ikisi zaten
       grafikte/ayri kategori, tekrar uretilmedi.
  NOT: insan+hipotalamus+gliosis+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v184. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:38273035", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:38273035", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:40741982", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
    ("PMID:40741982", "mek:hipotalamik_gliosis", "MEASUREMENT_ABSENT"),
    ("PMID:40741982", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:37053049", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
    ("PMID:37053049", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA247-kanonik-v172.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:hipotalamik_gliosis")

    with (C / "VA248-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["38273035", "HUMAN children n=306 (ABCD) 2024 (Int J Obes)",
                    "in utero maternal diabetes associated with higher MBH/amygdala T2 signal ratio (beta=0.05, p=0.02) independent of adiposity; maternal hypertension NOT significant (p=0.13)",
                    "yes - EVIDENCE + PARTIAL (exposure-specific)"])
        w.writerow(["40741982", "MOUSE diet-induced obese, time-restricted feeding 2025 (Am J Physiol Cell Physiol)",
                    "TRF markedly improved glucose tolerance with only modest weight loss and a transient food-intake decrease, yet INCREASED hypothalamic gliosis markers; systemic or ICV beta-hydroxybutyrate changed neither gliosis nor glucose tolerance",
                    "yes - ANIMAL + MEASUREMENT_ABSENT (BHB) + appetite bridge"])
        w.writerow(["37053049", "MALE mice orchiectomy + HFHS 2023 (Am J Physiol Endocrinol Metab)",
                    "androgen deficiency amplified MBH astrogliosis; central dihydrotestosterone prevented it (testosterone partial); in 41 adult men MBH gliosis correlated positively with plasma lipids",
                    "yes - ANIMAL + PARTIAL (male-specific, reverse direction)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA248")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:hipotalamik_gliosis")
    genuinely_new = after - before

    with (C / "VA248-kanonik-v173.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA247-matris-v183.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 81: hypothalamic gliosis 19 -> 22 sources; maternal diabetes but not hypertension predicts childhood MBH gliosis, time-restricted feeding improves glucose WITH increased gliosis and BHB has no effect, and androgen deficiency is reversible by central DHT — VA248")
    with (C / "VA248-matris-v184.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA248-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 81)"])
        w.writerow(["target", "mek:hipotalamik_gliosis"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["human_evidence", "38273035 n=306 children MRI; maternal DM yes, maternal HTN no"])
        w.writerow(["reverse_direction", "40741982 TRF improves glucose tolerance WITH increased hypothalamic gliosis"])
        w.writerow(["null_result", "40741982 systemic and ICV BHB changed neither gliosis nor glucose tolerance; MEASUREMENT_ABSENT"])
        w.writerow(["reversibility", "37053049 central DHT prevented androgen-deficiency astrogliosis; male-specific"])
        w.writerow(["human_triad", "no human hypothalamic gliosis + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"hypothalamic gliosis sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
