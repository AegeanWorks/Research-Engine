"""VA354 — 7. KURAL 187. UYGULAMA: mek:ChREBP (69 kenar, 37 kaynak).
  Denetim SIFIRDAN; 37-kaynak katmaninda ChREBP (alfabetik ilk; son
  hedef VA336'da 34→37 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    41786251 2026 (J Lipid Res) — LYPLAL1 LOF insanlarda MASLD'yi
             azaltti; hepatoma KO'da PPARα/MLXIPL ARTIP beta oksidasyon
             artti, yağ alımı azaldi -> EVIDENCE + PARTIAL (KARŞI-YÖN)
             + DNL koprusu.
    41407267 2026 (J Lipid Res) — GYS2 eksikliği karaciğer yağını
             ChREBP + AKT-mTOR1-SREBP1 ile artirdi; ChREBP/SREBP1
             baskilaninca yağ azaldi, AAV-GYS db/db'de iyilestirdi
             -> ANIMAL + EVIDENCE + PARTIAL + DNL.
    42460009 2026 (Front Pharmacol) — JNK inhibitörü türevleri DNL
             proteinlerini (PKL/FASN/ACACA/SCD1/SREBP1/ChREBP)
             baskilayip sıçan MASLD/MASH'ini iyilestirdi
             -> ANIMAL + EVIDENCE + PARTIAL + DNL.

  -> farkli kaynak 37 -> 40; 11 kenar. K13 on-kayit: scratch/k13-va354.md.
  NOT: K5 aleyhte arama 41786251 (koruma ile MLXIPL artışı birlikte),
       41407267 (ChREBP baskısı yağı azaltti), 42460009 (coklu DNL
       baskısı) ve 42309256'i (GCK kaybi kolesterolü artirdi) getirdi;
       42356398/41973151/41408829/43024666/42064763/42626966/
       41975073 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+ChREBP+fruktoz+iştah/leptin beslisi acik;
       insan genetiği/hücre ve fare/sıçan karaciğer; fruktoz aynı
       protokolde yok (K12e korundu).
  Dedup uygulanir. Matris v290. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41786251", "mek:ChREBP", "EVIDENCE_LINK"),
    ("PMID:41786251", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:41786251", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:41407267", "mek:ChREBP", "ANIMAL_MECHANISM"),
    ("PMID:41407267", "mek:ChREBP", "EVIDENCE_LINK"),
    ("PMID:41407267", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:41407267", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:42460009", "mek:ChREBP", "ANIMAL_MECHANISM"),
    ("PMID:42460009", "mek:ChREBP", "EVIDENCE_LINK"),
    ("PMID:42460009", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:42460009", "mek:DNL", "EVIDENCE_LINK"),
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
    with ((C / "VA353-kanonik-v278.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ChREBP")

    with (C / "VA354-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41786251", "HUMAN UK Biobank exomes and CRISPR-edited HuH-7 hepatoma cells 2026 (J Lipid Res)",
                    "rare LYPLAL1 loss-of-function variants associated with lower liver fat and MASLD; LYPLAL1 knockout in hepatoma cells lowered triglycerides, raised PPARalpha and MLXIPL expression, increased mitochondrial beta-oxidation and reduced fatty-acid import",
                    "yes - EVIDENCE + PARTIAL (counter-direction: protection with raised MLXIPL) + DNL bridge"])
        w.writerow(["41407267", "MOUSE glycogen-synthase deficiency and AAV-GYS rescue in db/db mice 2026 (J Lipid Res)",
                    "hepatic glycogen-synthase loss caused lipid accumulation and injury aggravated by high-fat feeding through ChREBP and AKT-mTOR1-SREBP1 activation; suppressing either lipogenic factor reduced accumulation and AAV-GYS ameliorated steatosis in male db/db mice",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + DNL bridge"])
        w.writerow(["42460009", "HUMAN HepG2 steatosis model and high-sucrose/high-fat rat MASLD-MASH 2026 (Front Pharmacol)",
                    "JNK-inhibitor derivatives reduced intracellular triglyceride and suppressed de-novo-lipogenesis proteins including PKLR, FASN, ACACA, SCD1, SREBP1c and ChREBP, with reduced hepatic lipid accumulation and stiffness in rats",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (multi-target) + DNL bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA354")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:ChREBP")
    genuinely_new = after - before

    with (C / "VA354-kanonik-v279.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA353-matris-v289.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 187: ChREBP 37 -> 40 sources; LYPLAL1 loss protects against fatty liver while raising MLXIPL, glycogen-synthase deficiency drives lipid accumulation through ChREBP/SREBP1, and JNK-inhibitor derivatives suppress multiple lipogenic factors including ChREBP — VA354")
    with (C / "VA354-matris-v290.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA354-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 187)"])
        w.writerow(["target", "mek:ChREBP"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "41786251 protection came with increased MLXIPL expression; 41407267 ChREBP/SREBP1 suppression reduced lipid accumulation"])
        w.writerow(["bridges", "41786251, 41407267 and 42460009 -> DNL"])
        w.writerow(["already_in_graph", "42356398, 41973151, 41408829, 43024666, 42064763, 42626966, 41975073 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human genetics/cells and mouse/rat liver models; no hypothalamic ChREBP + fructose + appetite/leptin measurement"])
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
