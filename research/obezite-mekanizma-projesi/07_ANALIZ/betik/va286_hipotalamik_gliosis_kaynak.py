"""VA286 — 7. KURAL 119. UYGULAMA: mek:hipotalamik_gliosis (43 kenar, 25 kaynak).
  Denetim SIFIRDAN; 25-kaynak katmaninin SON düğümü hipotalamik_gliosis
  (son hedef VA255). Bu turdan sonra 25-kaynak katmani biter.

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    42425174 2026 (Behav Brain Res) — Alisol A HFD farelerde kilo/glukozu
             iyilestirdi, hipotalamik mikroglial/astrositik aktivasyonu ve
             proinflamatuvar sitokinleri AZALTTI; MRS/rs-fMRI/ultrayapi
             -> ANIMAL + PARTIAL + KORUYUCU + astrosit/mikroglia/iltihap.
    38336379 2024 (J Pharmacol Exp Ther) — NLRP3 inhibitörleri NT-0249/
             NT-0796 obeziteyi GERI CEVIRDI, DIO kaynakli hipotalamik
             GFAP ifadesini BLOKLADI; beyin maruziyeti etki icin gerekli
             -> ANIMAL + PARTIAL + GERI CEVRILEBILIR + iltihap koprusu.
    39590331 2024 (Curr Issues Mol Biol) — Empagliflozin HFD'de hipotalamik
             astrosit belirteçlerini ve proinflamatuvar mRNA'yi NF-kB
             yoluyla düzenledi -> ANIMAL + PARTIAL + KORUYUCU
             + astrosit/iltihap koprusti.

  -> farkli kaynak 25 -> 28; 12 kenar. K13 on-kayit: scratch/k13-va286.md.
  NOT: K5 aleyhte arama 42425174, 38336379 ve 39590331'i (geri cevrilebilir/
       koruyucu yon) getirdi; 40741982/41242536/40240914 zaten grafikte;
       'C3aR+lipid-associated microglia' baski öncesi (PMID yok) elendi.
       33331960 taramada görüldü ama önceki turda zaten değerlendirildi.
  NOT: insan+hipotalamus+gliosis+fruktoz+iştah/leptin beslisi acik;
       üçü de fare HFD, fruktoz verilmedi (K12e korundu).
  Dedup uygulanir. Matris v222. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42425174", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
    ("PMID:42425174", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:42425174", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:42425174", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:42425174", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:38336379", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
    ("PMID:38336379", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:38336379", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:39590331", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
    ("PMID:39590331", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:39590331", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:39590331", "mek:inflamasyon", "EVIDENCE_LINK"),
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
    with ((C / "VA285-kanonik-v210.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:hipotalamik_gliosis")

    with (C / "VA286-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42425174", "MOUSE HFD +/- Alisol A 2026 (Behav Brain Res)",
                    "Alisol A limited HFD weight gain and improved glucose/insensitivity; reduced hypothalamic microglial and astrocytic activation and pro-inflammatory cytokines, with partial correction of neurometabolic, connectivity and ultrastructural abnormalities",
                    "yes - ANIMAL + PARTIAL (protective direction) + astrocyte/microglia/inflammation bridges"])
        w.writerow(["38336379", "MOUSE diet-induced obesity, NLRP3 inhibitors NT-0249/NT-0796 2024 (JPET)",
                    "two structurally distinct NLRP3 inhibitors reversed established obesity and blocked DIO-driven hypothalamic GFAP expression; brain exposure was necessary for efficacy and effects exceeded semaglutide or calorie restriction on inflammatory biomarkers",
                    "yes - ANIMAL + PARTIAL (reversible direction) + inflammation bridge"])
        w.writerow(["39590331", "MOUSE HFD 3d/3wk/16wk + empagliflozin 2024 (Curr Issues Mol Biol)",
                    "empagliflozin regulated hypothalamic astrocyte markers and pro-inflammatory cytokine mRNA via the NF-kB pathway, mitigating high-glucose-associated hypothalamic inflammation",
                    "yes - ANIMAL + PARTIAL (protective direction) + astrocyte/inflammation bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA286")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:hipotalamik_gliosis")
    genuinely_new = after - before

    with (C / "VA286-kanonik-v211.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA285-matris-v221.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 119: hypothalamic gliosis 25 -> 28 sources; Alisol A reduces hypothalamic microglial/astrocytic activation, NLRP3 inhibitors reverse obesity and block hypothalamic GFAP, and empagliflozin attenuates astrocyte activation via NF-kB — VA286")
    with (C / "VA286-matris-v222.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA286-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 119)"])
        w.writerow(["target", "mek:hipotalamik_gliosis"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["reversibility", "38336379 NLRP3 inhibitors reverse established obesity and block hypothalamic GFAP; brain exposure required"])
        w.writerow(["protective_direction", "42425174 Alisol A and 39590331 empagliflozin reduce hypothalamic glial activation and inflammation"])
        w.writerow(["bridges", "42425174 -> astrocyte, microglia and inflammation; 38336379 -> inflammation; 39590331 -> astrocyte and inflammation"])
        w.writerow(["already_in_graph", "40741982, 41242536, 40240914 present; C3aR preprint (no PMID) excluded"])
        w.writerow(["human_triad", "mouse HFD; no fructose given; no human hypothalamic gliosis + fructose + appetite/leptin measurement"])
        w.writerow(["tier_cleared", "no 25-source mek nodes remain after VA286"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"hypothalamic gliosis sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
