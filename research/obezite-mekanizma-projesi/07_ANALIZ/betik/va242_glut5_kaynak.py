"""VA242 — 7. KURAL 75. UYGULAMA: mek:GLUT5 (25 kenar, 19 kaynak).
  Denetim SIFIRDAN; 19 kaynakli en dusuk mek grubunda GLUT5 (son hedef VA224).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    39059468 2024 (Adv Med Sci) — INSAN n=106, duodenal biyopsi: obez
             cocuklarda GLUT5 proteini yukselmis, IR/MS ile iliskili
             -> EVIDENCE + PARTIAL (barsak, kesitsel; hipotalamus yok).
    35806073 2022 (IJMS) — FARE ICV glukoz + SIM-A9 mikroglia: hipotalamik
             Gdnf artti AMA GLUT5 inhibitoru bu etkiyi BLOKE ETMEDI
             -> MEASUREMENT_ABSENT + hipotalamus koprusu (EVIDENCE).
    41224716 2026 (FEBS J) — BARSAGA-ozgu Slc2a5 KO HFF farelerde MASLD
             hasarini azaltti -> ANIMAL + PARTIAL (barsak/karaciger, HFD+fruktoz).

  -> farkli kaynak 19 -> 22; 6 kenar (DNL kenari olcum oldugu icin YAZILMADI). K13 on-kayit: scratch/k13-va242.md.
  NOT: K5 aleyhte aramasi 35806073'u 'GLUT5-independent' sorgusuyla getirdi;
       41408829/40500435/41843684/42519336 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+GLUT5+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v178. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:39059468", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:39059468", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:35806073", "mek:GLUT5", "MEASUREMENT_ABSENT"),
    ("PMID:35806073", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:41224716", "mek:GLUT5", "ANIMAL_MECHANISM"),
    ("PMID:41224716", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA241-kanonik-v166.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:GLUT5")

    with (C / "VA242-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["39059468", "HUMAN children/adolescents n=106 2024 (Adv Med Sci)",
                    "duodenal mucosa biopsies: obese children had higher GLUT5 protein (0.027 +/- 0.009 vs 0.011 +/- 0.006) and the difference tracked insulin resistance and metabolic syndrome; cross-sectional, intestinal compartment",
                    "yes - EVIDENCE + PARTIAL (duodenum not hypothalamus)"])
        w.writerow(["35806073", "MOUSE ICV glucose + SIM-A9 microglia 2022 (IJMS)",
                    "ICV glucose raised hypothalamic Gdnf mRNA without changing Manf; high glucose raised Gdnf in SIM-A9 cells; GLUT5 inhibitor did NOT block the glucose-induced Gdnf increase — GLUT5-independent mechanism",
                    "yes - MEASUREMENT_ABSENT + hypothalamus bridge"])
        w.writerow(["41224716", "MOUSE intestine-specific Slc2a5 KO 2026 (FEBS J)",
                    "high-fat plus 10/25% fructose water for 8 weeks raised intestinal GLUT5 and impaired liver; intestine-specific GLUT5 knockout and 2,5-anhydro-D-mannitol attenuated MASLD liver damage; gut/liver compartment, mixed HFD+fructose",
                    "yes - ANIMAL_MECHANISM + PARTIAL (peripheral)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA242")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:GLUT5")
    genuinely_new = after - before

    with (C / "VA242-kanonik-v167.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA241-matris-v177.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 75: GLUT5 19 -> 22 sources; human duodenal GLUT5 up in obesity (gut-scoped), hypothalamic glucose-induced Gdnf proven GLUT5-independent, and intestine-specific knockout protects liver — VA242")
    with (C / "VA242-matris-v178.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA242-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 75)"])
        w.writerow(["target", "mek:GLUT5"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "35806073 - GLUT5 inhibitor did not block glucose-induced Gdnf in hypothalamic/microglial model; MEASUREMENT_ABSENT"])
        w.writerow(["human_arm", "39059468 duodenal GLUT5 protein higher in obese children; intestinal compartment, cross-sectional"])
        w.writerow(["boundary", "41224716 intestine-specific KO protects liver under HFD+fructose; peripheral, not central appetite evidence"])
        w.writerow(["already_in_graph", "41408829, 40500435, 41843684, 42519336 present in K5/search pool; not re-counted"])
        w.writerow(["human_triad", "no human hypothalamic GLUT5 + fructose + appetite/leptin measurement"])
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
