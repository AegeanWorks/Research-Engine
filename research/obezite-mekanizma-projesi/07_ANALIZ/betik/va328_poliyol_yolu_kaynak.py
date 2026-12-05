"""VA328 — 7. KURAL 161. UYGULAMA: mek:poliyol_yolu (53 kenar, 32 kaynak).
  Denetim SIFIRDAN; 32-kaynak katmaninda yalnizca poliyol_yolu kaldi
  (son dogrudan hedef VA309'da 29→32 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    41380895 2026 (Int J Biol Macromol) — IPF hasta serumi ve bleomisin
             fare/sican: AR artmis, aktivite fibroz skoruyla KOREL;
             AR knockdown M2/fibrozu azaltti; ERK-MYC→FASN/ACC1 de novo
             yag asidi sentezi; epalrestat iyilestirdi -> ANIMAL +
             EVIDENCE(insan) + PARTIAL + DNL koprusu.
    41089670 2025 (JIMD Rep) — Tek PMM2-CDG hastasinda 36 ay govorestat
             (AR inhibitörü): tam kan sorbitol doz bagli NORMALE döndü,
             transaminaz/klotting/NPCRS iyilesti; TEK HASTA, KONTROL
             YOK, birincil sonuç GüVENLİK -> EVIDENCE + MEASUREMENT_ABSENT
             + PARTIAL.
    42644122 2026 (RSC Adv) — 4-aminokalkon çift inhibitörler STZ
             sicanlarda glisemi, kilo, lipid ve karaciger belirteçlerini
             iyilestirdi -> ANIMAL + PARTIAL.

  -> farkli kaynak 32 -> 35; 10 kenar. K13 on-kayit: scratch/k13-va328.md.
  NOT: K5 aleyhte arama 41089670 (tek hasta, kontrol yok, birincil
       sonuç güvenlik), 41380895 (AR aktivitesi fibrozla korele ama
       inhibisyon koruyucu) ve 42644122'i (cok hedefli, mekanizma
       belirsiz) getirdi; 40837338/41154825/41998215/42480131/
       43016920/42910225/42653001/39891559 zaten grafikte, derlemeler
       birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+poliyol_yolu+fruktoz+iştah/leptin beslisi
       acik; akciger/bohrek/karaciger ve tek-hasta CDG, merkez yok (K12e).
  Dedup uygulanir. Matris v264. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41380895", "mek:poliyol_yolu", "ANIMAL_MECHANISM"),
    ("PMID:41380895", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:41380895", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
    ("PMID:41380895", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:41089670", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:41089670", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
    ("PMID:41089670", "mek:poliyol_yolu", "MEASUREMENT_ABSENT"),
    ("PMID:42644122", "mek:poliyol_yolu", "ANIMAL_MECHANISM"),
    ("PMID:42644122", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:42644122", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA327-kanonik-v252.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:poliyol_yolu")

    with (C / "VA328-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41380895", "HUMAN IPF serum plus MOUSE/RAT bleomycin fibrosis 2026 (Int J Biol Macromol)",
                    "aldose reductase expression and activity were elevated in patient serum and rodent lung and correlated with fibrosis scores; AR knockdown reduced fibrosis and M2 macrophages through ERK-MYC-dependent FASN/ACC1 de-novo fatty-acid synthesis, and epalrestat ameliorated fibrosis",
                    "yes - ANIMAL_MECHANISM + EVIDENCE (human correlation) + PARTIAL + DNL bridge"])
        w.writerow(["41089670", "HUMAN single PMM2-CDG patient, 36-month govorestat expanded-access treatment 2025 (JIMD Rep)",
                    "the brain-penetrant aldose-reductase inhibitor was well tolerated, whole-blood sorbitol normalised dose-dependently at 30 mg/kg, and transaminases, clotting factors and the Nijmegen CDG rating scale improved",
                    "yes - EVIDENCE + PARTIAL (n=1, primary endpoint was safety) + MEASUREMENT_ABSENT (no controlled comparison)"])
        w.writerow(["42644122", "RAT streptozotocin diabetes, 4-aminochalcone dual alpha-glucosidase/aldose-reductase inhibitors 2026 (RSC Adv)",
                    "nanomolar alpha-glucosidase and micromolar aldose-reductase inhibition accompanied by improved glycaemic control, body weight, lipid profile and hepatic biomarkers in diabetic rats",
                    "yes - ANIMAL_MECHANISM + PARTIAL (multi-target compounds, mechanism not isolated)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA328")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:poliyol_yolu")
    genuinely_new = after - before

    with (C / "VA328-kanonik-v253.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA327-matris-v263.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 161: polyol pathway 32 -> 35 sources; aldose reductase drives fibrotic M2 polarisation through ERK-MYC/FASN-ACC1 de-novo lipogenesis, a single-patient AR-inhibitor case normalises blood sorbitol without a controlled comparison, and dual alpha-glucosidase/AR inhibitors improve diabetic rat biochemistry — VA328")
    with (C / "VA328-matris-v264.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA328-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 161)"])
        w.writerow(["target", "mek:poliyol_yolu"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "41089670 single-patient expanded-access case with safety as primary endpoint and no controlled comparison; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "41380895 -> DNL via ERK-MYC/FASN-ACC1"])
        w.writerow(["already_in_graph", "40837338, 41154825, 41998215, 42480131, 43016920, 42910225, 42653001, 39891559 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human IPF serum and a single CDG patient plus rodent fibrosis/diabetes; no hypothalamic polyol-pathway + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"poliyol_yolu sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
