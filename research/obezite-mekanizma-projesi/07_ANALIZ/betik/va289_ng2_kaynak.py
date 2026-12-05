"""VA289 — 7. KURAL 122. UYGULAMA: mek:NG2_glia (37 kenar, 26 kaynak).
  Denetim SIFIRDAN; 26-kaynak katmaninda NG2_glia (son dogrudan hedef VA272).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    42062598 2026 (Nat Neurosci) — Glukoz dalgalanmalari ve vaskularizasyon
             OPC proliferasyonunu ACLY/histon asetilasyonuyla düzenledi;
             Acly silinmesi OPC sayisini azaltti AMA OL farklilasmasi
             telafi edici asetil-KoA yollariyla SURDU
             -> EVIDENCE + MEASUREMENT_ABSENT + PARTIAL (metabolik katman).
    42185310 2026 (Nat Commun) — Medial amigdalada Gad1+ NG2 glia GABA'si
             empati-benzeri davranisi düzenledi; NG2 ablasyonu veya Gad1 KO
             inhibe edici iletimi azaltip allogrooming'i ARTIRDI
             -> EVIDENCE + PARTIAL + KORUYUCU/karsi-yon.
    41331743 2026 (Glia) — Hipokampus ve serebellum NG2 glia AMPAR'lari
             farkli; hipokampusta kucuk EPSC, serebellumda buyuk EPSC,
             Ca2+-gecirgen altbirim/presinaptik salim farklari
             -> EVIDENCE + PARTIAL + hipokampus koprusu.

  -> farkli kaynak 26 -> 29; 8 kenar. K13 on-kayit: scratch/k13-va289.md.
  NOT: K5 aleyhte arama 42062598 (farklilasma telafi edildi), 42185310
       (ablasyon davranisi artirdi) ve 41331743'ü (bolge farki) getirdi;
       42773558/42742406/41331284/41801572/38802591/39043444/37686294/
       39325695/41957643 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+NG2+fruktoz+iştah/leptin beslisi acik; glukoz
       olcumu fruktoz degil, merkezi hipotalamus yok (K12e korundu).
  Dedup uygulanir. Matris v225. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42062598", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:42062598", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:42062598", "mek:NG2_glia", "MEASUREMENT_ABSENT"),
    ("PMID:42185310", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:42185310", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:41331743", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:41331743", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:41331743", "mek:hipokampus", "EVIDENCE_LINK"),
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
    with ((C / "VA288-kanonik-v213.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:NG2_glia")

    with (C / "VA289-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42062598", "MOUSE OPC glucose/ACLY lineage study 2026 (Nat Neurosci)",
                    "brain regional and temporal glucose fluctuations, together with vascularisation, modulated OPC proliferation via ACLY-dependent histone acetylation; OPC-specific Acly deletion reduced OPC numbers and caused transient hypomyelination, but oligodendrocyte differentiation proceeded via compensatory extranuclear acetyl-CoA generation",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (differentiation preserved) + PARTIAL (metabolic layer)"])
        w.writerow(["42185310", "MOUSE medial amygdala NG2 glia, observational social defeat 2026 (Nat Commun)",
                    "Gad1-expressing NG2 glia released GABA that regulated empathic allogrooming; NG2-glia ablation or Gad1 knockout reduced inhibitory transmission, disinhibited GABAergic neurons and increased allogrooming; required defeat-induced corticosterone",
                    "yes - EVIDENCE + PARTIAL (protective/directional effect)"])
        w.writerow(["41331743", "MOUSE hippocampal and cerebellar NG2 glia patch-clamp 2026 (Glia)",
                    "Schaffer-collateral AMPAR inputs to hippocampal NG2 glia produced small EPSCs while climbing-fibre inputs to cerebellar NG2 glia produced much larger EPSCs, with more Ca2+-permeable AMPARs and likely multivesicular release in cerebellum",
                    "yes - EVIDENCE + PARTIAL (region-specific synaptic properties) + hippocampus bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA289")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:NG2_glia")
    genuinely_new = after - before

    with (C / "VA289-kanonik-v214.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA288-matris-v224.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 122: NG2-glia 26 -> 29 sources; glucose/ACLY regulates OPC proliferation but not differentiation, Gad1-positive NG2-glia GABA suppresses empathic allogrooming, and AMPAR composition differs between hippocampal and cerebellar NG2 glia — VA289")
    with (C / "VA289-matris-v225.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA289-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 122)"])
        w.writerow(["target", "mek:NG2_glia"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "42062598 OPC Acly deletion lowered OPC numbers but OL differentiation was preserved by compensation; MEASUREMENT_ABSENT"])
        w.writerow(["protective_direction", "42185310 NG2-glia GABA or Gad1 restrained allogrooming; ablation increased it"])
        w.writerow(["bridges", "41331743 -> hippocampus (same NG2-glia synapses measured)"])
        w.writerow(["already_in_graph", "42773558, 42742406, 41331284, 41801572, 38802591, 39043444, 37686294, 39325695, 41957643 present; not re-counted"])
        w.writerow(["human_triad", "mouse; glucose not fructose; no human hypothalamic NG2 + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"NG2-glia sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
