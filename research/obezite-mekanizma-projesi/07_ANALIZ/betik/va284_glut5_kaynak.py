"""VA284 — 7. KURAL 117. UYGULAMA: mek:GLUT5 (36 kenar, 25 kaynak).
  Denetim SIFIRDAN; 25-kaynak katmaninda GLUT5 (son hedef VA266).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    41619507 2026 (BBRC) — Orta zincirli yag asitleri (MCFA) IEC-18 ve
             MDA-MB-231 hucrelerinde fruktoz alimini artirdi, GLUT5-KHK
             eksenini aktive etti; tricapylin in-vivo enerji geri kazanimini
             iyilestirdi -> EVIDENCE + PARTIAL + KHK/fruktoz koprusti.
    32927265 2020 (iScience) — Enerji-zengin diyet (ERD) fruktoz emilimini
             ve Glut5 ifadesini artirdi; BU Txnip'e BAGLI; Txnip yoksa
             ERD etkisi YOK -> EVIDENCE + MEASUREMENT_ABSENT + fruktoz.
    19091748 2009 (JBC) — Glut5 KO: jejunum fruktoz emilimi ~%75 azaldi,
             serum fruktozu ~%90 dustu, fruktoz kaynakli hipertansiyon
             OLUSMADI; glukoz diyetinde emilim defekti yok
             -> ANIMAL + MEASUREMENT_ABSENT + PARTIAL + fruktoz koprusu.

  -> farkli kaynak 25 -> 28; 10 kenar. K13 on-kayit: scratch/k13-va284.md.
  NOT: K5 aleyhte arama 32927265 (Txnip sart) ve 19091748'i (KO'da
       hipertansiyon yok) getirdi; 41224716/39059468/39953803/41408829/
       41555787/42519336/41843684/41205649/40500435/37674366 zaten grafikte.
       Derlemeler ve baski öncesi kayitlar elendi.
  NOT: insan+hipotalamus+GLUT5+fruktoz+iştah/leptin beslisi acik;
       kompartman bagirsak/hucre, merkeze aktarim yok (K12e).
  Dedup uygulanir. Matris v220. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41619507", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:41619507", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:41619507", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:41619507", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:32927265", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:32927265", "mek:GLUT5", "MEASUREMENT_ABSENT"),
    ("PMID:32927265", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:19091748", "mek:GLUT5", "ANIMAL_MECHANISM"),
    ("PMID:19091748", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:19091748", "mek:fruktoz", "EVIDENCE_LINK"),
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
    with ((C / "VA283-kanonik-v208.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:GLUT5")

    with (C / "VA284-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41619507", "RAT IEC-18 + HUMAN MDA-MB-231 cells, in-vivo tricapylin 2026 (BBRC)",
                    "medium-chain but not short- or long-chain fatty acids promoted fructose uptake and activated the GLUT5-KHK axis; in-vivo tricapylin improved fructose-based energy recovery after fasting",
                    "yes - EVIDENCE + PARTIAL (cell lines) + KHK/fructose bridges"])
        w.writerow(["32927265", "MOUSE chronic energy-rich diet, intestinal Txnip 2020 (iScience)",
                    "energy-rich diet enhanced fructose absorption and induced Glut5 expression; both required intestinal epithelial Txnip, which interacted with Rab11a to localise Glut5 apically; without Txnip the diet effect was absent",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (Txnip-dependent) + fructose bridge"])
        w.writerow(["19091748", "MOUSE Slc2a5/Glut5 knockout 2009 (JBC)",
                    "Glut5 deletion reduced jejunal fructose absorption by ~75% and serum fructose by ~90%; high-fructose diet did not produce salt absorption or hypertension in knockouts, while glucose-diet absorption was normal",
                    "yes - ANIMAL + MEASUREMENT_ABSENT (no fructose hypertension) + PARTIAL + fructose bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA284")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:GLUT5")
    genuinely_new = after - before

    with (C / "VA284-kanonik-v209.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA283-matris-v219.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 117: GLUT5 25 -> 28 sources; medium-chain fatty acids activate the GLUT5-KHK axis, diet-driven fructose absorption requires intestinal Txnip, and Glut5 deletion abolishes fructose-induced hypertension — VA284")
    with (C / "VA284-matris-v220.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA284-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 117)"])
        w.writerow(["target", "mek:GLUT5"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "32927265 diet-induced Glut5/fructose absorption requires Txnip; 19091748 Glut5 knockout prevents fructose hypertension; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "41619507 -> KHK and fructose; 32927265 and 19091748 -> fructose"])
        w.writerow(["already_in_graph", "41224716, 39059468, 39953803, 41408829, 41555787, 42519336, 41843684, 41205649, 40500435, 37674366 present; not re-counted"])
        w.writerow(["human_triad", "intestinal/cell compartments; no human hypothalamic GLUT5 + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"GLUT5 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
