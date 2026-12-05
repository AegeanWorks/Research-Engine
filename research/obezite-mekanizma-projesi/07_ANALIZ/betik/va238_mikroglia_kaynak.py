"""VA238 — 7. KURAL 71. UYGULAMA: mek:mikroglia (28 kenar, 18 kaynak).
  Denetim SIFIRDAN; 18 kaynakli kalan mek grubu: mikroglia, ChREBP.
  Hedef: mikroglia (son dogrudan hedef VA220/VA229; insan/koruyucu katman zayif).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    39985299 2025 (FASEB J) — fruktoz, GHSR aracili Il1b/Il6/Tnfalpha artisi;
             GHSR silinmesi yaniti azaltti. IMG immortalize mikroglia hatti ve
             makrofajlar -> IN_VITRO_MECHANISM (ANIMAL_MECHANISM DEGIL) + PARTIAL.
    41418890 2026 (Brain Behav Immun) — INSAN erkek kohortunda fruktoz
             malabsorpsiyonu, plazma LPS/IL8/TNFa ve anksiyete; GLUT5_KO
             farelerde mikroglia-gen ifadesi. INSAN kolu mikroglia olcmiyor
             -> EVIDENCE + PARTIAL + bagirsak-beyin koprusu.
    39535032 2024 (eLife, K5 aleyhte arama) — CXCR3+ recur edilen miyeloid
             hucreler koruyucu; yerlesik CX3CR1+ mikroglia HFD'de minimal
             degisim. MARUZIYET HFD, FRUKTOZ YOK -> PARTIAL, destek degil.

  -> farkli kaynak 18 -> 21; 7 kenar. K13 on-kayit: scratch/k13-va238.md.
  NOT: yeni kenar tipi IN_VITRO_MECHANISM — hucre hatti mekanizmasi hayvan
       mekanizmasi sanilmaz; graf sozlugu genisler.
  NOT: insan+hipotalamus+mikroglia+fruktoz+istah/leptin dortlusu acik.
  Dedup uygulanir. Matris v174. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:39985299", "mek:mikroglia", "IN_VITRO_MECHANISM"),
    ("PMID:39985299", "mek:mikroglia", "PARTIAL_MEASUREMENT"),
    ("PMID:41418890", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:41418890", "mek:mikroglia", "PARTIAL_MEASUREMENT"),
    ("PMID:41418890", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
    ("PMID:39535032", "mek:mikroglia", "ANIMAL_MECHANISM"),
    ("PMID:39535032", "mek:mikroglia", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA237-kanonik-v162.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:mikroglia")

    with (C / "VA238-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["39985299", "IMMORTALIZED MICROGLIA CELL LINE 2025 (FASEB J)",
                    "fructose upregulated GHSR and Il1b/Il6/Tnfalpha in macrophages and IMG microglia; CRISPR GHSR deletion reduced the response; CREB-AKT-NF-kB and p38 MAPK; cell line, not brain tissue in vivo",
                    "yes - IN_VITRO_MECHANISM + PARTIAL"])
        w.writerow(["41418890", "HUMAN MALE COHORT + GLUT5_KO MOUSE 2026 (Brain Behav Immun)",
                    "human fructose malabsorption linked to plasma LPS/IL8/TNFa and STAI anxiety plus gut microbiota shifts; GLUT5_KO male mice on 5% fructose 4 weeks showed anxiety/depression-like behaviour and altered microglia-associated gene expression",
                    "yes - EVIDENCE + PARTIAL + gut-brain bridge"])
        w.writerow(["39535032", "MOUSE 2024 (eLife) - K5 COUNTER-SEARCH",
                    "CX3CR1+ resident microglia changed minimally under HFD; CXCR3+ recruited myeloid cells protective; CXCL10 immunoneutralization increased body mass and lowered energy expenditure, especially females; exposure is HFD, NO fructose",
                    "yes - MECHANISM + PARTIAL (boundary record, not fructose support)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA238")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:mikroglia")
    genuinely_new = after - before

    with (C / "VA238-kanonik-v163.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA237-matris-v173.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 71: microglia 18 -> 21 sources; GHSR-mediated cell-line mechanism, human fructose malabsorption with microglia measured only in GLUT5_KO mice, and HFD protective-direction boundary — VA238")
    with (C / "VA238-matris-v174.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA238-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 71)"])
        w.writerow(["target", "mek:mikroglia"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["new_edge_type", "IN_VITRO_MECHANISM - cell-line mechanism is not ANIMAL_MECHANISM"])
        w.writerow(["human_arm", "41418890 human cohort measures plasma inflammation and anxiety, NOT microglia; microglia genes measured only in GLUT5_KO mice"])
        w.writerow(["boundary", "39535032 HFD not fructose; protective direction logged as PARTIAL, not as fructose support"])
        w.writerow(["human_evidence", "human cohort present but no human hypothalamic microglia + fructose + appetite/leptin triad"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"microglia sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
