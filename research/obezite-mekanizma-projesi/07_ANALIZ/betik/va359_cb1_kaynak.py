"""VA359 — 7. KURAL 192. UYGULAMA: mek:CB1 (72 kenar, 38 kaynak).
  Denetim SIFIRDAN; 38-kaynak katmaninda CB1 (alfabetik ilk; son
  hedef VA341'de 35→38 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42856855 2026 (Front Endocrinol) — 93 çocukluk çağı başlangıçlı
             şiddetli obezite, ECS gen varyantları; FAAH R326P en
             destabilize, AMA taşıyıcı/kontrol antropometrik FARK YOK
             -> EVIDENCE + MEASUREMENT_ABSENT + PARTIAL.
    40458821 2025 (Exp Biol Med) — NEPE14 kannabinoid karışımı 24 hafta:
             ne hepatotoksisite ne MASH artışı, AMA KORUMADA YOK
             -> ANIMAL + MEASUREMENT_ABSENT (çift null) + PARTIAL.
    42278403 2026 (IJMS) — 2 hafta kannabinoid kombinasyonları kilo/
             glisemi/karaciğer patolojisini İYİLESTIRDI -> ANIMAL +
             EVIDENCE + PARTIAL + DNL koprusu.

  -> farkli kaynak 38 -> 41; 11 kenar. K13 on-kayit: scratch/k13-va359.md.
  NOT: K5 aleyhte arama 42856855 (taşıyıcılarda fark yok), 40458821
       (ne zarar ne fayda), 42278403 (kısa süreli iyileşme) ve 43093355
       (THCA nörokoruma ama dayanıklılık düşüşü) getirdi; 42004545/
       41096816/41751183/40777046/42719962/42921228/42272837/
       42965085/41867680 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+CB1+fruktoz+iştah/leptin beslisi acik;
       insan egzom, fare MASH modelleri; fruktoz aynı protokolde yok
       (K12e korundu).
  Dedup uygulanir. Matris v295. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42856855", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:42856855", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:42856855", "mek:CB1", "MEASUREMENT_ABSENT"),
    ("PMID:40458821", "mek:CB1", "ANIMAL_MECHANISM"),
    ("PMID:40458821", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:40458821", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:40458821", "mek:CB1", "MEASUREMENT_ABSENT"),
    ("PMID:42278403", "mek:CB1", "ANIMAL_MECHANISM"),
    ("PMID:42278403", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:42278403", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:42278403", "mek:DNL", "EVIDENCE_LINK"),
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
    with ((C / "VA358-kanonik-v283.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CB1")

    with (C / "VA359-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42856855", "HUMAN 93 adults with severe childhood-onset obesity, whole-exome sequencing 2026 (Front Endocrinol)",
                    "nine rare endocannabinoid-system variants were found in twelve individuals, with FAAH p.Arg326Pro the most predicted-destabilising and the only likely-pathogenic call; no anthropometric or metabolic parameter differed between carriers and non-carriers after multiple-testing correction, and in-silico calls were not functionally validated",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no carrier phenotype) + PARTIAL"])
        w.writerow(["40458821", "MOUSE Western-diet MASH model with 24-week cannabinoid mixture NEPE14 2025 (Exp Biol Med)",
                    "chronic NEPE14 at an antihyperalgesic-equivalent dose produced no hepatotoxicity on control diet and did not significantly exacerbate MASH on Western diet, but also provided no protection",
                    "yes - ANIMAL_MECHANISM + MEASUREMENT_ABSENT (double null) + PARTIAL"])
        w.writerow(["42278403", "MOUSE Western-diet model with two-week cannabinoid combination therapies 2026 (IJMS)",
                    "short treatment reduced body weight, improved glycaemic control and liver enzymes, and reduced steatosis and injury histology, suggesting acute metabolic and hepatic benefits of endocannabinoidome modulation",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + DNL bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA359")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CB1")
    genuinely_new = after - before

    with (C / "VA359-kanonik-v284.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA358-matris-v294.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 192: CB1 38 -> 41 sources; rare endocannabinoid variants in severe obesity show no carrier phenotype, a chronic cannabinoid mixture neither harms nor protects against MASH, and short combination therapy improves diet-induced hepatic pathology — VA359")
    with (C / "VA359-matris-v295.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA359-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 192)"])
        w.writerow(["target", "mek:CB1"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_results", "42856855 no anthropometric/metabolic difference between variant carriers and non-carriers; 40458821 neither hepatotoxicity nor MASH protection"])
        w.writerow(["counter_direction", "42278403 short cannabinoid combination improved weight, glycaemia and liver histology despite the chronic mixture showing no benefit"])
        w.writerow(["bridges", "42278403 -> DNL via hepatic steatosis/FAO program"])
        w.writerow(["already_in_graph", "42004545, 41096816, 41751183, 40777046, 42719962, 42921228, 42272837, 42965085, 41867680 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human exome cohort and mouse MASH models; no hypothalamic CB1 + fructose + appetite/leptin measurement"])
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
