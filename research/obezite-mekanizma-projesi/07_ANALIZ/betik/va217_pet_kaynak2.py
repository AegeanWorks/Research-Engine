"""VA217 — 7. KURAL 50. UYGULAMA: mek:PET_beyin_metabolizma (18 kenar, 15 kaynak).
  Denetim SIFIRDAN; PET dugumu 15 kaynakli en dusuk dugumlerden.
  EPMC HTTPS GET (tek kayit) dogrulamasi, 3 YENI kaynak:
    42269969 INSAN n=461 PESA, DNL biyomarkeri palmitoleik asit
             ve serebral glukoz hipometabolizmasi -> DNL KOPRUSU
    42103919 INSAN n=54, eszamanli PET/fMRI T2DM+MCI
    41938118 INSAN n=54, ayni kohort (T2DM+MCI PET/fMRI)
             -> PAYLASIMLI KOHORT UYARISI (VA191 gibi)

  -> farkli kaynak 15 -> 18; bayrak TEMIZLENDI. 5 kenar.
  NOT: 42103919 ve 41938118 MUHTEMELEN AYNI n=54 kohortu —
       PMID ayri yayin, BAGIMSIZ ORNEKLEM garantisi DEGIL.
       Graf ikisini ayri tutuyor ama uyarı kaydedildi.
  NOT: 42269969 DNL dugumune de kenar yaziyor (yerel hedef,
       kuresel etki).
  Dedup uygulanir. Matris v153. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:42269969", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:42269969", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:42103919", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:41938118", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:42103919", "mek:RS_fMRI", "EVIDENCE_LINK"),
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
    with ((C / "VA216-kanonik-v141.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:PET_beyin_metabolizma")

    with (C / "VA217-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42269969", "HUMAN (461)", "PESA cohort: circulating palmitoleic acid (DNL biomarker) vs cerebral glucose hypometabolism", "yes - PET and DNL nodes"])
        w.writerow(["42103919", "HUMAN (54)", "simultaneous PET/fMRI: separate and synergistic effects of T2DM and MCI on cerebral metabolism", "yes - PET and RS-fMRI nodes"])
        w.writerow(["41938118", "HUMAN (54)", "hybrid PET/fMRI in T2DM and MCI - LIKELY SAME COHORT as 42103919", "yes - shared-cohort warning logged"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA217")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:PET_beyin_metabolizma")
    genuinely_new = after - before

    with (C / "VA217-kanonik-v142.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA216-matris-v152.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 50: brain PET 15 -> 18 sources; DNL-biomarker link, "
                "simultaneous PET/fMRI, with shared-cohort warning on two papers — VA217")
    with (C / "VA217-matris-v153.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA217-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 50)"])
        w.writerow(["target", "mek:PET_beyin_metabolizma"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["cross_node", "42269969 writes to PET and DNL; 42103919 to PET and RS-fMRI"])
        w.writerow(["shared_cohort", "42103919 and 41938118 likely same n=54 T2DM/MCI cohort - PMID distinct, sample not independent"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"PET sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
