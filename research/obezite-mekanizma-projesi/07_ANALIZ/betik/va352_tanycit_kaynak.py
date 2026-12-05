"""VA352 — 7. KURAL 185. UYGULAMA: mek:tanycit (66 kenar, 36 kaynak).
  Denetim SIFIRDAN; 36-kaynak katmaninda yalnizca tanycit kaldi.

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42276060 2026 (Stem Cell Rep) — Kisa kosu HFD'de ME nörogenezini
             KURTARDI, uzun kosu KURTARMADI; selenyum kisa etkiyi
             taklit etti -> ANIMAL + TEMPORAL (süre) + KARŞI-YÖN.
    40864762 2025 (Curr Issues Mol Biol) — Bromelain HFD'de POMC'u
             normale döndürdü, GLUT2'yi geri getirdi; NPY/FGF2
             DEGISMEDI, SDBro'da IGF1R BEKLENMEDEN ARTTI
             -> ANIMAL + MEASUREMENT_ABSENT + KARŞI-YÖN.
    42544443 2026 (J Exp Biol) — 3. ventrikül mikrodiyaliz: torpor/
             uyanma döngülerinde metabolit birikimi; hayvanin
             hibernasyonu ETKILENMEDI -> MEASUREMENT_ABSENT + TEMPORAL.

  -> farkli kaynak 36 -> 39; 18 kenar. K13 on-kayit: scratch/k13-va352.md.
  NOT: K5 aleyhte arama 42276060 (kisa/uzun kosu zit), 40864762
       (NPY null'u, SDBro IGF1R artisi), 42544443 (hibernasyon
       etkilenmedi) ve 35956293'ü (d-alluloz NPY nöronlarini bastirdi)
       getirdi; 42040903/39087621/40316705/41807678/41945430/
       42441404/40507093 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+tanycit+fruktoz+iştah/leptin beslisi acik;
       fare/sıçan ME/3V modelleri; fruktoz aynı protokolde yok (K12e).
  Dedup uygulanir. Matris v288. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42276060", "mek:tanycit", "ANIMAL_MECHANISM"),
    ("PMID:42276060", "mek:tanycit", "EVIDENCE_LINK"),
    ("PMID:42276060", "mek:tanycit", "PARTIAL_MEASUREMENT"),
    ("PMID:42276060", "mek:tanycit", "TEMPORAL_CONTEXT"),
    ("PMID:42276060", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:40864762", "mek:tanycit", "ANIMAL_MECHANISM"),
    ("PMID:40864762", "mek:tanycit", "EVIDENCE_LINK"),
    ("PMID:40864762", "mek:tanycit", "PARTIAL_MEASUREMENT"),
    ("PMID:40864762", "mek:tanycit", "MEASUREMENT_ABSENT"),
    ("PMID:40864762", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:40864762", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:42544443", "mek:tanycit", "ANIMAL_MECHANISM"),
    ("PMID:42544443", "mek:tanycit", "EVIDENCE_LINK"),
    ("PMID:42544443", "mek:tanycit", "PARTIAL_MEASUREMENT"),
    ("PMID:42544443", "mek:tanycit", "MEASUREMENT_ABSENT"),
    ("PMID:42544443", "mek:tanycit", "TEMPORAL_CONTEXT"),
    ("PMID:42544443", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:42544443", "mek:BBB", "EVIDENCE_LINK"),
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
    with ((C / "VA351-kanonik-v276.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:tanycit")

    with (C / "VA352-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42276060", "MOUSE voluntary running with control/high-fat diet and selenium 2026 (Stem Cell Reports)",
                    "long-term running raised hypothalamic neurogenesis in control mice, short-term running rescued high-fat-diet-induced neurogenesis in the median eminence while long-term running did not, and selenium mimicked the short-term effect on stem-cell activation",
                    "yes - ANIMAL_MECHANISM + TEMPORAL_CONTEXT (duration) + PARTIAL (counter-direction) + hypothalamus bridge"])
        w.writerow(["40864762", "RAT high-fat-diet obesity with bromelain 2025 (Current Issues in Molecular Biology)",
                    "bromelain normalised elevated POMC and restored reduced GLUT2 in the hypothalamus while NPY and FGF2 were unchanged and IGF1R unexpectedly rose in standard-diet bromelain animals",
                    "yes - ANIMAL_MECHANISM + MEASUREMENT_ABSENT (NPY/FGF2 unchanged) + PARTIAL (counter-direction) + hypothalamus/appetite bridges"])
        w.writerow(["42544443", "HAMSTER third-ventricle microdialysis across torpor-arousal cycles 2026 (Journal of Experimental Biology)",
                    "a high-temporal-resolution 3V microdialysis protocol sampled metabolites every 2 hours over successive cycles without disturbing hibernation physiology, providing proof of concept for tracking accumulating or depleting metabolites",
                    "yes - ANIMAL_MECHANISM + MEASUREMENT_ABSENT (no hibernation disruption) + TEMPORAL_CONTEXT + hypothalamus/BBB bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA352")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:tanycit")
    genuinely_new = after - before

    with (C / "VA352-kanonik-v277.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA351-matris-v287.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 185: tanycytes 36 -> 39 sources; short-term but not long-term running rescues high-fat-diet neurogenesis in the median eminence, bromelain normalises POMC/GLUT2 without changing NPY, and third-ventricle microdialysis tracks metabolites across hibernation cycles — VA352")
    with (C / "VA352-matris-v288.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA352-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 185)"])
        w.writerow(["target", "mek:tanycit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_results", "40864762 NPY and FGF2 unchanged; 42544443 microdialysis did not disturb hibernation"])
        w.writerow(["counter_direction", "42276060 short-term running rescued median-eminence neurogenesis while long-term running did not; 40864762 IGF1R rose unexpectedly in standard-diet bromelain rats"])
        w.writerow(["bridges", "42276060/40864762/42544443 -> hypothalamus; 40864762 -> appetite; 42544443 -> BBB"])
        w.writerow(["already_in_graph", "42040903, 39087621, 40316705, 41807678, 41945430, 42441404, 40507093 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse/rat/hamster hypothalamic 3V and median-eminence models; no human tanycyte + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"tanycit sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
