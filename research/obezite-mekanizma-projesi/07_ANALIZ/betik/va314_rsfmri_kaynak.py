"""VA314 — 7. KURAL 147. UYGULAMA: mek:RS_fMRI (43 kenar, 30 kaynak).
  Denetim SIFIRDAN; 30-kaynak katmaninda RS_fMRI (son hedef VA290'da 28→31).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    41794671 2026 (BMC Neurol) — n=68 çocuk (32 OW/OB): WM-WM FC artti
             (m.CBLP-r.UF, BMI ile R=0.47), WM-GM FC azaldi
             (b.CC-r.DLPFC, R=-0.44) -> EVIDENCE + PARTIAL.
    42857127 2026 (Front Neurosci) — n=1307 HABS-HD: MetS-Z arttikça
             posterior DMN bağlantılılığı AZALDI ama diğer DMN
             altagları POZİTİF ilişki → AĞA ÖZGÜ ZIT YÖN
             -> EVIDENCE + PARTIAL (karşı-yön).
    42280314 2026 (Nutrients) — n=280 genç: gida özgü kasıtlı inhibisyon
             rsFC'si OW'da azaldi/artti; singulat-prekuneus bağlantısı
             kısıtlı yeme ile 1 yıllık yağ kütlesini öngördü
             -> EVIDENCE + PARTIAL + istah koprusu.

  -> farkli kaynak 30 -> 33; 7 kenar. K13 on-kayit: scratch/k13-va314.md.
  NOT: K5 aleyhte arama 42857127 (DMN altaglarinda zıt yönler) ve
       42280314'ü (kısıtlı yeme aracılığı) getirdi; 42723978/42230985/
       42780438/42762879/42393033 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+rs-fMRI+fruktoz+iştah/leptin beslisi acik;
       kortikal/ağ ölçümleri, hipotalamus/fruktoz yok (K12e).
  Dedup uygulanir. Matris v250. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41794671", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:41794671", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
    ("PMID:42857127", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:42857127", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
    ("PMID:42280314", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:42280314", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
    ("PMID:42280314", "mek:istah_davranis", "EVIDENCE_LINK"),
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
    with ((C / "VA313-kanonik-v238.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:RS_fMRI")

    with (C / "VA314-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41794671", "HUMAN n=68 children, resting-state fMRI 2026 (BMC Neurol)",
                    "overweight/obese children showed increased white-matter-to-white-matter connectivity linked to BMI and reduced white-matter-to-gray-matter connectivity (corpus callosum to DLPFC) also linked to BMI",
                    "yes - EVIDENCE + PARTIAL (cross-sectional)"])
        w.writerow(["42857127", "HUMAN n=1,307 HABS-HD cohort, structure and DMN connectivity 2026 (Front Neurosci)",
                    "higher cardiometabolic burden (MetS-Z) linearly decreased posterior-DMN connectivity while other DMN subnetworks showed positive associations, with HbA1c-related differences in cortical thickness and white-matter microstructure",
                    "yes - EVIDENCE + PARTIAL (network-specific opposite directions)"])
        w.writerow(["42280314", "HUMAN n=280 young adults, food-specific intentional-inhibition rs-fMRI 2026 (Nutrients)",
                    "overweight participants showed altered resting-state connectivity of inhibition-related regions, and cingulate-precuneus connectivity predicted one-year fat-mass change through restrained eating",
                    "yes - EVIDENCE + PARTIAL + appetite bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA314")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:RS_fMRI")
    genuinely_new = after - before

    with (C / "VA314-kanonik-v239.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA313-matris-v249.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 147: resting-state fMRI 30 -> 33 sources; childhood obesity alters white-matter connectivity, cardiometabolic burden changes DMN subnetworks in opposite directions, and inhibition-network connectivity predicts fat-mass change through restrained eating — VA314")
    with (C / "VA314-matris-v250.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA314-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 147)"])
        w.writerow(["target", "mek:RS_fMRI"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "42857127 posterior DMN decreases while other DMN subnetworks increase with cardiometabolic burden"])
        w.writerow(["bridges", "42280314 -> appetite (restrained eating and one-year fat-mass change)"])
        w.writerow(["already_in_graph", "42723978, 42230985, 42780438, 42762879, 42393033 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human resting-state fMRI cohorts; no hypothalamic fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"RS-fMRI sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
