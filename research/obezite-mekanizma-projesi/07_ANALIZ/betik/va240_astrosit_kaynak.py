"""VA240 — 7. KURAL 73. UYGULAMA: mek:astrosit (24 kenar, 19 kaynak).
  Denetim SIFIRDAN; 19 kaynakli en dusuk mek grubunda astrosit (son hedef VA222).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    25303559 2015 (Mol Nutr Food Res) — SIÇAN + astrosit kultur: fruktoz
             hipotalamik astrogliosis, TLR4/MyD88/NF-kB, HDAC3; POMC/MC4R
             nöron azalmesi -> ANIMAL + POMC-AgRP ve inflamasyon koprusti.
    29596828 2018 (BBRC) — HFD fare + fruktozla uyarilmis astrosit kultur:
             NFATc3 delesyonu iltihap/apoptozu azaltti -> IN_VITRO_MECHANISM
             + PARTIAL (koruyucu yon; in vivo maruziyet HFD, fruktoz degil).
    38199310 2024 (J Nutr Biochem) — maternal HFD, disi yavru hipokampus
             astrositleri: butirat/GPR43↓, TFAM/PGC-1a↓, HDAC4↑ -> ANIMAL
             + bagirsak-beyin koprusu. Hipokampus kompartmani kaydedildi.

  -> farkli kaynak 19 -> 22; 7 kenar. K13 on-kayit: scratch/k13-va240.md.
  NOT: 42936480 (fruktoz+cell-type transkriptom) zaten grafikte (VA174);
       tekrar uretilmedi. Insan astrosit+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v176. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:25303559", "mek:astrosit", "ANIMAL_MECHANISM"),
    ("PMID:25303559", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:25303559", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:29596828", "mek:astrosit", "IN_VITRO_MECHANISM"),
    ("PMID:29596828", "mek:astrosit", "PARTIAL_MEASUREMENT"),
    ("PMID:38199310", "mek:astrosit", "ANIMAL_MECHANISM"),
    ("PMID:38199310", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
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
    with ((C / "VA239-kanonik-v164.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:astrosit")

    with (C / "VA240-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["25303559", "RAT in vivo + ASTROCYTE CULTURE 2015 (Mol Nutr Food Res)",
                    "fructose induced hypothalamic astrogliosis and proinflammatory cytokines via TLR4/MyD88/NF-kB and HDAC3; POMC and MC4R positive neuron reduction; betaine suppressed the pathway",
                    "yes - ANIMAL + POMC/inflammation bridges"])
        w.writerow(["29596828", "MOUSE HFD + FRUCTOSE-STIMULATED ASTROCYTE CULTURE 2018 (BBRC)",
                    "NFATc3 upregulated in HFD hypothalamus and fructose-incubated astrocytes; NFATc3 deletion attenuated inflammatory regulators, NF-kB p65, caspase-3 and p38/JNK; p38 or JNK activation rescued the response",
                    "yes - IN_VITRO_MECHANISM + PARTIAL (protective direction; in vivo exposure HFD)"])
        w.writerow(["38199310", "RAT maternal HFD, FEMALE OFFSPRING 2024 (J Nutr Biochem)",
                    "maternal high-fructose diet lowered plasma butyrate and hippocampal GPR43, TFAM and PGC-1a in adult female offspring; primary hippocampal astrocytes showed suppressed GPR43 and mitochondrial biogenesis/OCR; FOS or butyrate or HDAC4 inhibition reversed",
                    "yes - ANIMAL + gut-brain bridge; hippocampus compartment"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA240")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:astrosit")
    genuinely_new = after - before

    with (C / "VA240-kanonik-v165.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA239-matris-v175.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 73: astrocyte 19 -> 22 sources; fructose-driven hypothalamic astrogliosis writing edges to POMC and inflammation, protective NFATc3 deletion in vitro, and female-specific maternal-fructose hippocampal astrocytes — VA240")
    with (C / "VA240-matris-v176.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA240-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 73)"])
        w.writerow(["target", "mek:astrosit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["bridges", "25303559 -> POMC-AgRP and inflammation; 38199310 -> gut-brain axis"])
        w.writerow(["partial", "29596828 protective NFATc3 deletion, in vivo exposure HFD; 38199310 hippocampus not hypothalamus, female offspring only"])
        w.writerow(["rejected_duplicate", "42936480 already in graph since VA174; not re-counted"])
        w.writerow(["human_evidence", "none - no human astrocyte + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"astrocyte sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
