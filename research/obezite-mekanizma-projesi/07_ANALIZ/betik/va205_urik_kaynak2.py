"""VA205 — 7. KURAL 38. UYGULAMA: mek:ürik_asit (17 kenar, 13 kaynak).
  Denetim SIFIRDAN; ürik_asit 13 kaynakli en dusuk dugum.
  EPMC HTTPS GET (tek kayit; toplu sorgu 503 verdi) dogrulamasi:
    42190810 DERLEME multi-omik, ürik asidin aktif rolü:
             endotel disfonksiyonu, oksidatif stres, iltihap,
             insulin direnci, RAAS
    42688589 SISTEMATIK DERLEME, CKD'de ürik asit MARKER mi
             yoksa DEGISTIRILEBILIR SURUCU mu belirsiz
             -> KARSI/kisitlayici, PARTIAL_MEASUREMENT
    42078997 INSAN n=44.609, gebelik <20 hafta SUA ve GDM,
             multicenter kohort + Mendelian randomizasyon

  -> farkli kaynak 13 -> 16; bayrak TEMIZLENDI. 4 kenar.
  NOT: 42688589 nedensellik belirsizligini kaydediyor —
       'ürik asit azaltma' iddiasini sinirliyor.
  NOT: 42078997 GDM, fruktoz degil; ama insan SUA kaniti.
  Dedup uygulanir. Matris v141. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:42190810", "mek:ürik_asit", "REVIEW_LINK"),
    ("PMID:42688589", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
    ("PMID:42078997", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:42078997", "mek:ürik_asit", "TEMPORAL_CONTEXT"),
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
    with ((C / "VA204-kanonik-v129.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ürik_asit")

    with (C / "VA205-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42190810", "REVIEW", "multi-omics: uric acid active role in endothelial dysfunction, oxidative stress, inflammation, insulin resistance, RAAS", "yes"])
        w.writerow(["42688589", "SYSTEMATIC REVIEW", "CKD: uric acid as risk marker OR modifiable driver remains uncertain - causal ambiguity", "yes - PARTIAL"])
        w.writerow(["42078997", "HUMAN (44609)", "multicenter cohort: serum uric acid before 20 weeks gestation and GDM, plus Mendelian randomization", "yes + TEMPORAL"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA205")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:ürik_asit")
    genuinely_new = after - before

    with (C / "VA205-kanonik-v130.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA204-matris-v140.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 38: urate 13 -> 16 sources; causal-ambiguity review as "
                "PARTIAL and a 44,609-woman cohort with first-trimester timing — VA205")
    with (C / "VA205-matris-v141.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA205-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 38)"])
        w.writerow(["target", "mek:ürik_asit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["human_record", "42078997 - 44,609 women, serum urate before 20 weeks gestation"])
        w.writerow(["partial", "42688589 - urate as marker vs modifiable driver unresolved"])
        w.writerow(["retrieval_note", "EPMC bulk query returned HTTP 503; single-record GET used and logged"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"urate sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
