"""VA241 — 7. KURAL 74. UYGULAMA: mek:FGF21 (26 kenar, 19 kaynak).
  Denetim SIFIRDAN; 19 kaynakli en dusuk mek grubunda FGF21 (son hedef VA226).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    38178259 2024 (J Physiol Anthropol) — INSAN randomize crossover + 2 hafta
             RCT: fruktoz plazma FGF21'i yukseltiyor AMA BAT termogenezini
             AKTIF ETMIYOR -> EVIDENCE + MEASUREMENT_ABSENT.
    40445899 2025 (Am J Physiol Endocrinol Metab) — FARE HFHSD: FGF21-OXT
             sistemi disfonksiyonu; OXT-Klb cKO seker iştahini artirdi
             -> ANIMAL + PARTIAL (HFHSD, obezite kaynakli ters yon) + istah koprusu.
    37729024 2023 (Am J Physiol Endocrinol Metab) — INSAN crossover n=203:
             protein, sukroz kaynakli FGF21 yanitini bastirdi; sukroz≠fruktoz
             ve iştah olcumu yok -> EVIDENCE + PARTIAL.

  -> farkli kaynak 19 -> 22; 7 kenar. K13 on-kayit: scratch/k13-va241.md.
  NOT: K5 aleyhte arama 41287584 (eksogen FGF21'e secici direnc) ve 43039447
       (insan iştah kaniti tutarsiz) sonuclarini getirdi; ikisi de kayit olarak
       incelendi, 38178259'nin insan null sonucuyla ayni kategoriye giriyor.
  NOT: insan+hipotalamus+FGF21+fruktoz+iştah/leptin beslisi acik.
  Dedup uygulanir. Matris v177. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:38178259", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:38178259", "mek:FGF21", "MEASUREMENT_ABSENT"),
    ("PMID:40445899", "mek:FGF21", "ANIMAL_MECHANISM"),
    ("PMID:40445899", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:40445899", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:37729024", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:37729024", "mek:FGF21", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA240-kanonik-v165.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:FGF21")

    with (C / "VA241-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["38178259", "HUMAN young men, crossover + 2-week RCT 2024 (J Physiol Anthropol)",
                    "single fructose load raised plasma FGF21 at 2 h but did NOT activate cold-induced BAT thermography activity; 2-week daily fructose also did not change BAT activity",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT"])
        w.writerow(["40445899", "MOUSE HFHSD + OXT-Klb cKO 2025 (Am J Physiol Endocrinol Metab)",
                    "HFHSD hypersecreted FGF21 but attenuated recombinant FGF21 activation of PVN oxytocin neurons; OXT-specific FGF21 receptor deletion increased preference/appetite for FGF21-inducing simple sugars but not fat, and increased weight gain on HFHSD",
                    "yes - ANIMAL + PARTIAL (reverse direction, HFHSD) + appetite bridge"])
        w.writerow(["37729024", "HUMAN crossover meal study n=203 2023 (Am J Physiol Endocrinol Metab)",
                    "sucrose drink raised postprandial FGF21 iAUC (484 +/- 127 pg/mL*h); sucrose+protein suppressed it (-35 +/- 49); sucrose+fat did not differ from sucrose",
                    "yes - EVIDENCE + PARTIAL (sucrose not fructose, no appetite measured)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA241")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:FGF21")
    genuinely_new = after - before

    with (C / "VA241-kanonik-v166.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA240-matris-v176.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 74: FGF21 19 -> 22 sources; fructose raises human FGF21 without BAT activation (MEASUREMENT_ABSENT), obesity-induced FGF21-oxytocin dysfunction drives sugar appetite in mice, and protein outweighs sucrose in human FGF21 secretion — VA241")
    with (C / "VA241-matris-v177.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA241-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 74)"])
        w.writerow(["target", "mek:FGF21"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "38178259 - fructose raised plasma FGF21 but BAT thermogenesis NOT activated in healthy young men; MEASUREMENT_ABSENT"])
        w.writerow(["reverse_direction", "40445899 - obesity causes FGF21-OXT dysfunction, which then increases sugar appetite; HFHSD not pure fructose"])
        w.writerow(["partial", "37729024 sucrose not fructose and appetite not measured; K12g boundary"])
        w.writerow(["human_evidence", "two human studies but neither measures hypothalamic FGF21 + fructose + appetite/leptin together"])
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
