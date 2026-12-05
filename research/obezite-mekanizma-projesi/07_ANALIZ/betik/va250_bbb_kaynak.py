"""VA250 — 7. KURAL 83. UYGULAMA: mek:BBB (24 kenar, 20 kaynak).
  Denetim SIFIRDAN; 20 kaynakli kalan mek grubunda BBB (son hedef VA221).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    40418654 2025 (Endocrinology) — FARE kronik HFD+: obezite/IR var AMA
             BBB bozulmasi YOK, insulin/leptin/ghrelin tasimasi DEGISMEDI;
             hipotalamusta leptinin lüminal baglanmasi artti
             -> EVIDENCE + MEASUREMENT_ABSENT + leptin koprusu.
    40186867 2025 (Cell Reports) — FARE kisa-sureli HFD: hipotalamik
             endotelde Notch sinyali azaldi, Glut1/glukoz alimi dustu;
             NotchIC geri cevirdi, kaveol/BBB geçirgenligi azaldi
             -> ANIMAL + PARTIAL + hipotalamus koprusu.
    35565849 2022 (Nutrients) — FARE %10 fruktoz + kronik stres: BBB
             ZO-1/claudin-5/okludin azaldi, hipokampal nörogenez geriledi;
             SCFA'lar kurtardi -> ANIMAL + PARTIAL + gut-brain koprusu.

  -> farkli kaynak 20 -> 23; 9 kenar. K13 on-kayit: scratch/k13-va250.md.
  NOT: K5 aleyhte arama 40418654 (BBB null) ve 35565849'i getirdi;
       41873554/33205422 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+BBB+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v186. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:40418654", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:40418654", "mek:BBB", "MEASUREMENT_ABSENT"),
    ("PMID:40418654", "mek:leptin", "EVIDENCE_LINK"),
    ("PMID:40186867", "mek:BBB", "ANIMAL_MECHANISM"),
    ("PMID:40186867", "mek:BBB", "PARTIAL_MEASUREMENT"),
    ("PMID:40186867", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:35565849", "mek:BBB", "ANIMAL_MECHANISM"),
    ("PMID:35565849", "mek:BBB", "PARTIAL_MEASUREMENT"),
    ("PMID:35565849", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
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
    with ((C / "VA249-kanonik-v174.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:BBB")

    with (C / "VA250-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40418654", "MOUSE chronic HFD 2025 (Endocrinology)",
                    "obesity, hyperinsulinaemia, fatty liver without hyperglycaemia; sucrose and albumin vascular markers showed NO BBB disruption and insulin/leptin/ghrelin transport was unchanged; leptin luminal binding increased in hypothalamus but decreased elsewhere",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT + leptin bridge"])
        w.writerow(["40186867", "MOUSE short-term HFD 2025 (Cell Reports)",
                    "rapid Notch downregulation in hypothalamic endothelial cells reduced Glut1 and glucose uptake; NotchIC restored them, reduced caveola formation and BBB permeability, lowered hypothalamic insulin transport and improved systemic insulin sensitivity",
                    "yes - ANIMAL + PARTIAL + hypothalamus bridge"])
        w.writerow(["35565849", "MOUSE 10% fructose + chronic stress 2022 (Nutrients)",
                    "high-fructose diet plus stress reduced BBB ZO-1, claudin-5 and occludin and hippocampal neurogenesis; gut-derived short-chain fatty acids rescued BBB damage, microglial activation and depressive-like behaviour",
                    "yes - ANIMAL + PARTIAL (stress interaction) + gut-brain bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA250")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:BBB")
    genuinely_new = after - before

    with (C / "VA250-kanonik-v175.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA249-matris-v185.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 83: BBB 20 -> 23 sources; obesity without hyperglycaemia leaves BBB and hormone transport intact, hypothalamic Notch controls acute barrier glucose uptake, and fructose-plus-stress barrier damage is SCFA-rescued — VA250")
    with (C / "VA250-matris-v186.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA250-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 83)"])
        w.writerow(["target", "mek:BBB"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "40418654 HFD obesity/insulin resistance without hyperglycaemia: NO BBB disruption and unchanged insulin/leptin/ghrelin transport; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "40418654 -> leptin; 40186867 -> hypothalamus; 35565849 -> gut-brain axis"])
        w.writerow(["partial", "40186867 short-term dietary transition; 35565849 fructose-plus-stress interaction"])
        w.writerow(["human_triad", "no human hypothalamic BBB + fructose + appetite/leptin measurement"])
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
