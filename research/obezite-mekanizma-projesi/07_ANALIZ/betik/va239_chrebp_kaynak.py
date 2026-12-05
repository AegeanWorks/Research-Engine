"""VA239 — 7. KURAL 72. UYGULAMA: mek:ChREBP (28 kenar, 18 kaynak).
  Denetim SIFIRDAN; 18 kaynakli kalan tek mek dugumu: ChREBP (son hedef VA219/VA233).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    29098321 2018 (Diabetologia) — INSAN meta-analiz n=34748: SSB alimi
             fasting glukoz/insulin ile iliskili AMA 18 ChREBP-FGF21 yolu SNP'si
             bu iliskiyi degistirmedi -> EVIDENCE + MEASUREMENT_ABSENT.
             K12g: SSB, izole fruktoz olcumu degil.
    38532128 2024 (EMBO reports) — hepatosit-spesifik ChREBP KO, HFrD
             gebelikte insuline direnci ve dişi yavruda IR'yi engelledi
             (progesteron-ChREBP dongusu) -> ANIMAL + PARTIAL (cinsiyet, karaciger).
    30225518 2018 (J Comp Physiol A) — GOKUSAGI BALIGI hipotalamusunda
             ChREBP olcumu, glukoz/oleat, yem alimini duzenleyen nopeptitler;
             chrebpalpha mRNA dususu. TUR/KOMPARTMAN disi -> PARTIAL, aktarim YASAK.

  -> farkli kaynak 18 -> 21; 5 kenar. K13 on-kayit: scratch/k13-va239.md.
  NOT: 41408829 (BAT fruktoz alimi ChREBP'den bagimsiz) zaten grafikte (VA181);
       K5 havuzunda cikti ama YENi kaynak sanilmadi — tekrar uretilmedi.
  NOT: insan+hipotalamus+fruktoz+ChREBP+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v175. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:29098321", "mek:ChREBP", "EVIDENCE_LINK"),
    ("PMID:29098321", "mek:ChREBP", "MEASUREMENT_ABSENT"),
    ("PMID:38532128", "mek:ChREBP", "ANIMAL_MECHANISM"),
    ("PMID:38532128", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:30225518", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA238-kanonik-v163.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ChREBP")

    with (C / "VA239-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["29098321", "HUMAN META-ANALYSIS n=34748 2018 (Diabetologia)",
                    "each additional SSB serving associated with higher fasting glucose (beta=0.014 mmol/l, p=1.5e-3) and insulin (beta=0.030 log pmol/l, p=2.0e-10); 18 SNPs in the ChREBP-FGF21 pathway showed NO significant interaction; KLB rs1542423 discovery signal failed replication",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (SSB not isolated fructose)"])
        w.writerow(["38532128", "MOUSE hepatocyte-specific KO 2024 (EMBO reports)",
                    "high-fructose diet plus pregnancy excessively activated hepatic ChREBP, raised progesterone via MTTP and worsened insulin resistance; hepatocyte ChREBP deficiency blocked this in dams and female offspring via the progesterone-ChREBP loop",
                    "yes - ANIMAL_MECHANISM + PARTIAL (sex/pregnancy, liver)"])
        w.writerow(["30225518", "RAINBOW TROUT hypothalamus 2018 (J Comp Physiol A)",
                    "in vivo ICV and in vitro hypothalamic glucose/oleate: chrebpalpha mRNA decreased with both, protein decreased with oleate and increased with glucose; framed as transcription factors associated with food-intake neuropeptides; fish species, fructose not tested",
                    "yes - PARTIAL (cross-species near-miss, no transfer)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA239")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:ChREBP")
    genuinely_new = after - before

    with (C / "VA239-kanonik-v164.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA238-matris-v174.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 72: ChREBP 18 -> 21 sources; human SSB-glycaemia association NOT modified by ChREBP-FGF21 SNPs, hepatocyte knockout blocks fructose-plus-pregnancy IR in females, and a rainbow-trout hypothalamic near-miss kept out of the mammalian node — VA239")
    with (C / "VA239-matris-v175.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA239-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 72)"])
        w.writerow(["target", "mek:ChREBP"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "29098321 - 18 ChREBP-FGF21 pathway SNPs did NOT modify SSB-glycaemia association in n=34748; MEASUREMENT_ABSENT"])
        w.writerow(["partial", "38532128 liver-specific and female/pregnancy context; 30225518 fish hypothalamus, glucose/oleate not fructose"])
        w.writerow(["rejected_duplicate", "41408829 BAT ChREBP-independent fructose uptake already in graph since VA181; not re-counted"])
        w.writerow(["human_evidence", "human genetic association only; no human hypothalamic ChREBP measurement and no appetite/leptin triad"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"ChREBP sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
