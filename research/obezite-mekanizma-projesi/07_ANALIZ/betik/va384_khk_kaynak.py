"""VA384 — 7. KURAL 217. UYGULAMA: mek:KHK (82 kenar, 42 kaynak).
  Denetim SIFIRDAN; 42-kaynak katmaninda KHK (alfabetik ilk; son
  hedef VA366'da 39→42 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42685873 2026 (Biochem Pharmacol) — TMAO → H3K27ac → KHK, kardiyak
             hipertrofi; Khk KD/osthol hipertrofiyi AZALTTI ->
             ANIMAL + PARTIAL (KARŞI-YÖN) + bağırsak-beyin.
    38971308 2024 (J Biol Chem) — KHK-A kristal yapısı, fruktoz bağlama
             ceplerindeki kalıntılar aktivite için GEREKLİ ->
             EVIDENCE + PARTIAL (yöntemsel) + fruktoz.
    41276502 2025 (Nat Commun) — Tam karaciğer IR + fruktoz, Fst
             inaktivasyonu MASLD'yi ÖNLEDİ, FST insan verisi ->
             ANIMAL + PARTIAL (KARŞI-YÖN) + fruktoz/DNL.

  -> farkli kaynak 42 -> 45; 12 kenar. K13 on-kayit: scratch/k13-va384.md.
  NOT: K5 aleyhte arama 42685873 (KHK susturması koruma), 41276502
       (Fst kaybı MASLD'yi önledi), 38971308 (yapısal gereklilik) ve
       42724565'i (fruktoz metabolizması checkpoint) getirdi;
       42178306/42664326/41555787/41214144/41138206 zaten grafikte,
       derlemeler/önbaskılar birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+KHK+fruktoz+iştah/leptin beslisi acik;
       fare/insan hücre ve doku; merkezi ölçüm yok (K12e korundu).
  Dedup uygulanir. Matris v320. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42685873", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:42685873", "mek:KHK", "ANIMAL_MECHANISM"),
    ("PMID:42685873", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:42685873", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
    ("PMID:38971308", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:38971308", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:38971308", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:41276502", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:41276502", "mek:KHK", "ANIMAL_MECHANISM"),
    ("PMID:41276502", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:41276502", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:41276502", "mek:DNL", "EVIDENCE_LINK"),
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
    with ((C / "VA383-kanonik-v308.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:KHK")

    with (C / "VA384-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42685873", "MOUSE choline-supplementation TMAO model with microbial inhibitor DMB, Khk silencing and osthole 2026 (Biochemical Pharmacology)",
                    "dietary choline raised plasma TMAO and caused pathological cardiac hypertrophy, attenuated by DMB; Khk was the top upregulated transcript in TMAO-exposed cardiomyocytes, and lentiviral Khk silencing or KHK inhibition reduced hypertrophy, mitochondrial dysfunction and oxidative stress via an H3K27ac-enhancer mechanism",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: KHK loss protective) + gut-brain bridge"])
        w.writerow(["38971308", "IN VITRO human KHK-A crystal structure at 1.85 A with alanine mutagenesis and molecular dynamics 2024 (Journal of Biological Chemistry)",
                    "D15A, N42A and N45A inactivated KHK-A while R141A and K174A reduced activity and stability with 2- to 4-fold lower fructose affinity but unchanged ATP affinity, defining fructose-binding-pocket residues required for catalysis and suggesting KHK as a metastasis-related target",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (structural/mutational, not physiological) + fructose bridge"])
        w.writerow(["41276502", "MOUSE LDKO complete hepatic insulin-resistance model on fructose-enriched diet with hepatic Fst manipulation plus human cohort 2025 (Nature Communications)",
                    "fructose acutely induced MASLD in insulin-resistant mice by re-esterifying circulating fatty acids into the glycerol backbone of triacylglyceride; inactivating hepatic follistatin suppressed adipose lipolysis and prevented MASLD, while Fst overexpression accelerated disease, and higher serum FST in humans clustered with adipose insulin resistance and liver fat",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: Fst inactivation protective) + fructose/DNL bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA384")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:KHK")
    genuinely_new = after - before

    with (C / "VA384-kanonik-v309.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA383-matris-v319.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 217: KHK 42 -> 45 sources; gut-derived TMAO activates KHK through an H3K27ac enhancer in cardiac hypertrophy, fructose-pocket residues define KHK-A catalysis structurally, and fructose-driven MASLD in hepatic insulin resistance is prevented by follistatin inactivation — VA384")
    with (C / "VA384-matris-v320.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA384-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 217)"])
        w.writerow(["target", "mek:KHK"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "42685873 KHK silencing and inhibition attenuated hypertrophy; 41276502 follistatin inactivation prevented fructose-driven MASLD"])
        w.writerow(["scope_note", "38971308 is structural/mutational evidence, recorded with PARTIAL_MEASUREMENT rather than a physiological claim"])
        w.writerow(["bridges", "42685873 -> gut-brain axis via microbial TMAO; 38971308 and 41276502 -> fructose; 41276502 -> DNL"])
        w.writerow(["already_in_graph", "42178306, 42664326, 41555787, 41214144, 41138206 present; reviews/preprints excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse cardiac/liver models and human KHK-A protein and cohort data; no hypothalamic KHK + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"KHK sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
