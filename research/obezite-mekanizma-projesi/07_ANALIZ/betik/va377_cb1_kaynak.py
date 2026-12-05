"""VA377 — 7. KURAL 210. UYGULAMA: mek:CB1 (82 kenar, 41 kaynak).
  Denetim SIFIRDAN; 41-kaynak katmaninda CB1 (alfabetik ilk; son
  hedef VA359'te 38→41 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    43093355 2026 (Pharmaceuticals) — Yaşlı sıçan, ∆9-THCA ekstresi:
             kilo kaybı azaldı, nöroinflamasyon stabilize oldu AMA
             dayanıklılık DOZ BAĞIMLI AZALDI -> ANIMAL + PARTIAL
             (KARŞI-YÖN) + astrosit/mikroglia/hipokampus.
    42110069 2026 (Cureus) — Sıçan MCAO + OGD/R: propofol infarktı
             azalttı; CB1 antagonisti koruyuculuğu ORTADAN KALDIRDI
             -> EVIDENCE + ANIMAL + PARTIAL + CBF (inme kapsami).
    41406822 2026 (Poult Sci) — Tavuk ICV LEAP-2 yemeği azalttı;
             CB1 antagonisti etkileşim sonucu core abstract'te
             ÇÖZÜLEMEDİ -> EVIDENCE + MEASUREMENT_ABSENT (CB1
             atfedilemez) + PARTIAL + iştah (kanatlı kapsami).

  -> farkli kaynak 41 -> 44; 14 kenar. K13 on-kayit: scratch/k13-va377.md.
  NOT: K5 aleyhte arama 41406822 (CB1 etkileşimi belirsiz), 42110069
       (antagonist koruyuculuğu bozdu), 43093355 (kilo korundu ama
       performans düştü) ve 41781471/42867128'i getirdi;
       42004545/40777046/41751183/42921228/42272837/41867680/
       42113966/42662580/42965085 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+CB1+fruktoz+iştah/leptin beslisi acik;
       sıçan/tavuk; 41406822'nin CB1 özgül sonucu abstractte yok
       (K12e korundu).
  Dedup uygulanir. Matris v313. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:43093355", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:43093355", "mek:CB1", "ANIMAL_MECHANISM"),
    ("PMID:43093355", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:43093355", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:43093355", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:43093355", "mek:hipokampus", "EVIDENCE_LINK"),
    ("PMID:42110069", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:42110069", "mek:CB1", "ANIMAL_MECHANISM"),
    ("PMID:42110069", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:42110069", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:41406822", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:41406822", "mek:CB1", "MEASUREMENT_ABSENT"),
    ("PMID:41406822", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:41406822", "mek:istah_davranis", "EVIDENCE_LINK"),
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
    with ((C / "VA376-kanonik-v301.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CB1")

    with (C / "VA377-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["43093355", "RAT naturally aged, chronic intermittent delta9-THCA-enriched cannabis extract 2026 (Pharmaceuticals)",
                    "the extract was systemically safe, attenuated age-related weight loss and shifted hippocampal microglial, astrocytic and apoptotic markers toward stability, but produced a dose-dependent reduction in peak treadmill endurance driven by task refusal rather than neuromotor impairment",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: metabolic maintenance at the cost of endurance) + astrocyte/microglia/hippocampus bridges"])
        w.writerow(["42110069", "RAT middle-cerebral-artery occlusion and primary-neuron oxygen-glucose deprivation, propofol with CB1 antagonist 2026 (Cureus)",
                    "propofol reduced infarct volume, improved neurological outcome, lowered oxidative stress and raised anandamide and 2-arachidonoylglycerol; a CB1 antagonist abolished protection in both in vivo and in vitro models",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: antagonist removed protection; stroke rather than metabolic scope) + CBF bridge"])
        w.writerow(["41406822", "CHICKEN broilers, intracerebroventricular LEAP-2 alone or with CB1/CB2 antagonists 2026 (Poultry Science)",
                    "ICV LEAP-2 at 1.5 and 3 nmol significantly decreased cumulative food intake; the core abstract is truncated before reporting the CB1-antagonist interaction result, so a CB1-specific contribution cannot be attributed from this record",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (CB1 attribution not resolvable) + PARTIAL (avian scope, truncated abstract) + appetite bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA377")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CB1")
    genuinely_new = after - before

    with (C / "VA377-kanonik-v302.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA376-matris-v312.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 210: CB1 41 -> 44 sources; chronic THCA preserves aged-body mass while lowering endurance, propofol neuroprotection requires CB1 signalling after ischemia, and LEAP-2 hypophagia in chickens has no CB1-specific result in the core abstract — VA377")
    with (C / "VA377-matris-v313.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA377-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 210)"])
        w.writerow(["target", "mek:CB1"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "43093355 metabolic maintenance came at the cost of peak endurance; 42110069 CB1 antagonist abolished propofol protection"])
        w.writerow(["null_result", "41406822 no CB1-specific interaction result available in the EPMC core abstract; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "43093355 -> astrocyte/microglia/hippocampus; 42110069 -> CBF; 41406822 -> appetite"])
        w.writerow(["scope_note", "42110069 is a stroke model and 41406822 is avian with a truncated abstract; both recorded with PARTIAL_MEASUREMENT"])
        w.writerow(["already_in_graph", "42004545, 40777046, 41751183, 42921228, 42272837, 41867680, 42113966, 42662580, 42965085 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "rat and chicken models; no human hypothalamic CB1 + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"CB1 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
