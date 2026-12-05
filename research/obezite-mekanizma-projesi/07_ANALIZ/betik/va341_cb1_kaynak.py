"""VA341 — 7. KURAL 174. UYGULAMA: mek:CB1 (62 kenar, 35 kaynak).
  Denetim SIFIRDAN; 35-kaynak katmaninda CB1 (alfabetik ilk; son hedef
  VA323'te 32→35 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    41751183 2026 (Biomedicines) — LDLR-CB1R çift KO HFD farelerde
             Fenilefrin kasılması ARTTI; CB1 yoklugunda damar
             duvarı/elastin değişti -> ANIMAL + PARTIAL (KARŞI-YÖN).
    42921228 2026 (ACS Pharmacol Transl Sci) — ICV AM251 (CB1 antagonist)
             kuvveti artirdi VE efor SÜRESINI uzatti; AM630 (CB2) sadece
             kuvveti artirdi -> ANIMAL + PARTIAL (KARŞI-YÖN).
    42272837 2026 (Front Pharmacol) — Periferik CB1 antagonisti JD5037
             + iNOS inhibitörü MCT-PH'yi iyilestirdi AMA akciger
             hipertrofisi/EKG/inotropide ETKI YOK -> MEASUREMENT_ABSENT
             + iltihap koprusu.

  -> farkli kaynak 35 -> 38; 11 kenar. K13 on-kayit: scratch/k13-va341.md.
  NOT: K5 aleyhte arama 41751183 (CB1 yokluğunda kasılma artti),
       42921228 (CB1 blokaji efor süresini uzatti), 42272837 (bazı
       sonuçlarda etki yok) ve 41406822'yi (LEAP-2 yemeyi azaltti)
       getirdi; 42004545/41096816/40777046/42113966/42965085/
       41867680 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+CB1+fruktoz+iştah/leptin beslisi acik;
       fare damar/motor ve sıçan PH modeli; fruktoz aynı protokolde
       yok (K12e korundu).
  Dedup uygulanir. Matris v277. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41751183", "mek:CB1", "ANIMAL_MECHANISM"),
    ("PMID:41751183", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:41751183", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:42921228", "mek:CB1", "ANIMAL_MECHANISM"),
    ("PMID:42921228", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:42921228", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:42272837", "mek:CB1", "ANIMAL_MECHANISM"),
    ("PMID:42272837", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:42272837", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:42272837", "mek:CB1", "MEASUREMENT_ABSENT"),
    ("PMID:42272837", "mek:inflamasyon", "EVIDENCE_LINK"),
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
    with ((C / "VA340-kanonik-v265.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CB1")

    with (C / "VA341-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41751183", "MOUSE LDLR/CB1R double knockout, high-fat diet 2026 (Biomedicines)",
                    "high-fat feeding increased phenylephrine-induced aortic contraction, and absence of CB1 receptors produced still higher contractile responses with altered wall thickness and elastin, despite previously reported improved vasodilation",
                    "yes - ANIMAL_MECHANISM + PARTIAL (counter-direction: loss increases contraction)"])
        w.writerow(["42921228", "MOUSE reserpine-treated females with intracerebroventricular AM251 or AM630 2026 (ACS Pharmacol Transl Sci)",
                    "both CB1 and CB2 antagonists increased grip force at task onset, but only the CB1 antagonist AM251 extended effort duration and reduced catalepsy odds, dissociating force from endurance",
                    "yes - ANIMAL_MECHANISM + PARTIAL (counter-direction: blockade improves performance)"])
        w.writerow(["42272837", "RAT monocrotaline pulmonary hypertension with JD5037 and 1400W 2026 (Front Pharmacol)",
                    "peripheral CB1 blockade with JD5037 lowered mean pulmonary arterial pressure and right-ventricular wall thickness, and dual iNOS/CB1 blockade added anti-inflammatory and anti-remodelling benefits, but no effects appeared on lung hypertrophy, ECG parameters or beta-adrenoreceptor inotropy",
                    "yes - ANIMAL_MECHANISM + MEASUREMENT_ABSENT (null secondary outcomes) + PARTIAL + inflammation bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA341")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CB1")
    genuinely_new = after - before

    with (C / "VA341-kanonik-v266.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA340-matris-v276.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 174: CB1 35 -> 38 sources; vascular CB1 loss increases contraction under high-fat feeding, central CB1 blockade extends effort duration in a parkinsonism model, and peripheral CB1/iNOS dual blockade ameliorates pulmonary hypertension with null secondary outcomes — VA341")
    with (C / "VA341-matris-v277.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA341-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 174)"])
        w.writerow(["target", "mek:CB1"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "42272837 no effects on lung hypertrophy, electrocardiographic parameters or beta-adrenoreceptor inotropy; MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "41751183 CB1 absence raised aortic contraction; 42921228 CB1 blockade improved motor endurance"])
        w.writerow(["bridges", "42272837 -> inflammation"])
        w.writerow(["already_in_graph", "42004545, 41096816, 40777046, 42113966, 42965085, 41867680 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse vascular/motor and rat pulmonary-hypertension models; no human CB1 + fructose + appetite/leptin measurement"])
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
