"""VA373 — 7. KURAL 206. UYGULAMA: mek:ChREBP (77 kenar, 40 kaynak).
  Denetim SIFIRDAN; 40-kaynak katmaninda ChREBP (alfabetik ilk; son
  hedef VA355'te 37→40 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42371657 2026 (Diabetes) — ChREBP, VSMC'de TXNIP'i AKT'yi
             baskılayarak senesansa sürükledi; aorta-özgü TXNIP KO
             arter sertliğini/plağı AZALTTI -> EVIDENCE + PARTIAL
             + KARŞI-YÖN (damar kapsami).
    42393025 2026 (Nutr Diabetes) — Baba folat eksikliği, F2 yavrularda
             karaciğer IR, Srebf1c/Chrebp yükseldi, steatoz, ER stresi,
             erkeklerde daha şiddetli -> ANIMAL + PARTIAL + DNL.
    41423081 2026 (Mol Metab) — Aldob KO sıçan, FRUKTOZSUZ diyette
             açlıkla ChREBP aktivasyonu, FAOx bozukluğu, DNL artışı;
             ACC/DGAT2 inhibitörleri lipitleri AZALTTI -> ANIMAL +
             KARŞI-YÖN (fruktoz-bağımsız) + DNL/fruktoz.

  -> farkli kaynak 40 -> 43; 11 kenar. K13 on-kayit: scratch/k13-va373.md.
  NOT: K5 aleyhte arama 42356398 (ChREBP kas tipi için gerekli değil),
       41408829 (BAT fruktoz alımı ChREBP'den bağımsız), 41423081
       (fruktozsuz ChREBP aktivasyonu) ve 42393025'i getirdi;
       41973151/43024666/42119922/42626966/43027706/42356398/
       41373820 zaten grafikte, derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+ChREBP+fruktoz+iştah/leptin beslisi acik;
       damar/karaciğer modelleri; merkezi ölçüm yok (K12e korundu).
  Dedup uygulanir. Matris v309. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42371657", "mek:ChREBP", "EVIDENCE_LINK"),
    ("PMID:42371657", "mek:ChREBP", "ANIMAL_MECHANISM"),
    ("PMID:42371657", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:42393025", "mek:ChREBP", "EVIDENCE_LINK"),
    ("PMID:42393025", "mek:ChREBP", "ANIMAL_MECHANISM"),
    ("PMID:42393025", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:42393025", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:41423081", "mek:ChREBP", "EVIDENCE_LINK"),
    ("PMID:41423081", "mek:ChREBP", "ANIMAL_MECHANISM"),
    ("PMID:41423081", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:41423081", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:41423081", "mek:fruktoz", "EVIDENCE_LINK"),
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
    with ((C / "VA372-kanonik-v297.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ChREBP")

    with (C / "VA373-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42371657", "MOUSE/human vascular smooth muscle cells, aorta-specific TXNIP knockdown in diabetic mice 2026 (Diabetes)",
                    "under high glucose ChREBP acted as a direct transcriptional activator of TXNIP; TXNIP suppressed AKT phosphorylation and drove p53/Mig6 senescence, and aorta-specific TXNIP knockdown reduced arterial stiffness and plaque in diabetic mice",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: knockdown protective; vascular scope)"])
        w.writerow(["42393025", "MOUSE F2 offspring of folate-deficient fathers, hepatic insulin resistance 2026 (Nutrition & Diabetes)",
                    "male offspring showed elevated fasting glucose and insulin, impaired glucose tolerance, raised HOMA-IR and lower QUICKI with downregulated hepatic p-AKT; lipogenic Srebf1c and Chrebp were upregulated alongside steatosis, gluconeogenic Foxo1/Fbp1 and endoplasmic-reticulum stress, with greater severity in males",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (sex-dependent) + DNL bridge"])
        w.writerow(["41423081", "RAT Aldob-knockout hereditary-fructose-intolerance model on fructose-free chow plus human electronic health records 2026 (Molecular Metabolism)",
                    "Aldob deletion caused fasting-induced steatosis and hyperlipidaemia with impaired fatty-acid oxidation and elevated de-novo lipogenesis despite fructose abstinence, accompanied by increased hepatic ChREBP activation from glycolytic-metabolite accumulation; ACC and DGAT2 inhibitors lowered hepatic lipids and triglycerides, and MASH diagnoses were increased in people with HFI",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: fructose-independent ChREBP activation, inhibitor rescue) + DNL/fructose bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA373")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:ChREBP")
    genuinely_new = after - before

    with (C / "VA373-kanonik-v298.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA372-matris-v308.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 206: ChREBP 40 -> 43 sources; ChREBP drives hyperglycaemic vascular senescence via TXNIP, paternal folate deficiency programs offspring Chrebp/Srebf1c and steatosis, and aldolase-B knockout activates ChREBP without fructose — VA373")
    with (C / "VA373-matris-v309.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA373-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 206)"])
        w.writerow(["target", "mek:ChREBP"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "42371657 aorta-specific TXNIP knockdown protects against stiffness and plaque; 41423081 ACC/DGAT2 inhibition lowers lipids despite fructose-free diet"])
        w.writerow(["scope_note", "41423081 ChREBP activation is fructose-independent; recorded with a fructose edge and PARTIAL_MEASUREMENT, not a fructose-exposure claim"])
        w.writerow(["bridges", "42393025 and 41423081 -> DNL; 41423081 -> fructose context with explicit fructose-independent scope"])
        w.writerow(["already_in_graph", "41973151, 43024666, 42119922, 42626966, 43027706, 42356398, 41373820 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse vascular/liver models and a rat HFI model with human EHR support; no hypothalamic ChREBP + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"ChREBP sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
