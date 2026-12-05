"""VA378 — 7. KURAL 211. UYGULAMA: mek:FGF21 (79 kenar, 41 kaynak).
  Denetim SIFIRDAN; 41-kaynak katmaninda FGF21 (alfabetik ilk; son
  hedef VA361'de 38→41 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    43052271 2026 (npj Aging) — Yaşlı C57BL/6 ve Fgf21 KO, uzun
             süreli düşük protein: transkriptomik uyumların bir KISMı
             FGF21'DEN BAĞIMSIZ; ATP sentez imzası KO'da YOK ->
             MEASUREMENT_ABSENT + PARTIAL + DNL.
    42746104 2026 (MedComm) — FGF21-PPARα COX-2'yi bastırdı; KO'da
             COX-2 arttı, AAV-FGF21 düzeltti; COX-2 inhibitörü
             fibrozu GERİ ÇEVİRMEDİ -> ANIMAL + PARTIAL + iltihap/DNL.
    42645205 2026 (Cells) — Empagliflozin post-MI kalp fonksiyonunu
             düzeltti AMA BDH1 KO ve FGF21 KO'da etki TAMAMEN KAYBOLDU
             -> ANIMAL + PARTIAL (KARŞI-YÖN).

  -> farkli kaynak 41 -> 44; 13 kenar. K13 on-kayit: scratch/k13-va378.md.
  NOT: K5 aleyhte arama 43052271 (FGF21-bağımsız adaptasyonlar),
       42746104 (COX-2 inhibisyonu fibrozu çözmedi), 42645205 (KO
       koruyuculuğu ortadan kaldırdı) ve 43089015/42709008'i getirdi;
       42664385/42045447/42903659 zaten grafikte, derlemeler birincil
       olmadigi icin elendi.
  NOT: insan+hipotalamus+FGF21+fruktoz+iştah/leptin beslisi acik;
       fare karaciğer/kalp ve insan hücre/biyopsi; merkezi ölçüm yok
       (K12e korundu).
  Dedup uygulanir. Matris v314. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:43052271", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:43052271", "mek:FGF21", "ANIMAL_MECHANISM"),
    ("PMID:43052271", "mek:FGF21", "MEASUREMENT_ABSENT"),
    ("PMID:43052271", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:43052271", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:42746104", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:42746104", "mek:FGF21", "ANIMAL_MECHANISM"),
    ("PMID:42746104", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:42746104", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:42746104", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:42645205", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:42645205", "mek:FGF21", "ANIMAL_MECHANISM"),
    ("PMID:42645205", "mek:FGF21", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA377-kanonik-v302.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:FGF21")

    with (C / "VA378-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["43052271", "MOUSE aged wild-type and Fgf21-knockout mice on long-term dietary protein restriction 2026 (npj Aging)",
                    "low-protein feeding reprogrammed hepatic transcriptomic pathways in both genotypes, with amino-acid metabolism and translation commonly enriched; monocarboxylic-acid and lipid-process enrichment differed by genotype, and ATP-synthesis signatures appeared only in wild type, indicating both FGF21-dependent and FGF21-independent adaptations",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT (FGF21-independent adaptations) + PARTIAL + DNL bridge"])
        w.writerow(["42746104", "MOUSE high-fat-fed FGF21-deficient mice with AAV-FGF21 restoration, plus human MASLD patients 2026 (MedComm)",
                    "FGF21 suppressed hepatic COX-2 through PPARalpha; FGF21 deficiency raised COX-2, dysregulated arachidonic-acid metabolism, increased PGE2, inflammation, oxidative stress and fibrosis, and AAV-FGF21 restored the profile; COX-2 inhibition reproduced protection only partially and did not reverse fibrosis, while circulating PGE2 tracked liver injury in patients",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (incomplete rescue of fibrosis) + inflammation/DNL bridges"])
        w.writerow(["42645205", "MOUSE post-myocardial-infarct wild-type, cardiomyocyte BDH1-knockout and liver-specific FGF21-knockout mice given empagliflozin 2026 (Cells)",
                    "empagliflozin improved ejection fraction in wild type but the benefit was completely abolished in both BDH1-knockout and FGF21-knockout mice; empagliflozin raised cardiac BDH1 only when hepatic FGF21 was present, and FGF21 induced BDH1 in human iPSC-cardiomyocytes while empagliflozin had no direct effect",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: knockout abolished benefit)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA378")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:FGF21")
    genuinely_new = after - before

    with (C / "VA378-kanonik-v303.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA377-matris-v313.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 211: FGF21 41 -> 44 sources; low-protein liver adaptations include FGF21-independent programmes, FGF21-PPARalpha suppresses COX-2 but COX-2 inhibition does not resolve fibrosis, and SGLT2-inhibitor cardioprotection is abolished by hepatic FGF21 or cardiomyocyte BDH1 loss — VA378")
    with (C / "VA378-matris-v314.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA378-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 211)"])
        w.writerow(["target", "mek:FGF21"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "42645205 empagliflozin benefit was abolished in FGF21 and BDH1 knockouts; 42746104 COX-2 inhibition only partially reproduced FGF21 protection"])
        w.writerow(["null_result", "43052271 part of the hepatic protein-restriction adaptation is FGF21-independent and ATP-synthesis enrichment is absent in knockout; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "43052271 and 42746104 -> DNL; 42746104 -> inflammation"])
        w.writerow(["already_in_graph", "42664385, 42045447, 42903659 present; reviews and preprint Fc-FGF21 study excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse knockout/AAV models with human MASLD samples and iPSC-cardiomyocytes; no hypothalamic FGF21 + fructose + appetite/leptin measurement"])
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
