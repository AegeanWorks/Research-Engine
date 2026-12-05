"""VA283 — 7. KURAL 116. UYGULAMA: mek:ChREBP (40 kenar, 25 kaynak).
  Denetim SIFIRDAN; 25-kaynak katmaninda ChREBP (son hedef VA261).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    38972375 2024 (Mol Metab) — Aldob -/- farelerde ChREBP knockdown DNL
             enzimlerini ve fraksiyonel DNL'yi NORMALLESTIRDI AMA
             intrahepatik trigliserit birikimini azaltmadi
             -> EVIDENCE + MEASUREMENT_ABSENT (null) + PARTIAL
             + DNL/fruktoz koprusti (F1P sinyali).
    38740087 2024 (Mol Metab) — Hepatosit ChREBPα KO FAO'yı bozdu, steatoz/
             iltihap/fibrozu agrilasti; ChREBPα Overexpression korudu
             -> ANIMAL + PARTIAL + KORUYUCU + iltihap koprusu.
    29069585 2017 (Cell Rep) — Adiposit ChREBP KO: sistemik insulin direnci,
             GLUT4 translokasyonu bozuldu, AT iltihabi artti; 9-PAHSA
             tamamen kurtardi -> ANIMAL + PARTIAL + KORUYUCU + iltihap koprusu.

  -> farkli kaynak 25 -> 28; 11 kenar. K13 on-kayit: scratch/k13-va283.md.
  NOT: K5 aleyhte arama 38972375 (DNL dusuptu ama IHTG degismedi),
       38740087 ve 29069585'i (KO'da koruyucu yon) getirdi; 42653001/
       41196673/29107286/40076869/41373582 zaten grafikte, tekrar sayilmadi.
       33137488 (G6Pase/ChREBP cifti hayatta kalamama) kayit olarak tutuldu.
  NOT: insan+hipotalamus+ChREBP+fruktoz+iştah/leptin beslisi acik;
       kompartman karaciger/adipoz, merkeze aktarim yok (K12e).
  Dedup uygulanir. Matris v219. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:38972375", "mek:ChREBP", "EVIDENCE_LINK"),
    ("PMID:38972375", "mek:ChREBP", "MEASUREMENT_ABSENT"),
    ("PMID:38972375", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:38972375", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:38972375", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:38740087", "mek:ChREBP", "ANIMAL_MECHANISM"),
    ("PMID:38740087", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:38740087", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:29069585", "mek:ChREBP", "ANIMAL_MECHANISM"),
    ("PMID:29069585", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:29069585", "mek:inflamasyon", "EVIDENCE_LINK"),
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
    with ((C / "VA282-kanonik-v207.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ChREBP")

    with (C / "VA283-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["38972375", "MOUSE Aldob-/- with ChREBP shRNA 2024 (Mol Metab)",
                    "hepatic ChREBP knockdown normalised DNL enzyme mRNAs and reduced fractional DNL in Aldolase-B-deficient mice but did NOT mitigate intrahepatic triglyceride accumulation; F1P is both a DNL substrate and signalling metabolite",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (DNL down, IHTG unchanged) + PARTIAL + DNL/fructose bridges"])
        w.writerow(["38740087", "MOUSE hepatocyte-specific Chrebpα knockout/overexpression 2024 (Mol Metab)",
                    "ChREBPα was necessary and sufficient for fatty-acid oxidation; hepatocyte knockout impaired FAO and aggravated steatosis, inflammation and fibrosis, while overexpression reduced lipid deposition and injury via CYP2C50",
                    "yes - ANIMAL + PARTIAL (protective direction) + inflammation bridge"])
        w.writerow(["29069585", "MOUSE adipose-specific ChREBP knockout 2017 (Cell Rep)",
                    "AdChREBP KO caused systemic insulin resistance, impaired insulin-stimulated GLUT4 translocation and increased adipose inflammation; 9-PAHSA supplementation fully rescued insulin resistance and inflammation",
                    "yes - ANIMAL + PARTIAL (protective direction) + inflammation bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA283")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:ChREBP")
    genuinely_new = after - before

    with (C / "VA283-kanonik-v208.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA282-matris-v218.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 116: ChREBP 25 -> 28 sources; ChREBP knockdown lowers DNL without lowering intrahepatic triglyceride, hepatocyte ChREBP-alpha protects through CYP2C50-driven fatty-acid oxidation, and adipose ChREBP loss causes insulin resistance rescued by 9-PAHSA — VA283")
    with (C / "VA283-matris-v219.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA283-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 116)"])
        w.writerow(["target", "mek:ChREBP"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "38972375 ChREBP knockdown normalised DNL but did not reduce intrahepatic triglyceride; MEASUREMENT_ABSENT"])
        w.writerow(["protective_direction", "38740087 hepatocyte ChREBP-alpha and 29069585 adipose ChREBP both protect; loss aggravates steatosis or insulin resistance"])
        w.writerow(["bridges", "38972375 -> DNL and fructose (F1P); 38740087 and 29069585 -> inflammation"])
        w.writerow(["already_in_graph", "42653001, 41196673, 29107286, 40076869, 41373582 present; not re-counted"])
        w.writerow(["human_triad", "mouse liver/adipose; no human hypothalamic ChREBP + fructose + appetite/leptin measurement"])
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
