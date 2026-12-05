"""VA315 — 7. KURAL 148. UYGULAMA: mek:tanycit (48 kenar, 30 kaynak).
  Denetim SIFIRDAN; 30-kaynak katmaninin SON düğümü tanycit
  (son hedef VA297'de 27→30 olmustu). Bu turdan sonra 30 katmani biter.

  EPMC core REST (fetch zaman asimi ve bir HTTP000 nedeniyle curl.exe
  --max-time ile ayni REST uç noktalarindan core abstract'ler alindi):
    42040903 2026 (FASEB BioAdvances) — Rax-CreER x BMPR1Aflox:
             reporter aktivasyonuna karşın erişkin tanycitlerde etkili
             BMPR1A knockout YOK; hedeflenmeyen hücrelerde KOMPANSATÖR
             artış -> MEASUREMENT_ABSENT + PARTIAL + hipotalamus/iştah.
    42339091 2026 (Front Endocrinol) — Dio3 Cre etiketleme: Dio3
             tanycitlerde, araknoid bariyerde, koroid pleksus epitelinde
             ve perisitlerde -> EVIDENCE + PARTIAL + BBB/hipotalamus.
    41242296 2025 (BBRC) — PCL nanopartikülleri tanycitlerce alınıp
             ARC/VMH nöronlarına taşindi; ama KİLO/glukoz/insulin
             fenotipi ve nöroiltihap DEGISMEDI -> EVIDENCE +
             MEASUREMENT_ABSENT + hipotalamus koprusu.

  -> farkli kaynak 30 -> 33; 11 kenar. K13 on-kayit: scratch/k13-va315.md.
  NOT: K5 aleyhte arama 42040903 (Cre≠knockout), 41242296 (metabolik
       fenotip yok) ve 42339091'i (bariyer ifadesi) getirdi; 42441404/
       42722379/41613416/42259293/41807678/42180652/42323316/
       41945430/40904345 zaten grafikte, derlemeler elendi. PMID'siz
       'Annexin A1' kaydi elendi.
  NOT: insan+hipotalamus+tanycit+fruktoz+iştah/leptin beslisi acik;
       fare, fruktoz verilmedi (K12e korundu).
  Dedup uygulanir. Matris v251. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42040903", "mek:tanycit", "EVIDENCE_LINK"),
    ("PMID:42040903", "mek:tanycit", "MEASUREMENT_ABSENT"),
    ("PMID:42040903", "mek:tanycit", "PARTIAL_MEASUREMENT"),
    ("PMID:42040903", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:42339091", "mek:tanycit", "EVIDENCE_LINK"),
    ("PMID:42339091", "mek:tanycit", "PARTIAL_MEASUREMENT"),
    ("PMID:42339091", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:42339091", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:41242296", "mek:tanycit", "EVIDENCE_LINK"),
    ("PMID:41242296", "mek:tanycit", "MEASUREMENT_ABSENT"),
    ("PMID:41242296", "mek:hipotalamus", "EVIDENCE_LINK"),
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
    with ((C / "VA314-kanonik-v239.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:tanycit")

    with (C / "VA315-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42040903", "MOUSE Rax-CreER x BMPR1Aflox, tanycyte ablation 2026 (FASEB BioAdvances)",
                    "Cre reporter activation was achieved but efficient BMPR1A knockout in adult tanycytes was not, with compensatory BMPR1A increases in untargeted cells; reporter activity does not guarantee gene depletion",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no effective knockout) + PARTIAL + hypothalamus bridge"])
        w.writerow(["42339091", "MOUSE Dio3-Cre cell labelling, brain barriers 2026 (Front Endocrinol)",
                    "Dio3 expression was detected in third-ventricle tanycytes, arachnoid barrier layer, choroid-plexus epithelium and pericytes at the neurovascular interface",
                    "yes - EVIDENCE + PARTIAL + BBB/hypothalamus bridges"])
        w.writerow(["41242296", "MOUSE tanycyte-mediated nanoparticle transport 2025 (BBRC)",
                    "PCL nanoparticles were internalised by tanycytes and transported to arcuate and ventromedial hypothalamic neurons, but did not alter body weight, glucose tolerance, insulin sensitivity or neuroinflammation",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no metabolic phenotype change) + hypothalamus bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA315")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:tanycit")
    genuinely_new = after - before

    with (C / "VA315-kanonik-v240.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA314-matris-v250.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 148: tanycyte 30 -> 33 sources; Cre reporter activity fails to deplete BMPR1A in adult tanycytes, Dio3 marks tanycyte and barrier interfaces, and tanycyte-mediated nanoparticle delivery reaches hypothalamic neurons without metabolic change — VA315")
    with (C / "VA315-matris-v251.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA315-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 148)"])
        w.writerow(["target", "mek:tanycit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_results", "42040903 reporter activity without effective knockout and compensatory BMPR1A; 41242296 tanycyte delivery without metabolic phenotype change; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "42040903 -> hypothalamus; 42339091 -> BBB/hypothalamus; 41242296 -> hypothalamus"])
        w.writerow(["already_in_graph", "42441404, 42722379, 41613416, 42259293, 41807678, 42180652, 42323316, 41945430, 40904345 present; PMID-less Annexin A1 record excluded"])
        w.writerow(["retries", "EPMC fetch timed out and one query returned HTTP 000; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse tanycyte studies; no human hypothalamic tanycyte + fructose + appetite/leptin measurement"])
        w.writerow(["tier_cleared", "no 30-source mek nodes remain after VA315"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"tanycyte sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
