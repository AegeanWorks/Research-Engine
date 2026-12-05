"""VA370 — 7. KURAL 203. UYGULAMA: mek:fMRI_food_cue (60 kenar, 39 kaynak).
  Denetim SIFIRDAN; 39-kaynak katmaninda fMRI_food_cue (alfabetik ilk;
  son hedef VA352'de 36→39 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    40773906 2026 (Appetite) — 45 kisi (BMI 29.5), gida ipucu fMRI:
             iştah duyumu artti, insula/motor aktivasyonu arttı,
             IFG-PrG bağlantısı AZALDI -> EVIDENCE + PARTIAL + iştah.
    42089273 2026 (Int J Eat Disord) — 96 ARFID genç, gida ipucu
             fMRI: cinsiyetlere göre HORMON veya BÖLGE AKTİVASYONU
             FARKI YOK -> MEASUREMENT_ABSENT + iştah.
    42938517 2026 (Behav Sci) — 172 kadın, gida go/no-go fMRI:
             bağlantı deseni Go tercihini MÜTEVAZİ öngördü, bağımsız
             doğrulama gerekli -> EVIDENCE + PARTIAL + iştah.

  -> farkli kaynak 39 -> 42; 10 kenar. K13 on-kayit: scratch/k13-va370.md.
  NOT: K5 aleyhte arama 42089273 (cinsiyet farkı yok), 42938517
       (mütevazi öngörü, doğrulama gerekli), 40773906 (kontrol
       bağlantısında azalma) ve 43051149/42949946/42657320/
       42477311/42834140/41495379/40806034 zaten grafikte, derlemeler
       birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+fMRI_food_cue+fruktoz+iştah/leptin beslisi
       acik; fMRI reward/interoceptif kortikal sinyal verir, hipotalamik
       fruktoz ölçümü yok (K12e korundu).
  Dedup uygulanir. Matris v306. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:40773906", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:40773906", "mek:fMRI_food_cue", "PARTIAL_MEASUREMENT"),
    ("PMID:40773906", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:42089273", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:42089273", "mek:fMRI_food_cue", "MEASUREMENT_ABSENT"),
    ("PMID:42089273", "mek:fMRI_food_cue", "PARTIAL_MEASUREMENT"),
    ("PMID:42089273", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:42938517", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:42938517", "mek:fMRI_food_cue", "PARTIAL_MEASUREMENT"),
    ("PMID:42938517", "mek:istah_davranis", "EVIDENCE_LINK"),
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
    with ((C / "VA369-kanonik-v294.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fMRI_food_cue")

    with (C / "VA370-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40773906", "HUMAN 45 healthy participants (mean BMI 29.5), food-cue fMRI with insula interoception focus 2026 (Appetite)",
                    "appetitive sensations rose and craving control fell after cue exposure; subjective appetite correlated with precentral gyrus, insula, inferior frontal gyrus, posterior cingulate and superior parietal activation, while insula-pragmatic motor connectivity showed reduced inferior frontal-precentral coupling",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (correlational BOLD) + appetite bridge"])
        w.writerow(["42089273", "HUMAN 96 children and adolescents with ARFID or subthreshold ARFID, food-cue fMRI plus ghrelin, CCK, PYY and oxytocin 2026 (International Journal of Eating Disorders)",
                    "contrary to the preregistered hypothesis there were no sex differences in ARFID clinical phenotypes, appetite-regulating hormone levels or food-cue brain activation in cognitive-control and reward regions",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no sex differences) + PARTIAL + appetite bridge"])
        w.writerow(["42938517", "HUMAN 172 young women with food go/no-go training and task-based fMRI in 162 2026 (Behavioral Sciences)",
                    "participants chose Go items above chance after training; task-modulated connectivity gave only modest cross-validated prediction of post-training Go-choice bias, with medial frontal, frontoparietal, motor and default-mode edges, and required independent validation",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (modest prediction, needs validation) + appetite bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA370")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:fMRI_food_cue")
    genuinely_new = after - before

    with (C / "VA370-kanonik-v295.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA369-matris-v305.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 203: food-cue fMRI 39 -> 42 sources; insula interoception couples food cues to motor appetite circuits, paediatric ARFID shows no sex differences in hormones or cue activation, and go/no-go connectivity only modestly predicts later choice bias — VA370")
    with (C / "VA370-matris-v306.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA370-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 203)"])
        w.writerow(["target", "mek:fMRI_food_cue"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "40773906 food cues raised appetite while reducing inferior-frontal to motor coupling; 42089273 no expected sex differences"])
        w.writerow(["null_result", "42089273 no sex differences in ARFID phenotype, appetite hormones or food-cue brain activation; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "all three -> appetite via food-cue paradigms; 42089273 additionally measured ghrelin, CCK, PYY and oxytocin"])
        w.writerow(["scope_note", "42938517 prediction was modest and explicitly awaited independent validation; recorded with PARTIAL_MEASUREMENT"])
        w.writerow(["already_in_graph", "43051149, 42949946, 42657320, 42477311, 42834140, 41495379, 40806034 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human food-cue fMRI only; no hypothalamic fructose + fMRI cue + appetite/leptin measurement in one record"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"fMRI_food_cue sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
