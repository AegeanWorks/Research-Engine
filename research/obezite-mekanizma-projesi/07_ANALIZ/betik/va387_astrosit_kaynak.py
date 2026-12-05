"""VA387 — 7. KURAL 220. UYGULAMA: mek:astrosit (59 kenar, 42 kaynak).
  Denetim SIFIRDAN; 42-kaynak katmaninda astrosit (alfabetik ilk; son
  hedef VA358'de 41→42 oldu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42928981 2026 (Mol Nutr Food Res) — Anne D eksikliği, hipotalamus:
             nöronal/sinaptik belirteçler değişti AMA ASTROSİT
             belirteçleri büyük ölçüde DEĞİŞMEDİ; erkeklerde melanokortin
             yolu -> MEASUREMENT_ABSENT + POMC/hipotalamus.
    41493797 2026 (Glia) — ALS fare/insan astrosit, FA yükü: LDH
             inhibisyonu ve LDHA KO lipid damlacıklarını AZALTTI ->
             ANIMAL + PARTIAL (KARŞI-YÖN) + DNL.
    42834036 2026 (Nat Commun) — Hipokampal astrosit p110α KO:
             glikoliz azaldı, solunum arttı, L-serin ile kurtarıldı
             -> ANIMAL + PARTIAL + hipokampus.

  -> farkli kaynak 42 -> 45; 13 kenar. K13 on-kayit: scratch/k13-va387.md.
  NOT: K5 aleyhte arama 42928981 (astrosit belirteçleri sabit),
       41493797 (LDH inhibisyonu koruyucu), 42834036 (KO bozdu,
       L-serin kurtardı) ve 40624006'yu (striatum astrosit metabolizma)
       getirdi; 43037139/42811021/42997298/42441404/41839685/
       42936480 zaten grafikte, derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+astrosit+fruktoz+iştah/leptin beslisi acik;
       fare/insan astrosit; merkezi fruktoz ölçümü yok (K12e korundu).
  Dedup uygulanir. Matris v323. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42928981", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:42928981", "mek:astrosit", "MEASUREMENT_ABSENT"),
    ("PMID:42928981", "mek:astrosit", "PARTIAL_MEASUREMENT"),
    ("PMID:42928981", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:42928981", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:41493797", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:41493797", "mek:astrosit", "ANIMAL_MECHANISM"),
    ("PMID:41493797", "mek:astrosit", "PARTIAL_MEASUREMENT"),
    ("PMID:41493797", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:42834036", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:42834036", "mek:astrosit", "ANIMAL_MECHANISM"),
    ("PMID:42834036", "mek:astrosit", "PARTIAL_MEASUREMENT"),
    ("PMID:42834036", "mek:hipokampus", "EVIDENCE_LINK"),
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
    with ((C / "VA386-kanonik-v311.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:astrosit")

    with (C / "VA387-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42928981", "MOUSE maternal vitamin-D deficiency, hypothalamus and whole-brain gene expression across sexes 2026 (Molecular Nutrition & Food Research)",
                    "maternal deficiency increased neuronal-differentiation and synaptogenesis markers in both sexes, but astrocyte-related marker mRNA remained largely unchanged; male offspring showed broader hypothalamic transcriptomic changes including melanocortin-pathway and synaptic genes",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (astrocyte markers unchanged) + PARTIAL + POMC/hypothalamus bridges"])
        w.writerow(["41493797", "MOUSE and human transdifferentiated astrocytes, fatty-acid overload with lactate-dehydrogenase inhibition or LDHA ablation 2026 (Glia)",
                    "fatty-acid overload increased astrocytic lipid droplets coupled to NF-kB inflammation and motor-neuron toxicity; pharmacological LDH inhibition and genetic LDHA ablation reduced lipid-droplet accumulation in mouse and human ALS-linked astrocytes",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: LDH loss protective) + lipid-metabolism bridge"])
        w.writerow(["42834036", "MOUSE hippocampal astrocyte-specific p110alpha deletion with L-serine rescue 2026 (Nature Communications)",
                    "p110alpha deletion reduced glycolytic flux, enhanced mitochondrial respiration, impaired NMDA-receptor activation during LTP and caused memory deficits; D-serine or L-serine rescued LTP and in-vivo L-serine rescued memory",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: deletion impairing, serine rescuing) + hippocampus bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA387")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:astrosit")
    genuinely_new = after - before

    with (C / "VA387-kanonik-v312.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA386-matris-v322.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 220: astrocytes 42 -> 45 sources; maternal vitamin-D deficiency alters neuronal but not astrocytic markers, LDH loss clears fatty-acid-driven lipid droplets in human and mouse astrocytes, and astrocytic PI3K p110alpha loss rewires glycolysis with serine-rescuable memory deficits — VA387")
    with (C / "VA387-matris-v323.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA387-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 220)"])
        w.writerow(["target", "mek:astrosit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "41493797 LDH inhibition and LDHA ablation reduced astrocytic lipid droplets; 42834036 p110alpha deletion impaired plasticity with L-serine rescue"])
        w.writerow(["null_result", "42928981 astrocyte-related marker expression remained largely unchanged despite neuronal and melanocortin changes; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "42928981 -> POMC/hypothalamus; 41493797 -> lipid metabolism; 42834036 -> hippocampus"])
        w.writerow(["already_in_graph", "43037139, 42811021, 42997298, 42441404, 41839685, 42936480 present; reviews/preprints excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse models plus human transdifferentiated astrocytes; no hypothalamic astrocyte + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"astrosit sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
