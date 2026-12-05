"""VA361 — 7. KURAL 194. UYGULAMA: mek:FGF21 (69 kenar, 38 kaynak).
  Denetim SIFIRDAN; 38-kaynak katmaninda FGF21 (alfabetik ilk; son
  hedef VA343'te 35→38 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    41533444 2026 (PNAS) — FGF21-PVH OXT -> VTA DA negatif geri
             besleme alkol alimini azaltti; merkezi hipotalamik mekanizma
             -> ANIMAL + EVIDENCE + PARTIAL + hipotalamus/iştah.
    41093544 2026 (Endocr J) — CL316,243 enerji alimini azaltti ve
             plazma FGF21/GDF15'i yükseltti AMA HSD alimi karaciger-
             özgül Fgf21 KO farelerde de azaldi -> FGF21'DEN BAĞIMSIZ
             -> ANIMAL + MEASUREMENT_ABSENT + iştah köprüsü.
    42045447 2026 (EMBO Rep) — hepatosit-özgül Fgf21 silinmesi açlik
             metabolizmasini DEĞİŞTIRMEDI (glukoneogenez/lipoliz/keton)
             AMA açlik sonrasi protein iştahini yönlendirdi ->
             MEASUREMENT_ABSENT + PARTIAL + iştah köprüsü.

  -> farkli kaynak 38 -> 41; 14 kenar. K13 on-kayit: scratch/k13-va361.md.
  NOT: K5 aleyhte arama 42045447 (FGF21 açlikta gerekli değil),
       41093544 (karaciger FGF21'den bağımsız etki), 42393832
       (Depp1-KO'da normal CR yanıtı) sonuçlarini getirdi;
       42461584/42903659/41920739/41638650/41090371 vb. zaten grafikte,
       derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+FGF21+fruktoz+iştah/leptin beslisi acik;
       fare PVH/KO modelleri; fruktoz aynı protokolde yok (K12e korundu).
  Dedup uygulanir. Matris v297. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41533444", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:41533444", "mek:FGF21", "ANIMAL_MECHANISM"),
    ("PMID:41533444", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:41533444", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:41533444", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:41093544", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:41093544", "mek:FGF21", "ANIMAL_MECHANISM"),
    ("PMID:41093544", "mek:FGF21", "MEASUREMENT_ABSENT"),
    ("PMID:41093544", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:42045447", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:42045447", "mek:FGF21", "ANIMAL_MECHANISM"),
    ("PMID:42045447", "mek:FGF21", "MEASUREMENT_ABSENT"),
    ("PMID:42045447", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:42045447", "mek:istah_davranis", "EVIDENCE_LINK"),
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
    with ((C / "VA360-kanonik-v285.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:FGF21")

    with (C / "VA361-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41533444", "MOUSE FGF21-PVH oxytocin to VTA dopamine negative-feedback circuit 2026 (PNAS)",
                    "alcohol induces hepatic FGF21 signalling which activates paraventricular-hypothalamic oxytocin neurons, dopamine neurons hours later reduce the drive to drink and extend interdrink intervals; the circuit is downregulated in dependence and activated by FGF21-inducing sugars",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (alcohol not fructose/metabolic) + hypothalamus/appetite bridges"])
        w.writerow(["41093544", "MOUSE lean and diet-induced obese, beta3-agonist CL316,243 food-choice study 2026 (Endocr J)",
                    "CL316,243 reduced total energy intake across high-sucrose, high-fat and high-protein diets and raised plasma FGF21 and GDF15; the high-sucrose intake reduction persisted in liver-specific Fgf21 knockout mice, and GDF15 rather than FGF21 tracked intake reduction",
                    "yes - ANIMAL_MECHANISM + MEASUREMENT_ABSENT (FGF21 not required) + PARTIAL + appetite bridge"])
        w.writerow(["42045447", "MOUSE hepatocyte-specific Fgf21 deletion, fasting and protein-appetite study 2026 (EMBO Reports)",
                    "despite strong fasting induction of hepatic FGF21, its hepatocyte deletion did not change fasting gene expression, gluconeogenesis, adipose lipolysis or ketone production; instead FGF21 guided protein appetite after energy depletion",
                    "yes - ANIMAL_MECHANISM + MEASUREMENT_ABSENT (fasting metabolism intact) + PARTIAL (nutrient selection) + appetite bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA361")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:FGF21")
    genuinely_new = after - before

    with (C / "VA361-kanonik-v286.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA360-matris-v296.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 194: FGF21 38 -> 41 sources; a hypothalamic PVH-oxytocin circuit restrains alcohol drive, beta3-agonist intake reduction persists in liver-specific Fgf21 knockout mice, and hepatocyte Fgf21 deletion spares fasting metabolism while shifting protein appetite — VA361")
    with (C / "VA361-matris-v297.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA361-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 194)"])
        w.writerow(["target", "mek:FGF21"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "41533444 FGF21 circuit restrains rather than promotes intake; 42045447 FGF21 guides protein appetite after energy depletion rather than fasting metabolism"])
        w.writerow(["null_result", "41093544 high-sucrose intake reduction persists in liver-specific Fgf21 knockout; 42045447 hepatocyte Fgf21 deletion leaves gluconeogenesis, lipolysis and ketone production intact; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "41533444 -> hypothalamus/appetite; 41093544 and 42045447 -> appetite (nutrient selection)"])
        w.writerow(["already_in_graph", "42461584, 42903659, 41920739, 41638650, 41090371, 42883860, 42570698 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse PVH/KO studies only; no hypothalamic FGF21 + fructose + appetite/leptin measurement"])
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
