"""VA309 — 7. KURAL 142. UYGULAMA: mek:fNIRS (48 kenar, 29 kaynak).
  Denetim SIFIRDAN; 29-kaynak katmaninda fNIRS (son hedef VA291'de 26→29).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    37982958 2023 (Eat Weight Disord) — Gida videolari PFC'in yürütücü
             bolgelerinde AKTIVASYONU AZALTTI; overweight/obese grupta
             bastirma etkisi daha AZ belirgindi -> EVIDENCE +
             MEASUREMENT_ABSENT + istah koprusu.
    39271707 2024 (NPJ Sci Food) — n=60 genc, 3 kollu RCT: WM TUM
             kosullarda iyilesti, MÜDAHALE ETKISI YOK; oksijenli Hb
             kahvalti bileşimine göre değişti -> EVIDENCE +
             MEASUREMENT_ABSENT + PARTIAL + CBF koprusu.
    42454307 2026 (Front Public Health) — n=127 yasli, fNIRS + beslenme
             degerlendirmesi: yag alimi ile MoCA-J MARJINAL negatif,
             protein kütlesi pozitif; Oxy-Hb kanallari modeli iyilestirdi
             -> EVIDENCE + PARTIAL + CBF koprusu.

  -> farkli kaynak 29 -> 32; 11 kenar. K13 on-kayit: scratch/k13-va309.md.
  NOT: K5 aleyhte arama 37982958 (baskı zayıf), 39271707 (WM müdahale
       etkisi yok) ve 42454307'yi (marjinal beslenme ilişkisi) getirdi;
       42545988/42189484/42018158/41498449/41407205/41386336/
       43027547/40770924/42483644/42631037 zaten grafikte; 42435898/
       41209402 protokol, 42068457 derleme elendi.
  NOT: insan+hipotalamus+fNIRS+fruktoz+iştah/leptin beslisi acik;
       PFC yüzey ölçümleri, hipotalamus/fruktoz yok (K12e).
  Dedup uygulanir. Matris v245. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:37982958", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:37982958", "mek:fNIRS", "MEASUREMENT_ABSENT"),
    ("PMID:37982958", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:37982958", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:39271707", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:39271707", "mek:fNIRS", "MEASUREMENT_ABSENT"),
    ("PMID:39271707", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:39271707", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:42454307", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:42454307", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:42454307", "mek:CBF", "EVIDENCE_LINK"),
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
    with ((C / "VA308-kanonik-v233.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fNIRS")

    with (C / "VA309-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["37982958", "HUMAN healthy and overweight/obese adults, food-video fNIRS 2023 (Eat Weight Disord)",
                    "food stimuli decreased activation in prefrontal regions related to executive function; the suppressive response was less pronounced in overweight/obese than healthy adults",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (blunted effect) + PARTIAL + appetite bridge"])
        w.writerow(["39271707", "HUMAN n=60 adolescents, nitrate-and-breakfast crossover RCT 2024 (NPJ Sci Food)",
                    "working memory improved in all conditions with no intervention effect, while prefrontal oxygenated-haemoglobin changed differently after nitrate versus regular breakfast",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no WM intervention effect) + PARTIAL + CBF bridge"])
        w.writerow(["42454307", "HUMAN n=127 community older adults, fNIRS dual-task plus nutritional assessment 2026 (Front Public Health)",
                    "prefrontal oxy-haemoglobin channels improved MoCA-J model fit; fat intake showed a marginal negative and protein mass a positive association with cognition",
                    "yes - EVIDENCE + PARTIAL (marginal nutritional associations) + CBF bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA309")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:fNIRS")
    genuinely_new = after - before

    with (C / "VA309-kanonik-v234.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA308-matris-v244.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 142: fNIRS 29 -> 32 sources; food cues suppress executive prefrontal activation with a blunted response in obesity, nitrate/breakfast changes haemodynamics without changing working memory, and nutritional markers only marginally track cognition — VA309")
    with (C / "VA309-matris-v245.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA309-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 142)"])
        w.writerow(["target", "mek:fNIRS"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_results", "37982958 blunted suppression in overweight/obesity; 39271707 no working-memory intervention effect; both MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "37982958 -> appetite; 39271707 and 42454307 -> CBF (prefrontal haemodynamics)"])
        w.writerow(["already_in_graph", "42545988, 42189484, 42018158, 41498449, 41407205, 41386336, 43027547, 40770924, 42483644, 42631037 present; protocols/reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human PFC fNIRS; no hypothalamic fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"fNIRS sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
