"""VA281 — 7. KURAL 114. UYGULAMA: mek:BBB (32 kenar, 25 kaynak).
  Denetim SIFIRDAN; 23/24 katmanlari temizlendi, 25-kaynak katmaninda BBB.
  Hedef BBB (son doğrudan hedef VA267).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    42322577 2026 (Cell Mol Biol) — Sican 12 ay HSD/HFD: ikisi de merkezi
             obezite, BBB gecirgenligi ve bellek bozuklugu yaratti AMA
             ZO-1/Occludin degismedi; Aβ sadece HFD'de artti
             -> EVIDENCE + MEASUREMENT_ABSENT + PARTIAL + hipokampus.
    40790693 2025 (Food Res Int) — Sican HF obezite: hipotalamik MFSD2a
             ARTTI (ARK/PVN'de), i.c.v TNFα/palmitat degistirmedi, w3 yagi
             santral biyoerisebilirligi etkilemedi
             -> EVIDENCE + MEASUREMENT_ABSENT + PARTIAL + hipotalamus.
    42248472 2026 (Biochem Pharmacol) — In-vitro BBB (endotel/astrosit/
             mikroglia): OEA claudin-5'ı stabilize edip gecirgenligi onledi;
             PPAR-α antagonisti etkiyi blokladi; astrosit MMP2 salimi azaldi
             -> EVIDENCE + PARTIAL + KORUYUCU + astrosit/mikroglia koprusti.

  -> farkli kaynak 25 -> 28; 12 kenar. K13 on-kayit: scratch/k13-va281.md.
  NOT: K5 aleyhte arama 42322577 (TJ degismedi), 40790693 (TNFα/palmitat
       etkilemedi) ve 42248472'yi (koruyucu OEA) getirdi; zaten grafikteki
       40418654 (BBB/hormon tasimasi degismedi) ayni yonde. 40186867,
       40904345 zaten grafikte. Derlemeler elendi.
  NOT: insan+hipotalamus+BBB+fruktoz+iştah/leptin beslisi acik; BBB
       gecirgenligi hayvan/in-vitro, fruktoz dogrudan olcumlu degil.
  Dedup uygulanir. Matris v217. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42322577", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:42322577", "mek:BBB", "MEASUREMENT_ABSENT"),
    ("PMID:42322577", "mek:BBB", "PARTIAL_MEASUREMENT"),
    ("PMID:42322577", "mek:hipokampus", "EVIDENCE_LINK"),
    ("PMID:40790693", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:40790693", "mek:BBB", "PARTIAL_MEASUREMENT"),
    ("PMID:40790693", "mek:BBB", "MEASUREMENT_ABSENT"),
    ("PMID:40790693", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:42248472", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:42248472", "mek:BBB", "PARTIAL_MEASUREMENT"),
    ("PMID:42248472", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:42248472", "mek:mikroglia", "EVIDENCE_LINK"),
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
    with ((C / "VA280-kanonik-v205.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:BBB")

    with (C / "VA281-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42322577", "RAT 12-month high-sucrose vs high-fat diet 2026 (Cell Mol Biol)",
                    "both diets induced central obesity, BBB permeability and spatial-memory deficits, but ZO-1 and occludin were unchanged; hippocampal Abeta accumulated only in the high-fat group with LRP1 downregulation",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (tight junctions unchanged) + PARTIAL + hippocampus bridge"])
        w.writerow(["40790693", "MOUSE high-fat obese, hypothalamic MFSD2a 2025 (Food Res Int)",
                    "hypothalamic MFSD2a omega-3 transporter increased with HF obesity (arcuate and paraventricular nuclei); i.c.v. TNFalpha or palmitate did not alter it and omega-3 oil did not change central bioaccessibility",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no cytokine/palmitate effect) + PARTIAL + hypothalamus bridge"])
        w.writerow(["42248472", "IN-VITRO human BBB co-culture, OEA 2026 (Biochem Pharmacol)",
                    "LPS plus palmitic acid raised permeability and inflammatory responses; OEA claudin-5 stabilisation prevented permeability via PPAR-alpha, and PPAR-alpha antagonist blocked the effect; astrocytic MMP2 release was reduced",
                    "yes - EVIDENCE + PARTIAL (protective direction) + astrocyte/microglia bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA281")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:BBB")
    genuinely_new = after - before

    with (C / "VA281-kanonik-v206.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA280-matris-v216.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 114: BBB 25 -> 28 sources; diet-induced BBB permeability without tight-junction changes, obesity raises hypothalamic MFSD2a while cytokines do not, and OEA preserves barrier integrity via claudin-5/PPAR-alpha — VA281")
    with (C / "VA281-matris-v217.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA281-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 114)"])
        w.writerow(["target", "mek:BBB"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "42322577 BBB permeability rose without ZO-1/occludin changes; 40790693 TNFalpha/palmitate did not alter MFSD2a; both MEASUREMENT_ABSENT"])
        w.writerow(["protective_direction", "42248472 OEA prevented permeability via claudin-5/PPAR-alpha; antagonist blocked the effect"])
        w.writerow(["bridges", "42322577 -> hippocampus (Abeta); 40790693 -> hypothalamus (MFSD2a); 42248472 -> astrocyte and microglia co-culture"])
        w.writerow(["already_in_graph", "40418654, 40186867, 40904345 present; not re-counted"])
        w.writerow(["human_triad", "animal and in-vitro; no human hypothalamic BBB + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"BBB sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
