"""VA327 — 7. KURAL 160. UYGULAMA: mek:fNIRS (56 kenar, 32 kaynak).
  Denetim SIFIRDAN; 32-kaynak katmaninda fNIRS (alfabetik ilk; son hedef
  VA308'de 29→32 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    33615370 2023 (Soc Cogn Affect Neurosci) — rTMS+fNIRS RCT: dmPFC
             iTBS medial PFC aktivitesini artirdi AMA KADINLARDA
             yemek tüketimi sham'a göre PARADOKSAL ARTTI ->
             EVIDENCE + PARTIAL + KARŞI-YÖN + iştah/fMRI koprusti.
    33371197 2020 (Nutrients) — Tatli uyarI etiketleri fNIRS'de OFC/
             frontopolar/dlPFC hemodinamik yanitini degistirdi,
             mesajlar hatirlandi AMA YEME ÖLÇÜMÜ YOK ->
             EVIDENCE + MEASUREMENT_ABSENT + fMRI koprusu.
    31798434 2019 (Front Hum Neurosci) — Orta yogunluklu egzersiz
             yüksek kalorili gida gorusuntusune OFC aktivitesini ve
             acлик hissini ARTIRDI (dinlenme kontroluyle karsilastirmali)
             -> EVIDENCE + TEMPORAL_CONTEXT + iştah/fMRI koprusti.

  -> farkli kaynak 32 -> 35; 12 kenar. K13 on-kayit: scratch/k13-va327.md.
  NOT: K5 aleyhte arama 33615370 (dmPFC stimülasyonu kadinlarda yemeyi
       ARTIRDI), 33371197 (nöral yanit var ama yeme ölçümü yok) ve
       31798434'ü (egzersiz iştahi BASKILAMADI, artirdi) getirdi;
       42018158/41498449/34215149/42545988/41407205/41386336/
       42189484/42591853 zaten grafikte, derlemeler elendi.
  NOT: insan+fNIRS+fMRI_food_cue+iştah var AMA hipotalamus derin yapı
       ve fruktoz/leptin aynı protokolde yok; beşli açık (K12e).
  Dedup uygulanir. Matris v263. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:33615370", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:33615370", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:33615370", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:33615370", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:33371197", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:33371197", "mek:fNIRS", "MEASUREMENT_ABSENT"),
    ("PMID:33371197", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:31798434", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:31798434", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:31798434", "mek:fNIRS", "TEMPORAL_CONTEXT"),
    ("PMID:31798434", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:31798434", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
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
    with ((C / "VA326-kanonik-v251.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fNIRS")

    with (C / "VA327-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["33615370", "HUMAN 43 adults, sham-controlled iTBS of dlPFC/dmPFC with interleaved fNIRS 2023 (Soc Cogn Affect Neurosci)",
                    "dmPFC iTBS increased medial-prefrontal activity during delay discounting and dlPFC iTBS produced a neural-efficiency pattern, but females in the dmPFC group paradoxically increased snack consumption relative to sham",
                    "yes - EVIDENCE + PARTIAL (counter-direction, sex-moderated) + appetite/food-cue bridges"])
        w.writerow(["33371197", "HUMAN 78 participants, fNIRS response to graphical health warnings on sweets 2020 (Nutrients)",
                    "stop-sign and shocking warning labels altered haemodynamic responses in orbitofrontal, frontopolar and dorsolateral prefrontal cortex and were emotionally remembered, but actual food intake was not measured",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no intake measure) + food-cue bridge"])
        w.writerow(["31798434", "HUMAN 56 methamphetamine-dependent men, moderate versus high-intensity aerobic exercise with fNIRS 2019 (Front Hum Neurosci)",
                    "moderate-intensity exercise, unlike rest, significantly increased left orbitofrontal activation to high-calorie food images and subjective hunger, whereas high intensity did not show the same pattern",
                    "yes - EVIDENCE + PARTIAL + TEMPORAL_CONTEXT (exercise versus rest) + appetite/food-cue bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA327")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:fNIRS")
    genuinely_new = after - before

    with (C / "VA327-kanonik-v252.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA326-matris-v262.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 160: fNIRS 32 -> 35 sources; prefrontal theta-burst stimulation paradoxically raised snack intake in women, health-warning labels shifted prefrontal haemodynamics without measuring intake, and moderate exercise restored orbitofrontal food-cue responses and hunger — VA327")
    with (C / "VA327-matris-v263.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA327-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 160)"])
        w.writerow(["target", "mek:fNIRS"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "33615370 dmPFC iTBS paradoxically increased snack consumption in women; 31798434 moderate exercise increased rather than suppressed hunger and OFC food-cue activity"])
        w.writerow(["null_result", "33371197 warning labels changed prefrontal haemodynamics but food intake was not measured; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "33615370 and 31798434 -> appetite/food-cue; 33371197 -> food-cue"])
        w.writerow(["already_in_graph", "42018158, 41498449, 34215149, 42545988, 41407205, 41386336, 42189484, 42591853 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human prefrontal fNIRS only; hypothalamus is deep and fructose/leptin were not measured in the same protocol"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"fNIRS sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
