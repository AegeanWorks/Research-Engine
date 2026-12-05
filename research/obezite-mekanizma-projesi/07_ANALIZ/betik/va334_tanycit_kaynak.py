"""VA334 — 7. KURAL 167. UYGULAMA: mek:tanycit (55 kenar, 33 kaynak).
  Denetim SIFIRDAN; 33-kaynak katmaninda yalnizca tanycit kaldi.

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    34324439 2021 (J Clin Invest) — ARC tanycitleri glukozu laktata
             çevirip MCT ve Cx43 gap junction aglariyla POMC nöronlarina
             veriyor; taşıyıcı/junction baskılanması yeme ve enerji
             metabolizmasini DEGISTIRDI -> ANIMAL + PARTIAL + hipotalamus/
             iştah/POMC koprusti.
    39098920 2024 (Nat Commun) — 5481 ependimosit scRNAseq, besli/
             12s/24s aç: tanycit altpopülasyonlarinda zamansal ve
             mekansal metabolik kaymalar; a1/b1'de AZ SAYIDA ÖZGÜ
             MARKÖR -> EVIDENCE + TEMPORAL + MEASUREMENT_ABSENT.
    40507093 2025 (Nutrients) — Kcna1-null epilepsi: tanycit GLUT1
             DÜŞTÜ, GFAP artti; ketojenik diyet GFAP'i geri getirdi
             AMA GLUT1'i GERI GETIRMEDI -> EVIDENCE + MEASUREMENT_ABSENT
             + KARŞI-YÖN + hipotalamus/BBB koprusu.

  -> farkli kaynak 33 -> 36; 17 kenar. K13 on-kayit: scratch/k13-va334.md.
  NOT: K5 aleyhte arama 40507093 (KD GFAP'i düzeltti GLUT1'i düzelmedi),
       39098920 (a1/b1 tanycitlerin az özgül markörü), 34324439
       (laktat yolu baskilaninca yeme degisti) ve 41078373'ü (MCT1
       etkisi dokuya gore ZIT) getirdi; 42040903/40316705/41807678/
       41945430/39087621/36949050/35198055/42180652 zaten grafikte,
       derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+tanycit+fruktoz+iştah/leptin beslisi acik;
       fare tanycit aglari/epilepsi/AES; fruktoz veya leptin ayni
       protokolde yok (K12e korundu).
  Dedup uygulanir. Matris v270. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:34324439", "mek:tanycit", "ANIMAL_MECHANISM"),
    ("PMID:34324439", "mek:tanycit", "EVIDENCE_LINK"),
    ("PMID:34324439", "mek:tanycit", "PARTIAL_MEASUREMENT"),
    ("PMID:34324439", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:34324439", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:34324439", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:39098920", "mek:tanycit", "EVIDENCE_LINK"),
    ("PMID:39098920", "mek:tanycit", "TEMPORAL_CONTEXT"),
    ("PMID:39098920", "mek:tanycit", "MEASUREMENT_ABSENT"),
    ("PMID:39098920", "mek:tanycit", "PARTIAL_MEASUREMENT"),
    ("PMID:39098920", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:40507093", "mek:tanycit", "ANIMAL_MECHANISM"),
    ("PMID:40507093", "mek:tanycit", "EVIDENCE_LINK"),
    ("PMID:40507093", "mek:tanycit", "PARTIAL_MEASUREMENT"),
    ("PMID:40507093", "mek:tanycit", "MEASUREMENT_ABSENT"),
    ("PMID:40507093", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:40507093", "mek:BBB", "EVIDENCE_LINK"),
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
    with ((C / "VA333-kanonik-v258.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:tanycit")

    with (C / "VA334-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["34324439", "MOUSE arcuate-nucleus tanycytes and POMC neurons 2021 (J Clin Invest)",
                    "tanycytes converted brain glucose to lactate delivered through monocarboxylate transporters and connexin-43 gap-junction networks to arcuate POMC neurons; suppressing either tanycytic transporters or gap junctions altered feeding behaviour and energy metabolism",
                    "yes - ANIMAL_MECHANISM + PARTIAL + hypothalamus/appetite/POMC bridges"])
        w.writerow(["39098920", "MOUSE 5481 hypothalamic ependymocytes, fed versus 12 h and 24 h fasting 2024 (Nat Commun)",
                    "single-cell profiling showed fasting dynamically shifted gene expression along the third ventricle with spatial redistribution of tanycyte subtype responses, while beta1 and alpha tanycytes had fuzzy boundaries and few or no specific markers",
                    "yes - EVIDENCE + TEMPORAL_CONTEXT + MEASUREMENT_ABSENT (few subtype-specific markers) + PARTIAL + hypothalamus bridge"])
        w.writerow(["40507093", "MOUSE Kcna1-null epilepsy with ketogenic diet 2025 (Nutrients)",
                    "tanycyte GLUT1 immunoreactivity decreased and GFAP increased around the third ventricle; two weeks of ketogenic diet restored GFAP to wild-type levels but GLUT1 remained low and neurogenic DCX cells were unchanged",
                    "yes - ANIMAL + EVIDENCE + MEASUREMENT_ABSENT (GLUT1 not restored, DCX unchanged) + hypothalamus/BBB bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA334")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:tanycit")
    genuinely_new = after - before

    with (C / "VA334-kanonik-v259.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA333-matris-v269.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 167: tanycytes 33 -> 36 sources; arcuate tanycytic lactate and connexin-43 networks drive POMC activity, fasting spatially remodels tanycyte subpopulations, and ketogenic diet restores GFAP but not GLUT1 in an epilepsy model — VA334")
    with (C / "VA334-matris-v270.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA334-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 167)"])
        w.writerow(["target", "mek:tanycit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_results", "40507093 ketogenic diet restored GFAP but not tanycyte GLUT1 and did not change DCX cells; 39098920 alpha/beta1 tanycytes had few specific markers"])
        w.writerow(["bridges", "34324439 -> hypothalamus/appetite/POMC; 39098920 and 40507093 -> hypothalamus; 40507093 -> BBB"])
        w.writerow(["already_in_graph", "42040903, 40316705, 41807678, 41945430, 39087621, 36949050, 35198055, 42180652 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse tanycyte networks/fasting/epilepsy; no human hypothalamic tanycyte + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"tanycit sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
