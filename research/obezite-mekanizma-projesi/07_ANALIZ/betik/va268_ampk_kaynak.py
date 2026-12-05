"""VA268 — 7. KURAL 101. UYGULAMA: mek:AMPK (32 kenar, 23 kaynak).
  Denetim SIFIRDAN; 23 kaynakli mek grubunda AMPK (son hedef VA257/VA249).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    21115336 2011 (J Nutr Biochem) — FARE %10 fruktoz 14 gun: AMPK
             aktivitesi SADECE DISILERDE artti (AMP/ATP ve fruktokinaz
             induksiyonu), erkeklerde degil -> ANIMAL + PARTIAL + KHK
             koprusu.
    27669115 2016 (Birth Defects Res B) — INSAN HepG2: fruktoz
             hucre ici TG'yi azaltti, AMPK/ACC fosforilasyonunu artirdi
             SADECE plasental laktogen varliginda -> EVIDENCE + PARTIAL
             + ACC koprusu.
    33879516 2021 (BMJ Open Diabetes Res Care) — FARE ICV SGLT2
             inhibitorleri yeme alimini artirdi, lateral hipotalamusta
             AMPK fosfo ve c-fos artti -> ANIMAL + istah/hipotalamus
             koprusti (fruktoz degil).

  -> farkli kaynak 23 -> 26; 9 kenar. K13 on-kayit: scratch/k13-va268.md.
  NOT: K5 aleyhte arama 21115336 (cinsiyet) ve 27669115'i getirdi;
       43103266/41525196/39922455 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+AMPK+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v204. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:21115336", "mek:AMPK", "ANIMAL_MECHANISM"),
    ("PMID:21115336", "mek:AMPK", "PARTIAL_MEASUREMENT"),
    ("PMID:21115336", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:27669115", "mek:AMPK", "EVIDENCE_LINK"),
    ("PMID:27669115", "mek:AMPK", "PARTIAL_MEASUREMENT"),
    ("PMID:27669115", "mek:ACC", "EVIDENCE_LINK"),
    ("PMID:33879516", "mek:AMPK", "ANIMAL_MECHANISM"),
    ("PMID:33879516", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:33879516", "mek:hipotalamus", "EVIDENCE_LINK"),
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
    with ((C / "VA267-kanonik-v192.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:AMPK")

    with (C / "VA268-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["21115336", "RAT 10% fructose 14 days 2011 (J Nutr Biochem)",
                    "fructose induced hepatic AMPK activity only in females via fructokinase induction and raised AMP/ATP ratio; females showed hyperinsulinaemia and altered glucose tolerance, males a different pattern",
                    "yes - ANIMAL + PARTIAL (sex-specific) + KHK bridge"])
        w.writerow(["27669115", "HUMAN HepG2 cells 2016 (Birth Defects Res B)",
                    "fructose reduced intracellular triacylglycerol and increased AMPK and ACC phosphorylation concentration-dependently ONLY in the presence of placental lactogen, not without it",
                    "yes - EVIDENCE + PARTIAL (hormone-dependent in vitro) + ACC bridge"])
        w.writerow(["33879516", "RAT ICV SGLT2 inhibitors 2021 (BMJ Open Diabetes Res Care)",
                    "central tofogliflozin/dapagliflozin/empagliflozin robustly increased food intake and raised AMPK phosphorylation and c-fos in lateral hypothalamus; systemic dosing had no such effect; liraglutide suppressed it",
                    "yes - ANIMAL + appetite and hypothalamus bridges (SGLT2i, not fructose)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA268")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:AMPK")
    genuinely_new = after - before

    with (C / "VA268-kanonik-v193.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA267-matris-v203.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 101: AMPK 23 -> 26 sources; fructose activates hepatic AMPK only in females via KHK, HepG2 AMPK/ACC response requires placental lactogen, and central SGLT2 inhibition raises intake via lateral-hypothalamic AMPK — VA268")
    with (C / "VA268-matris-v204.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA268-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 101)"])
        w.writerow(["target", "mek:AMPK"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["partial", "21115336 female-only hepatic AMPK activation; 27669115 hormone-dependent HepG2 response"])
        w.writerow(["bridges", "21115336 -> KHK; 27669115 -> ACC; 33879516 -> appetite and hypothalamus"])
        w.writerow(["already_in_graph", "43103266, 41525196, 39922455 present; not re-counted"])
        w.writerow(["human_triad", "human HepG2 only; no hypothalamic AMPK + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"AMPK sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
