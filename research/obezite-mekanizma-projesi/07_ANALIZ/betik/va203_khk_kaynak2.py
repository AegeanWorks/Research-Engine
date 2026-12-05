"""VA203 — 7. KURAL 36. UYGULAMA: mek:KHK (17 kenar, 13 kaynak).
  Denetim SIFIRDAN; KHK 13 kaynakli en dusuk grubun biri.
  EPMC HTTPS GET ile core abstract dogrulamasi, 3 YENI kaynak:
    40358849 INSAN n=65, ILK INSAN KHK inhibitörü LY3522348
             faz 1 SAD/MAD, güvenlik/PK/PD -> mekanizma,
             §A.4 tedavi onerisi DEGIL
    39418102 FARE, KHK KNOCKDOWN vs INHIBITOR ayrışıyor:
             siRNA DNL'yi azaltiyor, inhibitör FAO'yu artiriyor
             -> KARŞIK/ayırıcı sonuç, PARTIAL_MEASUREMENT
    37892451 FARE, fruktokinaz eksikligi BENIGN/tercih edilir;
             HFI'da endojen fruktoz poliyol yoluyla üretiliyor

  -> farkli kaynak 13 -> 16; bayrak TEMIZLENDI. 4 kenar.
  NOT: 39418102 ayni hedefe iki müdahalenin FARKLI mekanizma
       kullanmasi -> tek bir "KHK baskilanmasi" anlatisi yanlis.
  Dedup uygulanir. Matris v139. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:40358849", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:39418102", "mek:KHK", "ANIMAL_MECHANISM"),
    ("PMID:39418102", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:37892451", "mek:KHK", "EVIDENCE_LINK"),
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
    with ((C / "VA202-kanonik-v127.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:KHK")

    with (C / "VA203-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40358849", "HUMAN (65)", "first-in-human phase 1 KHK inhibitor LY3522348: safety, PK, PD", "yes - mechanism, not therapy advice"])
        w.writerow(["39418102", "MOUSE", "KHK knockdown vs inhibitor DIVERGE: siRNA decreases DNL, inhibitor increases fatty-acid oxidation", "yes - ANIMAL + PARTIAL"])
        w.writerow(["37892451", "MOUSE", "fructokinase deficiency benign/desirable; in HFI endogenous fructose from polyol pathway drives liver disease", "yes"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA203")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:KHK")
    genuinely_new = after - before

    with (C / "VA203-kanonik-v128.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA202-matris-v138.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 36: KHK 13 -> 16 sources; first-in-human inhibitor, "
                "knockdown-vs-inhibition divergence, benign fructokinase deficiency — VA203")
    with (C / "VA203-matris-v139.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA203-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 36)"])
        w.writerow(["target", "mek:KHK"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["human_record", "40358849 - first-in-human KHK inhibitor phase 1"])
        w.writerow(["divergence", "39418102 - knockdown vs inhibitor use different mechanisms, stored as PARTIAL"])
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
