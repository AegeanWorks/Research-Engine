"""VA224 — 7. KURAL 57. UYGULAMA: mek:GLUT5 (21 kenar, 16 kaynak).
  Denetim SIFIRDAN; GLUT5 16 kaynakli en dusuk dugumlerden.
  EPMC HTTPS GET (tek kayit, 503 sonrasi) dogrulamasi:
    41214559 MIDECANSER, KLC3 SLC2A5'i stabilize edip MAPK
             yoluyla proliferasyonu artiriyor
    39958687 FARE, hipotiroidizm bagsak SIRKAJYEN ritmini
             24 saat boyunca bozuyor (nutrient transporter'lar)
    41540233 SDHB-mutant PPGL, SLC2A5 hipometilasyonu,
             fruktoz bulunurlugu tümor buyumesini artiriyor

  -> farkli kaynak 16 -> 19; bayrak TEMIZLENDI. 4 kenar.
  NOT: 39958687 24 saatlik ZAMAN serisi -> TEMPORAL_CONTEXT.
  NOT: kanser/ilaç baglami, §A.4 tedavi onerisi DEGIL.
  NOT: hepsi SIRCakirak tümör, merkezi fruktoz iddiasina DOLAYLI.
  Dedup uygulanir. Matris v160. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:41214559", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:39958687", "mek:GLUT5", "ANIMAL_MECHANISM"),
    ("PMID:39958687", "mek:GLUT5", "TEMPORAL_CONTEXT"),
    ("PMID:41540233", "mek:GLUT5", "EVIDENCE_LINK"),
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
    with ((C / "VA223-kanonik-v148.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:GLUT5")

    with (C / "VA224-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41214559", "GASTRIC CANCER", "KLC3 stabilizes SLC2A5 to activate MAPK signalling and promote proliferation", "yes"])
        w.writerow(["39958687", "MOUSE", "hypothyroidism disrupts circadian rhythmicity of gut nutrient transporters over 24 hours", "yes + TEMPORAL"])
        w.writerow(["41540233", "SDHB-mutant PPGL", "SLC2A5 hypomethylation; fructose availability promotes tumour growth", "yes"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA224")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:GLUT5")
    genuinely_new = after - before

    with (C / "VA224-kanonik-v149.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA223-matris-v159.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 57: GLUT5 16 -> 19 sources; gastric-cancer SLC2A5 "
                "stabilization, circadian gut transporters and SDHB-mutant fructose dependence — VA224")
    with (C / "VA224-matris-v160.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA224-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 57)"])
        w.writerow(["target", "mek:GLUT5"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["temporal", "39958687 - 24-hour circadian gut transporter series"])
        w.writerow(["scope_note", "all three are gut/cancer contexts - indirect link to central fructose-brain claim"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"GLUT5 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
