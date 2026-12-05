"""VA276 — 7. KURAL 109. UYGULAMA: mek:poliyol_yolu (31 kenar, 23 kaynak).
  Denetim SIFIRDAN; 23 kaynakli mek grubunda TEK kalan düğüm poliyol_yolu
  (son doğrudan hedef VA262). Bu turdan sonra 23 kaynaklı mek düğümü kalmaz.

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    35894077 2022 (Obesity) — Fare HFD: Akr1b3 genetik delesyonu veya
             zopolrestat ile AR blokaji HFD obezitesini azaltti, adipose
             senesansini dusurdu, lipolizi artirdi; insan/mouse obez
             adipose'ta AR ve senesans artti
             -> ANIMAL + PARTIAL + endojen fruktoz yolu koprusu + KORUYUCU.
    42940272 2026 (Foods) — WNIN/GR-Ob siçan, 6 ay fonksiyonel gida
             karisimi: AR inhibisyonu ile kilo artisi %9/%22, yag kütlesi
             %8/%23 azaldi, dolasan leptin dustu
             -> ANIMAL + PARTIAL + leptin koprusu.
    42926079 2026 (Pharmacol Res) — Epalrestat (AR inhibitorü) RANKL
             osteoklastogenezini bastirdi, kemik kaybini azaltti; Akr1b3/
             Sord susturmesi zit yonlerde; iltihap azaldi
             -> ANIMAL + PARTIAL + iltihap koprusu + KORUYUCU.

  -> farkli kaynak 23 -> 26; 9 kenar. K13 on-kayit: scratch/k13-va276.md.
  NOT: K5 aleyhte arama 42926079, 42940272 ve 35894077'yi getirdi;
       35894077 ayni zamanda koruyucu yön (inhibisyon obeziteyi azaltti).
       10.1101/... baski ÖNCESI 'Hepatic aldose reductase...' elendi.
       42511318/40973819/39567724/40837338/39891559/42480131/41897445/
       42386885/40040471 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+poliyol+fruktoz+istah/leptin beslisi acik;
       kompartman adipose/kemik/diyabet, merkeze aktarim yok (K12e).
  Dedup uygulanir. Matris v212. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:35894077", "mek:poliyol_yolu", "ANIMAL_MECHANISM"),
    ("PMID:35894077", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
    ("PMID:35894077", "mek:endojen_fruktoz_yolu", "EVIDENCE_LINK"),
    ("PMID:42940272", "mek:poliyol_yolu", "ANIMAL_MECHANISM"),
    ("PMID:42940272", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
    ("PMID:42940272", "mek:leptin", "EVIDENCE_LINK"),
    ("PMID:42926079", "mek:poliyol_yolu", "ANIMAL_MECHANISM"),
    ("PMID:42926079", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
    ("PMID:42926079", "mek:inflamasyon", "EVIDENCE_LINK"),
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
    with ((C / "VA275-kanonik-v200.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:poliyol_yolu")

    with (C / "VA276-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["35894077", "MOUSE Akr1b3 KO / zopolrestat HFD 2022 (Obesity)",
                    "aldose reductase and senescence increased in obese human and mouse adipose; genetic deletion or zopolrestat blockade reduced HFD-induced obesity, lowered adipose senescence markers and increased lipolysis",
                    "yes - ANIMAL + PARTIAL (protective via inhibition) + endogenous-fructose-pathway bridge"])
        w.writerow(["42940272", "RAT WNIN/GR-Ob obese, 6-month functional food mix 2026 (Foods)",
                    "AR inhibition/AGE suppression attenuated body-weight gain by 9%/22% and fat mass by 8%/23%; both doses lowered circulating leptin",
                    "yes - ANIMAL + PARTIAL (multi-component diet) + leptin bridge"])
        w.writerow(["42926079", "MOUSE diabetic/OVX/inflammatory bone-loss models, epalrestat 2026 (Pharmacol Res)",
                    "clinically approved AR inhibitor suppressed RANKL osteoclastogenesis and bone loss; Akr1b3 and Sord silencing had opposing effects; reduced oxidative stress, Ca2+ oscillations and inflammation",
                    "yes - ANIMAL + PARTIAL (skeletal compartment) + inflammation bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA276")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:poliyol_yolu")
    genuinely_new = after - before

    with (C / "VA276-kanonik-v201.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA275-matris-v211.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 109: polyol pathway 23 -> 26 sources; aldose-reductase deletion/zopolrestat reduces HFD obesity via adipose senescence, functional-food AR inhibition lowers weight and leptin, and epalrestat attenuates bone loss via redox/Ca2+ — VA276")
    with (C / "VA276-matris-v212.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA276-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 109)"])
        w.writerow(["target", "mek:poliyol_yolu"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["protective_direction", "35894077 Akr1b3 deletion/zopolrestat and 42926079 epalrestat reduce pathology; 42940272 AR inhibition reduces weight and leptin"])
        w.writerow(["bridges", "35894077 -> endogenous fructose pathway; 42940272 -> leptin; 42926079 -> inflammation"])
        w.writerow(["rejected", "10.1101/2024.09.23.614395 preprint excluded; multi-source SR/commentaries excluded"])
        w.writerow(["already_in_graph", "42511318, 40973819, 39567724, 40837338, 39891559, 42480131, 41897445, 42386885, 40040471 present; not re-counted"])
        w.writerow(["human_triad", "adipose/kbone/diabetes compartments; no human hypothalamic polyol + fructose + appetite/leptin measurement"])
        w.writerow(["tier_cleared", "no 23-source mek nodes remain after VA276"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"polyol sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
