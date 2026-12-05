"""VA343 — 7. KURAL 176. UYGULAMA: mek:FGF21 (60 kenar, 35 kaynak).
  Denetim SIFIRDAN; 35-kaynak katmaninda FGF21 (alfabetik ilk; son
  hedef VA324'te 32→35 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42100018 2026 (Food Sci Nutr) — Pachymic acid NAFLD'de FGF21/
             FGFR1'i artirdi, p38MAPK'yi azaltti; FGF21 nötralizasyonu
             etkiyi GERI ALDI -> ANIMAL + PARTIAL (KARŞI-YÖN) + DNL.
    42664385 2026 (J Physiol) — Fgf21/Klb KO: protein kisitlamasinin
             anti-senesans etkisi ortadan kalkti; yüksek protein
             senesansi artirdi, ekzojen FGF21 iyilestirdi -> ANIMAL +
             PARTIAL + AMPK + KARŞI-YÖN.
    42419174 2026 (Redox Biol) — Olanzapin hipotalamik JNK1 → vagus →
             karaciger JNK ↓FGF21 → kas insülin direnci; karaciger
             FGF21 artışi KASI korudu AMA KARACIGERI KORUMADI
             -> ANIMAL + PARTIAL + hipotalamus + KARŞI-YÖN.

  -> farkli kaynak 35 -> 38; 12 kenar. K13 on-kayit: scratch/k13-va343.md.
  NOT: K5 aleyhte arama 42100018 (FGF21 nötralizasyonu etkiyi silmedi?
       silip geri aldi), 42664385 (yüksek protein senesansi artirdi),
       42419174 (FGF21 kası korudu karacigeri korudu?) getirdi;
       43056432/42957849/42461584/41538425/42570698/41638650/
       41920739 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+FGF21+fruktoz+iştah/leptin beslisi acik;
       fare karaciger/adipoz/hipotalamus; fruktoz aynı protokolde yok
       (K12e korundu).
  Dedup uygulanir. Matris v278→v279. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42100018", "mek:FGF21", "ANIMAL_MECHANISM"),
    ("PMID:42100018", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:42100018", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:42100018", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:42664385", "mek:FGF21", "ANIMAL_MECHANISM"),
    ("PMID:42664385", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:42664385", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:42664385", "mek:AMPK", "EVIDENCE_LINK"),
    ("PMID:42419174", "mek:FGF21", "ANIMAL_MECHANISM"),
    ("PMID:42419174", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:42419174", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:42419174", "mek:hipotalamus", "EVIDENCE_LINK"),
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
    with ((C / "VA342-kanonik-v267.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:FGF21")

    with (C / "VA343-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42100018", "HUMAN HepG2 cells and MOUSE high-fat-diet NAFLD, pachymic acid 2026 (Food Sci Nutr)",
                    "pachymic acid reduced lipid accumulation, raised FGF21/FGFR1 and lowered p38 MAPK phosphorylation; neutralising FGF21 abolished the inhibition of p38 MAPK, and in-vivo liver lipid and injury improved",
                    "yes - EVIDENCE + ANIMAL_MECHANISM + PARTIAL (counter-direction via neutralisation) + DNL bridge"])
        w.writerow(["42664385", "MOUSE Fgf21 and Klb loss-of-function with protein restriction 2026 (J Physiol)",
                    "adipocyte FGF21-KLB signalling was indispensable for the anti-senescence effects of protein restriction, preserving mitochondrial integrity and NAD+ through AMPK; high-protein feeding induced senescence and dysfunction that exogenous FGF21 mitigated",
                    "yes - ANIMAL_MECHANISM + PARTIAL (counter-direction, high-protein) + AMPK bridge"])
        w.writerow(["42419174", "MOUSE intraperitoneal/intrahypothalamic olanzapine with JNK1, vagotomy and hepatic FGF21 2026 (Redox Biol)",
                    "olanzapine caused systemic insulin resistance through hypothalamic JNK1, vagal activation of hepatic JNK and suppressed hepatic Fgf21; hepatic FGF21 overexpression protected skeletal muscle but not liver, while PTP1B deficiency protected against all impairments",
                    "yes - ANIMAL_MECHANISM + PARTIAL (tissue-specific rescue) + hypothalamus bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA343")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:FGF21")
    genuinely_new = after - before

    with (C / "VA343-kanonik-v268.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA342-matris-v278.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 176: FGF21 35 -> 38 sources; hepatic FGF21/FGFR1 mediates pachymic-acid effects on fatty liver, adipose FGF21-KLB couples protein restriction to NAD+/AMPK anti-senescence, and hypothalamic JNK1 suppresses hepatic FGF21 to drive muscle insulin resistance — VA343")
    with (C / "VA343-matris-v279.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA343-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 176)"])
        w.writerow(["target", "mek:FGF21"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "42100018 FGF21 neutralisation abolished the effect; 42664385 high-protein feeding induced senescence; 42419174 FGF21 rescue protected muscle but not liver"])
        w.writerow(["bridges", "42100018 -> DNL; 42664385 -> AMPK; 42419174 -> hypothalamus"])
        w.writerow(["already_in_graph", "43056432, 42957849, 42461584, 41538425, 42570698, 41638650, 41920739 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human hepatoma cells and mouse liver/adipose/hypothalamus; no hypothalamic FGF21 + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"FGF21 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
