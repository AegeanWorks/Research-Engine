"""VA335 — 7. KURAL 168. UYGULAMA: mek:CVO (52 kenar, 34 kaynak).
  Denetim SIFIRDAN; 34-kaynak katmaninda CVO (alfabetik ilk; son hedef
  VA317'de 31→34 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    38629290 2024 (Hypertension) — SFO/periventriküler ARRB2 silinmesi
             ANG pressör yanitini ARTIRDI, tuz tercihi yaratti ->
             ANIMAL + PARTIAL + KARŞI-YÖN + BBB koprusu (CVO penceresi).
    42220234 2026 (Hypertension) — ARRB2 KO farelerde Na+/sükroz
             yalama artti, aversif reaksiyon azaldi; losartan etkiyi
             GERI ALDI -> ANIMAL + PARTIAL + karşı manipülasyon.
    42838450 2026 (Mol Metab) — Parabrakial CGRP nöronları liraglutid
             AVERSYONU için gerekli AMA anoreksi/kilo kaybi için
             DEGIL; GIPRA/ondansetron CTA'yı azaltti -> EVIDENCE +
             MEASUREMENT_ABSENT + PARTIAL + iştah koprusu.

  -> farkli kaynak 34 -> 37; 11 kenar. K13 on-kayit: scratch/k13-va335.md.
  NOT: K5 aleyhte arama 42838450 (aversion ile anoreksi AYRI devreler),
       38629290 (ARRB2 kaybi tuz tercihini artirdi), 42220234
       (losartan etkiyi geri aldi) ve 43090012'yi (reviews) getirdi;
       41638399/42742987/42155998/42498824/40904345/40864749/
       42196588 zaten grafikte, derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+CVO+fruktoz+iştah/leptin beslisi acik;
       fare SFO/tuz ve PBN inceletin ekseni; fruktoz aynı protokolde
       yok (K12e korundu).
  Dedup uygulanir. Matris v271. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:38629290", "mek:CVO", "ANIMAL_MECHANISM"),
    ("PMID:38629290", "mek:CVO", "EVIDENCE_LINK"),
    ("PMID:38629290", "mek:CVO", "PARTIAL_MEASUREMENT"),
    ("PMID:38629290", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:42220234", "mek:CVO", "ANIMAL_MECHANISM"),
    ("PMID:42220234", "mek:CVO", "EVIDENCE_LINK"),
    ("PMID:42220234", "mek:CVO", "PARTIAL_MEASUREMENT"),
    ("PMID:42838450", "mek:CVO", "EVIDENCE_LINK"),
    ("PMID:42838450", "mek:CVO", "PARTIAL_MEASUREMENT"),
    ("PMID:42838450", "mek:CVO", "MEASUREMENT_ABSENT"),
    ("PMID:42838450", "mek:istah_davranis", "EVIDENCE_LINK"),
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
    with ((C / "VA334-kanonik-v259.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CVO")

    with (C / "VA335-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["38629290", "MOUSE subfornical-organ-targeted Arrb2 deletion 2024 (Hypertension)",
                    "deleting beta-arrestin 2 primarily in the subfornical organ increased the acute pressor response to angiotensin II and produced a saline preference at baseline and under water-deprivation or sodium depletion",
                    "yes - ANIMAL + PARTIAL (counter-direction: loss worsens responses) + BBB bridge (CVO window)"])
        w.writerow(["42220234", "MOUSE global Arrb2 knockout with losartan 2026 (Hypertension)",
                    "Arrb2-KO mice showed dose-dependent increases in sodium chloride and sucrose licking, faster recovery of saline intake after quinine adulteration and reduced aversive reactions to intraoral saline; losartan abolished the spontaneous saline increase",
                    "yes - ANIMAL + PARTIAL (AT1R-dependent reversal)"])
        w.writerow(["42838450", "MOUSE parabrachial CGRP neurons during liraglutide and GIPR agonism 2026 (Mol Metab)",
                    "parabrachial CGRP neuron activation was required for liraglutide-induced conditioned taste aversion but not for anorexia or weight loss; GIPR agonism or ondansetron reduced aversion/CGRP activation without changing acute feeding suppression",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no effect on anorexia/weight loss) + PARTIAL + appetite bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA335")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CVO")
    genuinely_new = after - before

    with (C / "VA335-kanonik-v260.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA334-matris-v270.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 168: circumventricular organs 34 -> 37 sources; subfornical-organ beta-arrestin 2 restrains angiotensin-driven saline intake and pressor responses, global loss alters sodium taste through AT1R, and parabrachial CGRP separates incretin aversion from anorexia — VA335")
    with (C / "VA335-matris-v271.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA335-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 168)"])
        w.writerow(["target", "mek:CVO"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "42838450 parabrachial CGRP was required for aversion but not anorexia or weight loss; MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "38629290 SFO Arrb2 deletion increased pressor response and saline preference; 42220234 losartan abolished the increased saline intake"])
        w.writerow(["bridges", "38629290 -> BBB; 42838450 -> appetite"])
        w.writerow(["already_in_graph", "41638399, 42742987, 42155998, 42498824, 40904345, 40864749, 42196588 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse SFO/sodium and parabrachial aversion models; no human CVO + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"CVO sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
