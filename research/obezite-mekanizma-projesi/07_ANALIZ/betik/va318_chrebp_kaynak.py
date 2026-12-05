"""VA318 — 7. KURAL 151. UYGULAMA: mek:ChREBP (53 kenar, 31 kaynak).
  Denetim SIFIRDAN; 31-kaynak katmaninda ChREBP (son hedef VA299'de 28→31).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    41975073 2026 (Oncogene) — ChREBP KO AOM/DSS kolorektal kanseri
             AZALTTI, Wnt/β-catenin düştü AMA DNA hasari ve kolit
             şiddeti DEGISMEDI -> EVIDENCE + MEASUREMENT_ABSENT + PARTIAL.
    40117836 2025 (Cytokine) — ChREBP bleomisin pulmoner fibrozda
             artti, fibroblast çogalmasini artirdi; TNF-a/TGF-b1 yüksek
             -> ANIMAL + PARTIAL + iltihap koprusu.
    38668731 2024 (Hepatol Commun) — MLXIPL Gln241His taşıyıcıları
             DÜŞÜK trigliserit/ApoB ama YÜKSEK SLD riski ve mortalite
             -> EVIDENCE + PARTIAL (KARŞI-YÖN) + DNL koprusu.

  -> farkli kaynak 31 -> 34; 9 kenar. K13 on-kayit: scratch/k13-va318.md.
  NOT: K5 aleyhte arama 41975073 (kolit/DNA null), 38668731 (düşük TG
       ama yüksek SLD riski) ve 40117836'yı (iltihap) getirdi; 42356398/
       41973151/41408829/43024666/42060612/42653001/42119922 zaten
       grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+ChREBP+fruktoz+iştah/leptin beslisi acik;
       fare/insan biyobank/kanser/fibroz, merkeze aktarim yok (K12e).
  Dedup uygulanir. Matris v254. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41975073", "mek:ChREBP", "EVIDENCE_LINK"),
    ("PMID:41975073", "mek:ChREBP", "MEASUREMENT_ABSENT"),
    ("PMID:41975073", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:40117836", "mek:ChREBP", "ANIMAL_MECHANISM"),
    ("PMID:40117836", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:40117836", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:38668731", "mek:ChREBP", "EVIDENCE_LINK"),
    ("PMID:38668731", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:38668731", "mek:DNL", "EVIDENCE_LINK"),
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
    with ((C / "VA317-kanonik-v242.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ChREBP")

    with (C / "VA318-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41975073", "MOUSE AOM/DSS colorectal cancer, ChREBP knockout 2026 (Oncogene)",
                    "ChREBP null mice had reduced carcinogenesis with lower epithelial proliferation, fewer aberrant crypt foci and decreased Wnt/beta-catenin signalling, but no change in DNA damage or colitis severity",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no DNA-damage/colitis effect) + PARTIAL"])
        w.writerow(["40117836", "MOUSE bleomycin pulmonary fibrosis and MRC-5 fibroblasts 2025 (Cytokine)",
                    "ChREBP was upregulated in fibrotic tissue with elevated TNF-alpha, MMP-7 and TGF-beta1; ChREBP promoted fibroblast proliferation and inhibited apoptosis",
                    "yes - ANIMAL + PARTIAL + inflammation bridge"])
        w.writerow(["38668731", "HUMAN UK Biobank and Penn Medicine Biobank, MLXIPL Gln241His 2024 (Hepatol Commun)",
                    "carriers had lower triglycerides, ApoB, GGT and alkaline phosphatase but higher HDL and ALT, a higher risk of steatotic liver disease especially with obesity or PNPLA3 I148M, and higher all-cause/liver/cardiovascular mortality",
                    "yes - EVIDENCE + PARTIAL (counter-direction) + DNL bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA318")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:ChREBP")
    genuinely_new = after - before

    with (C / "VA318-kanonik-v243.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA317-matris-v253.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 151: ChREBP 31 -> 34 sources; ChREBP loss reduces colorectal carcinogenesis without changing DNA damage or colitis, ChREBP drives fibroblast proliferation in fibrosis, and a human MLXIPL variant lowers triglycerides while raising steatotic-liver risk — VA318")
    with (C / "VA318-matris-v254.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA318-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 151)"])
        w.writerow(["target", "mek:ChREBP"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_results", "41975073 ChREBP loss did not change DNA damage or colitis severity despite reduced carcinogenesis; MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "38668731 MLXIPL Gln241His lowers triglycerides yet raises steatotic-liver-disease risk and mortality"])
        w.writerow(["bridges", "40117836 -> inflammation; 38668731 -> DNL"])
        w.writerow(["already_in_graph", "42356398, 41973151, 41408829, 43024666, 42060612, 42653001, 42119922 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human biobank genetics plus mouse cancer/fibrosis; no hypothalamic ChREBP + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"ChREBP sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
