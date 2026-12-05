"""VA357 — 7. KURAL 190. UYGULAMA: mek:hipotalamik_gliosis (72 kenar, 37 kaynak).
  Denetim SIFIRDAN; 37-kaynak katmaninda hipotalamik_gliosis (alfabetik ilk;
  son hedef VA339'te 34→37 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42805954 2026 (Nat Commun) — PVH mikroglia ALKBH5 KO sempatik
             aktivasyonu/bej yağlaşmayi ARTIRDI, yaşlanmada korudu
             -> ANIMAL + PARTIAL (KARŞI-YÖN) + hipotalamus/mikroglia.
    41914665 2026 (Sleep) — NT1 hastalarinda hipotalamik HACİM azaldi;
             postmortem gliosis DEĞİŞKEN, doğrudan gliosis ölçümü yok
             -> EVIDENCE + MEASUREMENT_ABSENT + hipotalamus.
    43027279 2026 (Cells) — Tg2576'da IL-6 eksikliği kısmen kurtardı;
             dolaşan Aβ yüksek OLASRAK BEYİNDE PLAK YOK, gliosis
             ölçüldü AMA hipotalamik özgül değil -> ANIMAL + MEASUREMENT
             _ABSENT + iltihap.

  -> farkli kaynak 37 -> 40; 14 kenar. K13 on-kayit: scratch/k13-va357.md.
  NOT: K5 aleyhte arama 42805954 (mikroglia KO faydali), 41914665
       (gliosis postmortem-değişken), 43027279 (beyin amiloid yok)
       ve 39775194'ü (review) getirdi; 42997298/42985128/41748769/
       40741982/40304241/41065953/40240914 zaten grafikte, derlemeler
       birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+hipotalamik_gliosis+fruktoz+iştah/leptin
       beslisi acik; insan NT1, fare PVH mikroglia ve AD modeli;
       43027279 hipotalamik-özgül değil (K12e korundu).
  Dedup uygulanir. Matris v293. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42805954", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
    ("PMID:42805954", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:42805954", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:42805954", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:42805954", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:41914665", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:41914665", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:41914665", "mek:hipotalamik_gliosis", "MEASUREMENT_ABSENT"),
    ("PMID:41914665", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:43027279", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
    ("PMID:43027279", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:43027279", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:43027279", "mek:hipotalamik_gliosis", "MEASUREMENT_ABSENT"),
    ("PMID:43027279", "mek:inflamasyon", "EVIDENCE_LINK"),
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
    with ((C / "VA356-kanonik-v281.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:hipotalamik_gliosis")

    with (C / "VA357-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42805954", "MOUSE hypothalamic PVH microglia-specific ALKBH5 knockout 2026 (Nature Communications)",
                    "microglial ALKBH5 deletion increased m6A methylation of Ntf5 mRNA, activated PVH-TrkB neurons and sympathetic innervation of subcutaneous white adipose tissue, enhancing cold-induced browning and protecting against age-related brown-adipocyte decline",
                    "yes - ANIMAL_MECHANISM + PARTIAL (counter-direction: microglial activation beneficial) + hypothalamus/microglia bridges"])
        w.writerow(["41914665", "HUMAN 75 narcolepsy-type-1 patients and 85 controls, 3T hypothalamic volumetry 2026 (Sleep)",
                    "patients showed reduced whole-hypothalamic and most subregional volumes after adjusting for brain volume; prior postmortem studies reported variable gliosis, and the MRI measure was atrophy rather than direct gliosis",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no direct gliosis measure, variable postmortem gliosis) + PARTIAL + hypothalamus bridge"])
        w.writerow(["43027279", "MOUSE Tg2576 Alzheimers model with systemic IL-6 deficiency 2026 (Cells)",
                    "gliosis was assessed in young and aged mice; IL-6 deficiency partially rescued phenotypes especially in females while elevated circulating Abeta40/42 was not accompanied by detectable brain amyloid or plaques",
                    "yes - ANIMAL_MECHANISM + MEASUREMENT_ABSENT (no cerebral amyloid) + PARTIAL + inflammation bridge; not hypothalamic-specific"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA357")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:hipotalamik_gliosis")
    genuinely_new = after - before

    with (C / "VA357-kanonik-v282.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA356-matris-v292.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 190: hypothalamic gliosis 37 -> 40 sources; PVH microglial ALKBH5 loss enhances sympathetic adipose browning, narcolepsy patients show hypothalamic atrophy without direct gliosis measurement, and an Alzheimers model shows gliosis without cerebral amyloid — VA357")
    with (C / "VA357-matris-v293.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA357-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 190)"])
        w.writerow(["target", "mek:hipotalamik_gliosis"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_results", "41914665 hypothalamus volumetry did not directly measure gliosis and postmortem gliosis was variable; 43027279 elevated circulating Abeta without detectable brain amyloid"])
        w.writerow(["counter_direction", "42805954 microglial ALKBH5 deletion enhanced sympathetic activation and adipose browning rather than causing harm"])
        w.writerow(["scope_note", "43027279 assessed gliosis in an Alzheimers model and is not hypothalamic-specific; recorded with PARTIAL_MEASUREMENT"])
        w.writerow(["bridges", "42805954 -> hypothalamus/microglia; 41914665 -> hypothalamus; 43027279 -> inflammation"])
        w.writerow(["already_in_graph", "42997298, 42985128, 41748769, 40741982, 40304241, 41065953, 40240914 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human hypothalamic volumetry plus mouse microglia/AD models; no hypothalamic gliosis + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"hipotalamik_gliosis sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
