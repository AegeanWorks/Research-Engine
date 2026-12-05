"""VA345 — 7. KURAL 178. UYGULAMA: mek:fNIRS (63 kenar, 35 kaynak).
  Denetim SIFIRDAN; 35-kaynak katmaninda fNIRS (alfabetik ilk; son
  hedef VA327'de 32→35 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    38021247 2023 (Front Hum Neurosci) — BED + fazla kilolu/obez
             hastalarda EEG/rtfNIRS-GD: zihinsel stratejilerden
             "Imagination/Behavior/Thought" basariyi artirdi,
             "Concentration" OZNESEL BASARIYI AZALTTI -> EVIDENCE +
             PARTIAL (KARŞI-YÖN) + iştah/fMRI köprüleri.
    43069238 2026 (NPJ Sci Food) — Üç tanen eşit astringency
             yoğunluğunda FARKLI beyin yaniti; fNIRS ventromedial
             PFC kanal 6'da oksijen hemoglobin değişimi -> EVIDENCE +
             PARTIAL + bölge özgüllüğü.
    42449279 2026 (BMC Psychiatry) — tPBM RCT: prefrontal oksijenasyon
             artti, doğru reddetme iyilesti AMA CINSIYET FARKI YOK
             -> EVIDENCE + PARTIAL + MEASUREMENT_ABSENT.

  -> farkli kaynak 35 -> 38; 9 kenar. K13 on-kayit: scratch/k13-va345.md.
  NOT: K5 aleyhte arama 38021247 ("Concentration" stratejisi olumsuz),
       42449279 (cinsiyet farkı yok), 43069238 (eşit yoğunlukta
       farklı sinyal) ve 40457443'ü (tDCS+egzersiz içgörü azaltti)
       getirdi; 42018158/41498449/34215149/33371197/31798434/
       42545988/42189484/37512521 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+fNIRS+fruktoz+iştah/leptin beslisi acik;
       insan prefrontal/kortikal fNIRS; hipotalamus derin yapı,
       fruktoz/leptin aynı protokolde yok (K12e korundu).
  Dedup uygulanir. Matris v281. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:38021247", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:38021247", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:38021247", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:38021247", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:43069238", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:43069238", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:42449279", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:42449279", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:42449279", "mek:fNIRS", "MEASUREMENT_ABSENT"),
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
    with ((C / "VA344-kanonik-v269.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fNIRS")

    with (C / "VA345-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["38021247", "HUMAN adults with binge-eating disorder and overweight/obesity, EEG/rtfNIRS neurofeedback 2023 (Front Hum Neurosci)",
                    "eight mental-strategy categories were identified during individually appetitive food cues; imagination, behaviour and thought predicted EEG-neurofeedback regulation success, while concentration negatively predicted subjective success",
                    "yes - EVIDENCE + PARTIAL (counter-direction for concentration) + appetite/food-cue bridges"])
        w.writerow(["43069238", "HUMAN sensory plus EEG/fNIRS study of three tannins at matched astringency 2026 (NPJ Science of Food)",
                    "iso-intense tannins evoked distinct brain and sensory responses ordered wine tannin above tannic acid above grape tannin, with frontal EEG dominance and fNIRS oxygenated-haemoglobin changes most prominent at ventromedial prefrontal channel 6",
                    "yes - EVIDENCE + PARTIAL (region-specific, iso-intensity divergence)"])
        w.writerow(["42449279", "HUMAN randomized trial of transcranial photobiomodulation in adults with ADHD 2026 (BMC Psychiatry)",
                    "active 1064 nm prefrontal stimulation increased correct rejections and raised fNIRS prefrontal oxyhaemoglobin and total haemoglobin versus sham, with no sex differences in effects and only exploratory medication-subgroup findings",
                    "yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (no sex differences)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA345")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:fNIRS")
    genuinely_new = after - before

    with (C / "VA345-kanonik-v270.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA344-matris-v280.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 178: fNIRS 35 -> 38 sources; mental strategies predict food-cue neurofeedback success in binge-eating disorder, iso-intense tannins evoke distinct frontal oxygenation patterns, and prefrontal photobiomodulation raises fNIRS oxygenation without sex differences — VA345")
    with (C / "VA345-matris-v281.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA345-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 178)"])
        w.writerow(["target", "mek:fNIRS"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "38021247 concentration strategy negatively predicted subjective neurofeedback success; 43069238 iso-intense stimuli produced distinct cortical responses"])
        w.writerow(["null_result", "42449279 no sex differences in photobiomodulation effects; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "38021247 -> appetite and food-cue reactivity"])
        w.writerow(["already_in_graph", "42018158, 41498449, 34215149, 33371197, 31798434, 42545988, 42189484, 37512521 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human prefrontal fNIRS studies; no hypothalamic fNIRS + fructose + appetite/leptin measurement"])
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
