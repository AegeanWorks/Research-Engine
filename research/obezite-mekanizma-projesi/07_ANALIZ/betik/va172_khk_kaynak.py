"""VA172 — 7. KURAL 5. UYGULAMA: mek:KHK (11 kenar, 7 kaynak).
  EPMC core abstract dogrulamasi, 6 YENI kaynak:
    33621267 INSAN UK Biobank, KHK varyantlari; coklu karsilastirma
             sonrasi 'az istatistiksel/klinik fark' -> OLUMUSUZ
             -> PARTIAL_MEASUREMENT (insan genetigi KHK iddiasini SINIRLIYOR)
    40260383 DERLEME, KHK-C inhibitorleri, PF-06835919 faz II
    40789968 DERLEME (2025), HIF-1a -> kardiyak KHK-C, CKM sendromu
    37907746 FARE, db/db, serebral ENDOJEN fruktoz KHK-bagimli mikroglia
             metabolizmasi bilis bozuklugunu suruyor (grafte ZATEN VAR,
             ama KHK dugumune kenari YOK -> meşru yeni kaynak)
    40116750 INSAN karaciger kesitleri + fare, mannoz fruktoz
             metabolizmasini ve MASH fibrozunu azaltiyor
    41019116 Drosophila/fare, AS-IV KHK Asn261/Ala226'yi hedefliyor

  RET: 42178306 (F1P/MPI, HCC) dogrulandi ama KHK sadece gecisli gecti.
  -> farkli kaynak 7 -> 13; bayrak TEMIZLENDI. 7 kenar.
  Dedup uygulanir. Matris v108. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:33621267", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:40260383", "mek:KHK", "REVIEW_LINK"),
    ("PMID:40789968", "mek:KHK", "REVIEW_LINK"),
    ("PMID:37907746", "mek:KHK", "FULLTEXT_VERIFIED"),
    ("PMID:40116750", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:41019116", "mek:KHK", "ANIMAL_MECHANISM"),
    ("PMID:37907746", "mek:mikroglia", "FULLTEXT_VERIFIED"),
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
    with ((C / "VA171-kanonik-v96.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:KHK")

    with (C / "VA172-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["33621267", "HUMAN UK Biobank", "KHK loss-of-function variants; few significant cardiometabolic differences after multiple-comparison adjustment -> NULL", "yes (PARTIAL_MEASUREMENT)"])
        w.writerow(["40260383", "REVIEW", "KHK-C inhibitors; PF-06835919 phase II reduced liver fat and improved insulin sensitivity", "yes"])
        w.writerow(["40789968", "REVIEW", "HIF-1alpha induces cardiac KHK-C in ischaemia; CKM syndrome", "yes"])
        w.writerow(["37907746", "MOUSE", "db/db mice: cerebral endogenous fructose metabolism via KHK in microglia drives cognitive dysfunction; already full-text read in earlier VA", "yes (FULLTEXT_VERIFIED)"])
        w.writerow(["40116750", "HUMAN SLICES + MOUSE", "mannose reduces fructose metabolism and reverses MASH fibrosis in human precision-cut liver slices and murine models", "yes"])
        w.writerow(["41019116", "DROSOPHILA/MOUSE", "astragaloside IV directly inhibits KHK at Asn261/Ala226; prevents fructose-induced intestinal stem-cell senescence", "yes"])
        w.writerow(["42178306", "MOUSE/HUMAN HCC", "F1P inhibits MPI in HCC; KHK mentioned only in passing", "NO - not attached"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA172")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:KHK")
    genuinely_new = after - before

    with (C / "VA172-kanonik-v97.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA171-matris-v107.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 5: KHK 7 -> 13 sources, including first HUMAN genetics "
                "constraint (null cardiometabolic association, PARTIAL_MEASUREMENT) and fulltext cerebral "
                "endogenous-fructose record — VA172")
    with (C / "VA172-matris-v108.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA172-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 5)"])
        w.writerow(["target", "mek:KHK"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 7])
        w.writerow(["human_constraint", "33621267 - KHK variants show few significant cardiometabolic differences (null)"])
        w.writerow(["fulltext_reuse", "37907746 - already fulltext read; new KHK edge added, not a new paper"])
        w.writerow(["not_attached", "42178306 - KHK only in passing"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"KHK sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
