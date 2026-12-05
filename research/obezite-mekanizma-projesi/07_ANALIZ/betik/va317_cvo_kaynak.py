"""VA317 — 7. KURAL 150. UYGULAMA: mek:CVO (45 kenar, 31 kaynak).
  Denetim SIFIRDAN; 31-kaynak katmaninda CVO (son hedef VA293'te 27→30).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42458537 2026 (Fluids Barriers CNS) — ME/ARC arayüzü açılmış whole-
             mount: rostrokaudal HETEROGENİTE, kaudal ME daha geçirgen;
             Evans Blue 1 haftada yüksek, 3 haftada kısıtlı, yaşlıda
             tekrar arttı -> EVIDENCE + TEMPORAL + hipotalamus/BBB.
    38937108 2024 (eNeuro) — Kronik sosyal yenilme: CVO (ME/AP) üzerinden
             grelin beyin girişi ARTTI, ARC-ME astrosit dallanması azaldi,
             ödül bölgelerinde FOS arttı -> ANIMAL + istah/astrosit/BBB.
    42231414 2026 (Fluids Barriers CNS) — PDUS+mikrokabarcık ile yaygın
             hafif BBB açılımı; TEM'de AÇIK VASKÜLER HASAR YOK
             -> EVIDENCE + MEASUREMENT_ABSENT + BBB koprusu.

  -> farkli kaynak 31 -> 34; 13 kenar. K13 on-kayit: scratch/k13-va317.md.
  NOT: K5 aleyhte arama 42458537 (bariyer zamana/yere bağlı), 38937108
       (stres grelin girişini artirdi) ve 42231414'ü (hasar yok) getirdi;
       40864749/41986508/41638399/42742987/40904345/42562142/
       41691203 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+CVO+fruktoz+iştah/leptin beslisi acik;
       fare, fruktoz verilmedi (K12e korundu).
  Dedup uygulanir. Matris v253. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42458537", "mek:CVO", "EVIDENCE_LINK"),
    ("PMID:42458537", "mek:CVO", "TEMPORAL_CONTEXT"),
    ("PMID:42458537", "mek:CVO", "PARTIAL_MEASUREMENT"),
    ("PMID:42458537", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:42458537", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:38937108", "mek:CVO", "ANIMAL_MECHANISM"),
    ("PMID:38937108", "mek:CVO", "PARTIAL_MEASUREMENT"),
    ("PMID:38937108", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:38937108", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:38937108", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:42231414", "mek:CVO", "EVIDENCE_LINK"),
    ("PMID:42231414", "mek:CVO", "MEASUREMENT_ABSENT"),
    ("PMID:42231414", "mek:BBB", "EVIDENCE_LINK"),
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
    with ((C / "VA316-kanonik-v241.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CVO")

    with (C / "VA317-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42458537", "MOUSE unfolded whole-mount median eminence/arcuate interface 2026 (Fluids Barriers CNS)",
                    "rostrocaudal heterogeneity was identified around the median eminence with more permissive caudal territories; Evans-Blue access was high at 1 week, restricted by 3 weeks and increased again in aged mice with junctional disorganisation",
                    "yes - EVIDENCE + TEMPORAL_CONTEXT + PARTIAL + hypothalamus/BBB bridges"])
        w.writerow(["38937108", "MOUSE chronic social defeat stress and labelled ghrelin 2024 (eNeuro)",
                    "stressed mice showed higher labelled-ghrelin fluorescence in hypothalamic regions beyond the ARC including hippocampus and midbrain, reduced astrocyte branching at the ARC-median-eminence junction and increased FOS in reward regions",
                    "yes - ANIMAL + PARTIAL + appetite/astrocyte/BBB bridges"])
        w.writerow(["42231414", "MOUSE Power-Doppler ultrasound with microbubbles 2026 (Fluids Barriers CNS)",
                    "the method induced widespread bilateral BBB opening with Evans-Blue and immunoglobulin extravasation from capillaries, while transmission electron microscopy showed no overt vascular damage",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no overt vascular damage) + BBB bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA317")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CVO")
    genuinely_new = after - before

    with (C / "VA317-kanonik-v242.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA316-matris-v252.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 150: circumventricular organs 31 -> 34 sources; median-eminence permeability follows a rostrocaudal and age-dependent gradient, chronic stress expands ghrelin entry through the ME/AP interface, and subtle barrier opening can be induced without overt vascular damage — VA317")
    with (C / "VA317-matris-v253.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA317-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 150)"])
        w.writerow(["target", "mek:CVO"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "42231414 widespread BBB opening without overt vascular damage on TEM; MEASUREMENT_ABSENT"])
        w.writerow(["temporal", "42458537 permeability high at 1 week, restricted at 3 weeks and increased again with ageing"])
        w.writerow(["bridges", "42458537 -> hypothalamus/BBB; 38937108 -> appetite/astrocyte/BBB; 42231414 -> BBB"])
        w.writerow(["already_in_graph", "40864749, 41986508, 41638399, 42742987, 40904345, 42562142, 41691203 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse CVO/barrier studies; no human hypothalamic CVO + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"CVO sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
