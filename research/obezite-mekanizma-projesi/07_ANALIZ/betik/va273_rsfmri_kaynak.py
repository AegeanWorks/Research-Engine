"""VA273 — 7. KURAL 106. UYGULAMA: mek:RS_fMRI (29 kenar, 23 kaynak).
  Denetim SIFIRDAN; 23 kaynakli mek grubunda RS_fMRI (son hedef VA265).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    42415272 2026 (Hum Brain Mapp) — 39 saglikli, gun icinde 6 tarama:
             ReHo guvenilir, ALFF/fALFF gunluk degisken; limbik/subkortikal
             bolgelerde DUSUK guvenilirlik -> EVIDENCE + PARTIAL +
             MEASUREMENT_ABSENT (yontem siniri).
    42129352 2026 (Int J Obes) — çocuk OW/OB n=38 vs NW n=68:
             PFC-kaudat etkili baglantisi degisti, temel baglantilar 1 yil
             sonraki yeme davranisini ongordu -> EVIDENCE + TEMPORAL
             + istah koprusu.
    41443331 2026 (Mol Metab) — Fare amilin: rs-fMRI ag yeniden
             yapilanmasi, area postrema/PBN ve hipotalamus; RAMP1/3 KO'da
             etki YOK -> ANIMAL + CVO/hipotalamus/istah koprusti.

  -> farkli kaynak 23 -> 26; 10 kenar. K13 on-kayit: scratch/k13-va273.md.
  NOT: K5 aleyhte arama 42415272 (guvenilirlik) ve 41443331'i getirdi;
       RS-fMRI+fructose yalnizca zaten grafikteki 29593582'yi verdi.
  NOT: insan+hipotalamus+rs-fMRI+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v209. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42415272", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:42415272", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
    ("PMID:42415272", "mek:RS_fMRI", "MEASUREMENT_ABSENT"),
    ("PMID:42129352", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:42129352", "mek:RS_fMRI", "TEMPORAL_CONTEXT"),
    ("PMID:42129352", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:41443331", "mek:RS_fMRI", "ANIMAL_MECHANISM"),
    ("PMID:41443331", "mek:CVO", "EVIDENCE_LINK"),
    ("PMID:41443331", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:41443331", "mek:istah_davranis", "EVIDENCE_LINK"),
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
    with ((C / "VA272-kanonik-v197.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:RS_fMRI")

    with (C / "VA273-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42415272", "HUMAN n=39 six scans/day 2026 (Hum Brain Mapp)",
                    "ReHo reliable across sessions while ALFF/fALFF showed diurnal variation and declined with longer inter-scan intervals; limbic and subcortical regions had low reliability with a 10:00 dip",
                    "yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (method reliability)"])
        w.writerow(["42129352", "HUMAN children OW/OB n=38 vs NW n=68 2026 (Int J Obes)",
                    "altered prefrontal-caudate functional and effective connectivity; baseline caudate-to-caudate and vmPFC-to-SFG connectivity predicted eating behaviour changes at 1-year follow-up",
                    "yes - EVIDENCE + TEMPORAL + appetite bridge"])
        w.writerow(["41443331", "MOUSE amylin rs-fMRI 2026 (Mol Metab)",
                    "peripheral amylin rapidly reconfigured networks via area postrema, parabrachial nucleus, hypothalamus and mesolimbic circuits; all effects absent in RAMP1/3 knockout mice",
                    "yes - ANIMAL + CVO/hypothalamus/appetite bridges (KO null)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA273")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:RS_fMRI")
    genuinely_new = after - before

    with (C / "VA273-kanonik-v198.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA272-matris-v208.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 106: resting-state fMRI 23 -> 26 sources; diurnal reliability limits in limbic/subcortical regions, paediatric connectivity predicts 1-year eating behaviour, and amylin network reconfiguration requires RAMP1/3 — VA273")
    with (C / "VA273-matris-v209.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA273-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 106)"])
        w.writerow(["target", "mek:RS_fMRI"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["method_limit", "42415272 low limbic/subcortical reliability and diurnal drift in ALFF/fALFF; MEASUREMENT_ABSENT"])
        w.writerow(["temporal", "42129352 baseline connectivity predicts 1-year eating behaviour"])
        w.writerow(["bridges", "42129352 -> appetite; 41443331 -> CVO, hypothalamus and appetite"])
        w.writerow(["already_in_graph", "29593582 (rs-fMRI+fructose) present; not re-counted"])
        w.writerow(["human_triad", "no human hypothalamic rs-fMRI + fructose + appetite/leptin measurement"])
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
