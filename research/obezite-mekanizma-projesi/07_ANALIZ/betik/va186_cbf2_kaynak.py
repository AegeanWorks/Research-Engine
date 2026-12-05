"""VA186 — 7. KURAL 19. UYGULAMA: mek:CBF (13 kenar, 8 kaynak).
  DUZELTME: VA185'te '>=8 esigindeki tum dugumler temizlendi'
  iddiasi YANLISTI — kendi denetim ciktiisi CBF'yi 8 kaynakla
  gosteriyordu. Kural yeniden calistirildi.

  EPMC core abstract dogrulamasi, 4 YENI kaynak — hepsi CBF:
    41057689 INSAN ergen T1D, klamp+fMRI+ASL; hipoglisemi/
             hiperglisemi oncesi-sonrasinda CBF degisimi
    41978122 INSAN n=15, egzersiz + intranasal insülin,
             pCASL CBF accumbens/talamus/amigdala, iştah VAS
    41439617 INSAN n=15, tek egzersiz, ac CBF + beyin insülin
             duyarliligi, kilolu/bozuk glukoz toleransi
    42723264 INSAN n=23 APOE4, 4 HAFTA rapamisin, CBF artti
             (pilot, acik etiketli tek kol -> kisitli)

  -> farkli kaynak 8 -> 12; bayrak TEMIZLENDI. 5 kenar.
  NOT: 41978122 ve 41439617 ayni laboratuvarin iki ayri
       kucuk pilotu olabilir — kaynak kimligi korundu,
       bagimsizlik varsayilmadi.
  Dedup uygulanir. Matris v122. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:41057689", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:41057689", "mek:CBF", "TEMPORAL_CONTEXT"),
    ("PMID:41978122", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:41439617", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:42723264", "mek:CBF", "EVIDENCE_LINK"),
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
    with ((C / "VA185-kanonik-v110.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CBF")

    with (C / "VA186-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41057689", "HUMAN adolescents", "hyperinsulinaemic clamp + ASL fMRI: CBF before, during and after hypo- and hyperglycaemia", "yes + TEMPORAL"])
        w.writerow(["41978122", "HUMAN (15)", "exercise + intranasal insulin; pCASL CBF in accumbens, thalamus, amygdala; appetite VAS", "yes"])
        w.writerow(["41439617", "HUMAN (15)", "single exercise bout; fasting CBF and brain insulin sensitivity in adults with excess weight and impaired glucose tolerance", "yes"])
        w.writerow(["42723264", "HUMAN (23)", "4-week low-dose rapamycin pilot in APOE4 carriers; CBF increased", "yes - scope limited (single-arm pilot)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA186")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CBF")
    genuinely_new = after - before

    with (C / "VA186-kanonik-v111.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA185-matris-v121.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 19: CBF 8 -> 12 sources; correction - rule was NOT "
                "exhausted (audit showed 8-source nodes) — VA186")
    with (C / "VA186-matris-v122.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA186-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 19)"])
        w.writerow(["target", "mek:CBF"])
        w.writerow(["correction", "VA185 claimed all >=8 nodes cleared - FALSE, audit showed CBF at 8 sources"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 4])
        w.writerow(["human_records", "all four - 41057689, 41978122, 41439617, 42723264"])
        w.writerow(["scope_limit", "42723264 single-arm pilot; 41978122 and 41439617 may share a lab, source identity preserved"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"CBF sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
