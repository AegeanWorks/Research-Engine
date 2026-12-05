"""VA301 — 7. KURAL 134. UYGULAMA: mek:bagirsak_beyin_ekseni (35 kenar, 28 kaynak).
  Denetim SIFIRDAN; 28-kaynak katmaninda bagirsak_beyin_ekseni
  (son hedef VA252).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42155998 2026 (Br J Pharmacol) — Periferik CB1 antagonisti JD5037/AM6545
             DIO farelerde yemeyi baskiladi, NTS/AP/PBN ve ARC/PVH'yi
             aktive etti; SUBDIAFRAGMATIK VAGOTOMI beyin sapı aktivasyonunu
             SILDl AMA hipotalamus/yemeyi etkileMEDl; CCK/GLP-1 antagonistleri
             de etkilemedi -> EVIDENCE + MEASUREMENT_ABSENT + hipotalamus/
             CVO/istah koprusti.
    42866261 2026 (iScience) — Vagal Oxtr nöronlari PVH oksitosin nöronlarini
             engages; SOL VAGOTOMI yeme baskilanmasini, SAG VAGOTOMI
             anksiyete/sosyalligi ortadan kaldirdi (YANLASMALIROL)
             -> EVIDENCE + PARTIAL + hipotalamus/istah koprusti.
    42912803 2026 (Gut Microbes) — İnsan ObT2 FMT RCT: virom değişimi
             LDL yanıtını %84.8 doğru ayirtti, donor viral kolonizasyonu
             FMT alanlarda %58-65, sham'da %5.6
             -> EVIDENCE + PARTIAL (insan, virom katmani).

  -> farkli kaynak 28 -> 31; 12 kenar. K13 on-kayit: scratch/k13-va301.md.
  NOT: K5 aleyhte arama 42155998 (vagal bagimsizlik), 42866261 (yanlasma)
       ve 42912803'ü (virom) getirdi; 42942979 zaten grafikte, cok sayida
       derleme birincil olmadigi icin elendi.
       42620154 (stres FMT, hipokampal degisim transfer EDILMEDI) null kaydi
       3-kaynak siniri nedeniyle eklenmedi.
  NOT: insan+hipotalamus+bagirsak-beyin+fruktoz+iştah/leptin beslisi acik;
       fruktoz olcumu yok (K12e korundu).
  Dedup uygulanir. Matris v237. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42155998", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
    ("PMID:42155998", "mek:bagirsak_beyin_ekseni", "MEASUREMENT_ABSENT"),
    ("PMID:42155998", "mek:bagirsak_beyin_ekseni", "PARTIAL_MEASUREMENT"),
    ("PMID:42155998", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:42155998", "mek:CVO", "EVIDENCE_LINK"),
    ("PMID:42155998", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:42866261", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
    ("PMID:42866261", "mek:bagirsak_beyin_ekseni", "PARTIAL_MEASUREMENT"),
    ("PMID:42866261", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:42866261", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:42912803", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
    ("PMID:42912803", "mek:bagirsak_beyin_ekseni", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA300-kanonik-v225.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:bagirsak_beyin_ekseni")

    with (C / "VA301-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42155998", "MOUSE lean vs diet-induced obese, peripheral CB1 antagonists 2026 (Br J Pharmacol)",
                    "JD5037/AM6545 suppressed food intake and shifted nutrient partitioning in DIO but not lean mice; activated brainstem NTS/area postrema/PBN and hypothalamic ARC/PVH nuclei; subdiaphragmatic vagotomy abolished brainstem activation but failed to blunt hypothalamic recruitment or the anorexigenic/metabolic benefits; CCK or GLP-1 antagonists were ineffective",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (vagal-independent) + hypothalamus/CVO/appetite bridges"])
        w.writerow(["42866261", "MOUSE vagal Oxtr neurons, lateralised vagotomy 2026 (iScience)",
                    "vagal oxytocin-receptor neurons engage paraventricular hypothalamic oxytocin neurons; left vagotomy blocked feeding suppression while right vagotomy abolished anxiolytic and prosocial effects; lateralised chemogenetic activation reproduced the split",
                    "yes - EVIDENCE + PARTIAL (lateralised roles) + hypothalamus/appetite bridges"])
        w.writerow(["42912803", "HUMAN obesity and type-2 diabetes FMT randomised trial, gut virome 2026 (Gut Microbes)",
                    "post-FMT virome changes distinguished LDL responders from non-responders with 84.8% accuracy; donor viral contig engraftment occurred in 58.8-64.7% of FMT recipients versus 5.6% of sham, with coordinated virus-bacteria associations",
                    "yes - EVIDENCE + PARTIAL (human virome layer)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA301")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:bagirsak_beyin_ekseni")
    genuinely_new = after - before

    with (C / "VA301-kanonik-v226.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA300-matris-v236.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 134: gut-brain axis 28 -> 31 sources; peripheral CB1 inhibition engages hypothalamus independently of the vagus, vagal oxytocin inputs lateralise feeding versus socioemotional control, and the gut virome tracks metabolic FMT response in humans — VA301")
    with (C / "VA301-matris-v237.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA301-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 134)"])
        w.writerow(["target", "mek:bagirsak_beyin_ekseni"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "42155998 vagotomy abolished brainstem activation but not hypothalamic recruitment or metabolic benefit; CCK/GLP-1 antagonists ineffective; MEASUREMENT_ABSENT"])
        w.writerow(["lateralisation", "42866261 left vagal Oxtr controls feeding, right controls anxiety and sociability"])
        w.writerow(["bridges", "42155998 -> hypothalamus, CVO and appetite; 42866261 -> hypothalamus and appetite"])
        w.writerow(["already_in_graph", "42942979 present; 42620154 hippocampal-transfer null recorded but excluded by 3-source cap; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human FMT virome plus mouse vagal/CB1 studies; no hypothalamic fructose + appetite/leptin measurement together"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"gut-brain sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
