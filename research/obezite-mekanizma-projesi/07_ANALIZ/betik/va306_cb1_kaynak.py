"""VA306 — 7. KURAL 139. UYGULAMA: mek:CB1 (47 kenar, 29 kaynak).
  Denetim SIFIRDAN; 29-kaynak katmaninda CB1 (son hedef VA288'de 26→29).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42965085 2026 (ACS Omega) — 53 yeni periferik CB1 antagonisti;
    24a nanomolar afinite ile insulin-stimule Akt fosforilasyonunu
             geri getirdi, lipolizi artirdi; rimonabant ile karşılaştırılabilir
             -> EVIDENCE + PARTIAL (hucre modeli).
    42831899 2026 (Diabetologia) — Fare+insan VAT/SAT: 2-AG VAT'ta 1.9 kat
             fazla; T2D iltihap/lipit yolu genlerini artırdı AMA OBEZİTE
             TEK BAŞINA değil, insulin direnci belirleyici
             -> EVIDENCE + MEASUREMENT_ABSENT + iltihap/DNL koprusti.
    41867680 2026 (Front Nutr) — Taurin HFD farelerde eCB-CB1'ı baskıladı,
             Srebf1/Acaca/Cd36/Pparg düştü, Pnpla2/Lipe/Ppargc1a arttı
             -> ANIMAL + PARTIAL (koruyucu) + DNL koprusu.

  -> farkli kaynak 29 -> 32; 10 kenar. K13 on-kayit: scratch/k13-va306.md.
  NOT: K5 aleyhte arama 42965085 (periferik antagonist), 42831899 (obezite
       tek başına belirleyici değil) ve 41867680'i (koruyucu) getirdi;
       42135988 DERLEME oldugu icin elendi; 42559446/42776350/42158822/
       42513202/42414306/42196303 zaten grafikte.
  NOT: insan+hipotalamus+CB1+fruktoz+iştah/leptin beslisi acik;
       adipoz/hucre kompartmanlari, merkeze aktarim yok (K12e).
  Dedup uygulanir. Matris v242. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42965085", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:42965085", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:42831899", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:42831899", "mek:CB1", "MEASUREMENT_ABSENT"),
    ("PMID:42831899", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:42831899", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:42831899", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:41867680", "mek:CB1", "ANIMAL_MECHANISM"),
    ("PMID:41867680", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:41867680", "mek:DNL", "EVIDENCE_LINK"),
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
    with ((C / "VA305-kanonik-v230.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CB1")

    with (C / "VA306-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42965085", "HUMAN/mouse cell model, peripherally restricted CB1 antagonist 24a 2026 (ACS Omega)",
                    "a permanently charged CB1 antagonist with nanomolar affinity (Ki 115 nM) restored insulin-stimulated Akt phosphorylation and enhanced lipolysis in insulin-resistant lipid-hypertrophied adipocytes, comparable or superior to rimonabant",
                    "yes - EVIDENCE + PARTIAL (cellular model)"])
        w.writerow(["42831899", "MOUSE and HUMAN visceral/subcutaneous adipose explants 2026 (Diabetologia)",
                    "2-AG production was 1.9-fold higher in human visceral than subcutaneous fat; type 2 diabetes, but not obesity alone, repressed insulin-sensitive adipocyte genes and activated inflammatory and lipid-mediator pathways",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (obesity alone not determinant) + inflammation/DNL bridges"])
        w.writerow(["41867680", "MOUSE HFD plus taurine and 3T3-L1 spheroids 2026 (Front Nutr)",
                    "taurine suppressed epididymal fat accumulation and reversed 15 of 35 adipose metabolic alterations including anandamide precursors; CB1 signalling inhibition lowered lipogenic genes (Srebf1, Acaca, Cd36, Pparg) and raised lipolytic genes (Pnpla2, Lipe, Ppargc1a)",
                    "yes - ANIMAL + PARTIAL (protective) + DNL bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA306")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CB1")
    genuinely_new = after - before

    with (C / "VA306-kanonik-v231.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA305-matris-v241.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 139: CB1 29 -> 32 sources; a peripherally restricted antagonist restores adipocyte insulin signalling, visceral endocannabinoid overproduction tracks type-2 diabetes rather than adiposity alone, and taurine inhibits CB1-driven lipogenesis — VA306")
    with (C / "VA306-matris-v242.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA306-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 139)"])
        w.writerow(["target", "mek:CB1"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "42831899 type-2 diabetes rather than obesity alone determined visceral endocannabinoid overproduction; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "42831899 -> inflammation and DNL; 41867680 -> DNL"])
        w.writerow(["already_in_graph", "42559446, 42776350, 42158822, 42513202, 42414306, 42196303 present; 42135988 review excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human visceral adipose explants plus mouse/cellular models; no hypothalamic CB1 + fructose + appetite/leptin measurement"])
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
