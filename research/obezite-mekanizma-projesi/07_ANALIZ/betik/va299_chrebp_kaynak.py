"""VA299 — 7. KURAL 132. UYGULAMA: mek:ChREBP (47 kenar, 28 kaynak).
  Denetim SIFIRDAN; 28-kaynak katmaninda ChREBP (son hedef VA283'te 25→28).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    40311678 2025 (JBC) — Karaciger ChREBP baskilanmasi INSULIN
             DUYARLILIGINI ARTIRDI; PTEN azaldi, FGF21 salimi artti;
             quercetin ChREBP'i sitozolde tutarak etkiyi taklit etti
             -> ANIMAL + PARTIAL (koruyucu/KARSI-YON) + FGF21/DNL koprusti.
    41510823 2026 (J Endocrinol) — Chrebp eksikligi diyabetik sarkopeniyi
             AĞIRLAŞTIRDI (kilo, kavrama, kas kütlesi düştü), benzer
             hiperglisemiye karsin -> ANIMAL + PARTIAL (koruyucu yön).
    42020920 2026 (GeroScience) — Uzun yasayan 5 fare modelinde karacigerde
             ChREBP/FASN/ACC1 AZALDI ama BAT'ta ARTTI (doku zitligi)
             -> EVIDENCE + PARTIAL + DNL koprusu.

  -> farkli kaynak 28 -> 31; 9 kenar. K13 on-kayit: scratch/k13-va299.md.
  NOT: K5 aleyhte arama 40311678 (ChREBP baskisi faydali), 41510823
       (eksiklik sarkopeniyi agrilasti) ve 42020920'yi (doku zitligi)
       getirdi; 42653001/41373582/41196673/38532128/41983435/
       29107286 zaten grafikte, derlemeler elendi.
       EPMC 2 sorguda gecici zaman asimi verdi; kisa sozdizimi ve EXT_ID
       ile yeniden sorgulandi (kusur yok).
  NOT: insan+hipotalamus+ChREBP+fruktoz+iştah/leptin beslisi acik;
       fare karaciger/kas/BAT, merkeze aktarim yok (K12e).
  Dedup uygulanir. Matris v235. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:40311678", "mek:ChREBP", "ANIMAL_MECHANISM"),
    ("PMID:40311678", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:40311678", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:40311678", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:41510823", "mek:ChREBP", "ANIMAL_MECHANISM"),
    ("PMID:41510823", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:42020920", "mek:ChREBP", "EVIDENCE_LINK"),
    ("PMID:42020920", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:42020920", "mek:DNL", "EVIDENCE_LINK"),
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
    with ((C / "VA298-kanonik-v223.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ChREBP")

    with (C / "VA299-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40311678", "MOUSE hepatic ChREBP knockdown, high-fat/sucrose 2025 (JBC)",
                    "hepatic ChREBP depletion enhanced insulin sensitivity: ChREBP-driven PTEN fell, FGF21 release rose, and quercetin cytosolic sequestration mimicked the insulin-sensitising effect",
                    "yes - ANIMAL + PARTIAL (protective/counter-direction) + FGF21/DNL bridges"])
        w.writerow(["41510823", "MOUSE Chrebp-deficient Ins2Akita diabetic sarcopenia 2026 (J Endocrinol)",
                    "Chrebp deletion in insulin-deficient mice aggravated loss of body weight, grip strength, survival and muscle mass with suppressed Igf-1 and elevated Atrogin-1 despite similar hyperglycaemia",
                    "yes - ANIMAL + PARTIAL (protective direction)"])
        w.writerow(["42020920", "MOUSE five long-lived mutant strains, liver vs BAT DNL 2026 (GeroScience)",
                    "slow-aging mice showed decreased ChREBP/FASN/ACC1 in liver but increased markers in brown adipose tissue, a tissue-specific divergence in de-novo lipogenesis",
                    "yes - EVIDENCE + PARTIAL (tissue divergence) + DNL bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA299")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:ChREBP")
    genuinely_new = after - before

    with (C / "VA299-kanonik-v224.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA298-matris-v234.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 132: ChREBP 28 -> 31 sources; hepatic ChREBP depletion improves insulin sensitivity via PTEN/FGF21, Chrebp loss aggravates diabetic sarcopenia, and long-lived mice show opposite liver-versus-BAT lipogenic programmes — VA299")
    with (C / "VA299-matris-v235.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA299-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 132)"])
        w.writerow(["target", "mek:ChREBP"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "40311678 hepatic ChREBP knockdown is insulin-sensitising; 41510823 Chrebp loss aggravates sarcopenia; both oppose a simple 'ChREBP always harmful' narrative"])
        w.writerow(["tissue_divergence", "42020920 liver ChREBP/DNL markers down but brown-adipose markers up in long-lived mice"])
        w.writerow(["bridges", "40311678 -> FGF21 and DNL; 42020920 -> DNL"])
        w.writerow(["already_in_graph", "42653001, 41373582, 41196673, 38532128, 41983435, 29107286 present; reviews excluded"])
        w.writerow(["retries", "two EPMC queries transiently timed out; re-queried with shorter syntax and EXT_ID lookup, no evidence gap"])
        w.writerow(["human_triad", "mouse liver/muscle/BAT; no human hypothalamic ChREBP + fructose + appetite/leptin measurement"])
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
