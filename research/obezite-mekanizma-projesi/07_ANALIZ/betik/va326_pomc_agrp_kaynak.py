"""VA326 — 7. KURAL 159. UYGULAMA: mek:POMC-AgRP (58 kenar, 32 kaynak).
  Denetim SIFIRDAN; 32-kaynak katmaninda POMC-AgRP (alfabetik ilk; son
  hedef VA307'de 29→32 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42741020 2026 (Front Endocrinol) — AgRP nöronlarinda FGFR1
             overexpression HFD kilo alimini AZALTTI, glukozu iyilesti,
             enerji alimi düstü; FOXO1 fosforilasyonu artti, AgRP mRNA
             azaldi -> ANIMAL + PARTIAL + iştah/hipotalamus koprusti.
    42827204 2026 (EMBO J) — DIO'da Lepr+/Glp1r+ altpopülasyon leptine
             duyarli kaldı, Agrp'yi baskiladi; Lepr silinmesi anorektik
             etkiyi BOZDU, hyperfajiyi geri getirdi VE beklenmedik
             sekilde hipotalamik mikroglia aktivasyonunu AZALTTI
             -> ANIMAL + PARTIAL + KARŞI-YÖN + leptin/mikroglia.
    42469283 2026 (Nat Commun) — Gebelikte AgRP AKTIF, POMC BASKILANDI;
             AgRP inhibisyonu veya POMC aktivasyonu yemeyi gebelik
             disi seviyeye düsurdu -> ANIMAL + TEMPORAL_CONTEXT + PARTIAL.

  -> farkli kaynak 32 -> 35; 15 kenar. K13 on-kayit: scratch/k13-va326.md.
  NOT: K5 aleyhte arama 42827204 (Lepr kaybi mikroglia aktivasyonunu
       beklenmedik azaltti), 42469283 (fizyolojik hyperfaji AgRP/POMC
       degisimine bagli) ve 42741020'yi (FGFR1 koruyucu) getirdi;
       42883940/42509824/42941247/42269609/42564630/41978183/
       41065953 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+POMC-AgRP+fruktoz+iştah/leptin beslisi acik;
       fare ARC/AgRP/POMC; fruktoz ayni protokolde yok (K12e korundu).
  Dedup uygulanir. Matris v262. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42741020", "mek:POMC-AgRP", "ANIMAL_MECHANISM"),
    ("PMID:42741020", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:42741020", "mek:POMC-AgRP", "PARTIAL_MEASUREMENT"),
    ("PMID:42741020", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:42741020", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:42827204", "mek:POMC-AgRP", "ANIMAL_MECHANISM"),
    ("PMID:42827204", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:42827204", "mek:POMC-AgRP", "PARTIAL_MEASUREMENT"),
    ("PMID:42827204", "mek:leptin", "EVIDENCE_LINK"),
    ("PMID:42827204", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:42469283", "mek:POMC-AgRP", "ANIMAL_MECHANISM"),
    ("PMID:42469283", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:42469283", "mek:POMC-AgRP", "PARTIAL_MEASUREMENT"),
    ("PMID:42469283", "mek:POMC-AgRP", "TEMPORAL_CONTEXT"),
    ("PMID:42469283", "mek:istah_davranis", "EVIDENCE_LINK"),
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
    with ((C / "VA325-kanonik-v250.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:POMC-AgRP")

    with (C / "VA326-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42741020", "MOUSE AgRP-neuron-specific FGFR1 overexpression, HFD 2026 (Front Endocrinol)",
                    "AAV-CRISPRa-mediated FGFR1 overexpression in AgRP neurons attenuated high-fat-diet weight gain, improved glucose tolerance and reduced energy intake, with increased FOXO1 phosphorylation and reduced AgRP mRNA",
                    "yes - ANIMAL_MECHANISM + PARTIAL + appetite/hypothalamus bridges"])
        w.writerow(["42827204", "MOUSE diet-induced obesity, Lepr+/Glp1r+ neuron deletion 2026 (EMBO J)",
                    "a small Lepr+/Glp1r+ hypothalamic subpopulation retained leptin sensitivity and inhibited Agrp neurons; Lepr deletion abolished exogenous leptin anorexia, restored hyperphagia and amplified palatable-diet obesity, yet unexpectedly attenuated hypothalamic microglial activation",
                    "yes - ANIMAL + PARTIAL (counter-direction, unexpected microglia reduction) + leptin/microglia bridges"])
        w.writerow(["42469283", "MOUSE pregnancy, AgRP/POMC chemogenetics and spatial transcriptomics 2026 (Nat Commun)",
                    "pregnancy activated arcuate AgRP neurons and inhibited POMC neurons; chemogenetic inhibition of AgRP or activation of POMC reduced feeding to non-pregnant levels, showing the orexigenic shift is required for physiological gestational hyperphagia",
                    "yes - ANIMAL + TEMPORAL_CONTEXT (pregnancy state) + PARTIAL + appetite bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA326")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:POMC-AgRP")
    genuinely_new = after - before

    with (C / "VA326-kanonik-v251.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA325-matris-v261.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 159: POMC/AgRP 32 -> 35 sources; AgRP-neuronal FGFR1 limits high-fat weight gain, a small Lepr+/Glp1r+ population preserves leptin restraint of Agrp neurons, and pregnancy requires an AgRP-up/POMC-down shift for physiological hyperphagia — VA326")
    with (C / "VA326-matris-v262.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA326-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 159)"])
        w.writerow(["target", "mek:POMC-AgRP"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "42827204 Lepr deletion restored hyperphagia but unexpectedly reduced hypothalamic microglial activation; 42469283 orexigenic AgRP shift is required for normal pregnancy hyperphagia"])
        w.writerow(["bridges", "42741020 -> appetite/hypothalamus; 42827204 -> leptin/microglia; 42469283 -> appetite (TEMPORAL_CONTEXT)"])
        w.writerow(["already_in_graph", "42883940, 42509824, 42941247, 42269609, 42564630, 41978183, 41065953 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse ARC/AgRP/POMC studies; no hypothalamic POMC-AgRP + fructose + appetite/leptin measurement in humans"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"POMC-AgRP sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
