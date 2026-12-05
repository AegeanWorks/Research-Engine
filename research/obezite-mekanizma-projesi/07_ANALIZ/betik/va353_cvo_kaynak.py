"""VA353 — 7. KURAL 186. UYGULAMA: mek:CVO (61 kenar, 37 kaynak).
  Denetim SIFIRDAN; 37-kaynak katmaninda CVO (alfabetik ilk; son
  hedef VA335'te 34→37 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    41227339 2025 (Cells) — DVC astrosit Cx43 knockdown: morfoloji/
             fenotip degisti AMA METABOLIK FENOTIP DEGISMEDI
             (standart ve HFD/HSD) -> MEASUREMENT_ABSENT + astrosit.
    41510371 2026 (J Poult Sci) — ICV NPY/α-MSH: susamlikta α-MSH
             içmeyi bastirdi, NPY etkisiz; ad libitum NPY artirdi,
             α-MSH etkisiz; diensefalon mRNA DEGİŞMEDİ
             -> MEASUREMENT_ABSENT + KARŞI-YÖN + iştah.
    42675707 2026 (Medicine) — MS'te serum amilin düştü AMA ayırt
             edicilik mütevazı, tek başına belirteç DEGIL
             -> EVIDENCE + PARTIAL + MEASUREMENT_ABSENT.

  -> farkli kaynak 37 -> 40; 13 kenar. K13 on-kayit: scratch/k13-va353.md.
  NOT: K5 aleyhte arama 41227339 (morfoloji degisti metabolizma
       degismedi), 41510371 (duruma gore zit peptit etkisi), 42675707
       (zayif ayirtedicilik) ve 42883907'yi (AP sendromu GLP-1
       hipotezi, hakem denetimi eksik) getirdi; 41638399/42742987/
       40904345/40864749 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+CVO+fruktoz+iştah/leptin beslisi acik;
       fare DVC, civciv ICV, insan kohort; fruktoz aynı protokolde
       yok (K12e korundu).
  Dedup uygulanir. Matris v289. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41227339", "mek:CVO", "ANIMAL_MECHANISM"),
    ("PMID:41227339", "mek:CVO", "EVIDENCE_LINK"),
    ("PMID:41227339", "mek:CVO", "PARTIAL_MEASUREMENT"),
    ("PMID:41227339", "mek:CVO", "MEASUREMENT_ABSENT"),
    ("PMID:41227339", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:41510371", "mek:CVO", "ANIMAL_MECHANISM"),
    ("PMID:41510371", "mek:CVO", "EVIDENCE_LINK"),
    ("PMID:41510371", "mek:CVO", "PARTIAL_MEASUREMENT"),
    ("PMID:41510371", "mek:CVO", "MEASUREMENT_ABSENT"),
    ("PMID:41510371", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:42675707", "mek:CVO", "EVIDENCE_LINK"),
    ("PMID:42675707", "mek:CVO", "PARTIAL_MEASUREMENT"),
    ("PMID:42675707", "mek:CVO", "MEASUREMENT_ABSENT"),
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
    with ((C / "VA352-kanonik-v277.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CVO")

    with (C / "VA353-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41227339", "MOUSE RNAi knockdown of astrocytic Cx43 in the dorsal vagal complex 2025 (Cells)",
                    "Cx43 knockdown altered astrocyte and microglia morphology and phenotype, yet metabolic phenotype did not change under standard feeding or a high-fat/high-sugar diet, suggesting a buffering system preserving autonomic and metabolic output",
                    "yes - ANIMAL_MECHANISM + MEASUREMENT_ABSENT (metabolic null) + PARTIAL + astrocyte bridge"])
        w.writerow(["41510371", "CHICK intracerebroventricular NPY and alpha-MSH with water-deprivation and ad-libitum paradigms 2026 (J Poult Sci)",
                    "alpha-MSH suppressed thirst-induced water intake while NPY had no effect under deprivation; under ad-libitum drinking NPY increased intake while alpha-MSH had no effect, and diencephalic NPY/POMC mRNA was unchanged by water deprivation",
                    "yes - ANIMAL_MECHANISM + MEASUREMENT_ABSENT (mRNA unchanged) + PARTIAL (counter-direction) + appetite bridge"])
        w.writerow(["42675707", "HUMAN 62 multiple-sclerosis patients and 63 controls, serum amylin 2026 (Medicine)",
                    "serum amylin was lower in patients than controls and independently associated with lower odds of MS, but discriminatory performance was modest and the authors did not support its use as a standalone diagnostic marker",
                    "yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (modest discrimination)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA353")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CVO")
    genuinely_new = after - before

    with (C / "VA353-kanonik-v278.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA352-matris-v288.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 186: circumventricular organs 37 -> 40 sources; dorsal-vagal astrocytic Cx43 loss remodels glia without changing metabolism, centrally applied NPY and alpha-MSH reverse roles with drinking state, and serum amylin is lower in multiple sclerosis but a weak discriminator — VA353")
    with (C / "VA353-matris-v289.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA353-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 186)"])
        w.writerow(["target", "mek:CVO"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_results", "41227339 no metabolic phenotype change after Cx43 knockdown; 41510371 diencephalic NPY/POMC mRNA unchanged; 42675707 modest amylin discrimination"])
        w.writerow(["counter_direction", "41510371 alpha-MSH suppressed deprivation-driven drinking while NPY stimulated ad-libitum drinking"])
        w.writerow(["bridges", "41227339 -> astrocyte; 41510371 -> appetite"])
        w.writerow(["already_in_graph", "41638399, 42742987, 40904345, 40864749 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse DVC, chick ICV and human cohort; no hypothalamic CVO + fructose + appetite/leptin measurement"])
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
