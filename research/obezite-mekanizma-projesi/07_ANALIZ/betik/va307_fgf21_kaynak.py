"""VA307 — 7. KURAL 140. UYGULAMA: mek:FGF21 (43 kenar, 29 kaynak).
  Denetim SIFIRDAN; 29-kaynak katmaninda FGF21 (son hedef VA277'de 26→29).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42923530 2026 (Am J Transl Res) — n=120 NAFLD: serum FGF21 şiddetli
             steatozun EN DOĞRU öngördürücüsü, PNPLA3/TM6SF2/GCKR ile
             birlikte; iltihap/karaciger hasarı ile ilişkili
             -> EVIDENCE + PARTIAL (retrospektif biyobelirteç) + iltihap.
    42462724 2026 (Cell Metab) — FGF21+leptin sinerjisi: adiponectin→
             STAT1→hepatosit leptIN reseptörü; çift agonist KİLO/

             INSULIN/glukoz/lipit/MASLD'yi düzeltti AMA GIDA ALIMINI
             ETKİLEMEDİ -> ANIMAL + MEASUREMENT_ABSENT + leptin/STAT3.
    43024104 2026 (Inflammation) — HFFrD MASH fare: Tubastatin A FGF21'i
             geri getirdi, AMPK/NF-kB/Nrf2 düzenledi, steatoz/iltihap/
             fibrozu azaltti -> ANIMAL + AMPK/iltihap/fruktoz koprusti.

  -> farkli kaynak 29 -> 32; 13 kenar. K13 on-kayit: scratch/k13-va307.md.
  NOT: K5 aleyhte arama 42462724 (gida alımı değişmedi), 42903659
       (cinsiyet/diyet bağımlı, zaten grafikte) ve 43024104'i getirdi;
       42883860/42570698/42588053/42564630/42957849 zaten grafikte,
       cok sayida derleme birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+FGF21+fruktoz+iştah/leptin beslisi acik;
       karaciger/adipoz kompartmanlari, merkeze aktarim yok (K12e).
  Dedup uygulanir. Matris v243. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42923530", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:42923530", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:42923530", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:42462724", "mek:FGF21", "ANIMAL_MECHANISM"),
    ("PMID:42462724", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:42462724", "mek:FGF21", "MEASUREMENT_ABSENT"),
    ("PMID:42462724", "mek:leptin", "EVIDENCE_LINK"),
    ("PMID:42462724", "mek:STAT3", "EVIDENCE_LINK"),
    ("PMID:43024104", "mek:FGF21", "ANIMAL_MECHANISM"),
    ("PMID:43024104", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:43024104", "mek:AMPK", "EVIDENCE_LINK"),
    ("PMID:43024104", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:43024104", "mek:fruktoz", "EVIDENCE_LINK"),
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
    with ((C / "VA306-kanonik-v231.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:FGF21")

    with (C / "VA307-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42923530", "HUMAN n=120 NAFLD, integrated molecular/clinical 2026 (Am J Transl Res)",
                    "serum FGF21 was the most accurate predictor of severe hepatic steatosis, rising from mild to severe, alongside PNPLA3/TM6SF2/GCKR enrichment and correlations with inflammation and liver injury",
                    "yes - EVIDENCE + PARTIAL (retrospective biomarker) + inflammation bridge"])
        w.writerow(["42462724", "MOUSE FGF21/leptin dual agonist and human hepatocytes/organoids 2026 (Cell Metab)",
                    "FGF21 promoted adipocyte adiponectin secretion, which induced hepatic leptin receptors via STAT1 phosphorylation; dual agonism protected against diet-induced weight gain, insulin resistance, hyperglycaemia, dyslipidaemia and MASLD without affecting food intake",
                    "yes - ANIMAL + MEASUREMENT_ABSENT (food intake unchanged) + leptin/STAT3 bridges"])
        w.writerow(["43024104", "MOUSE high-fat high-fructose MASH, tubastatin A 2026 (Inflammation)",
                    "HDAC6 inhibition restored FGF21 expression, modulated AMPK/NF-kB/Nrf2, suppressed lipogenic and gluconeogenic genes and reduced steatosis, inflammation and fibrosis",
                    "yes - ANIMAL + PARTIAL (protective) + AMPK/inflammation/fructose bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA307")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:FGF21")
    genuinely_new = after - before

    with (C / "VA307-kanonik-v232.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA306-matris-v242.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 140: FGF21 29 -> 32 sources; serum FGF21 predicts steatosis severity, FGF21-leptin dual agonism reverses peripheral leptin resistance without changing food intake, and HDAC6 inhibition restores FGF21 in high-fat high-fructose MASH — VA307")
    with (C / "VA307-matris-v243.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA307-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 140)"])
        w.writerow(["target", "mek:FGF21"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "42462724 dual agonist improved metabolic outcomes without affecting food intake; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "42923530 -> inflammation; 42462724 -> leptin/STAT3; 43024104 -> AMPK/inflammation/fructose"])
        w.writerow(["already_in_graph", "42883860, 42570698, 42588053, 42564630, 42957849, 42903659 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human biomarker and hepatocytes plus mouse models; no hypothalamic FGF21 + fructose + appetite/leptin measurement"])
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
