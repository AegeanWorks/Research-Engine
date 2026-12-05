"""VA342 — 7. KURAL 175. UYGULAMA: mek:CBF (58 kenar, 35 kaynak).
  Denetim SIFIRDAN; 35-kaynak katmaninda CBF (alfabetik ilk).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42462266 2026 (J Appl Physiol) — 15 gencin 3T pcASL ölçümünde
             hiperoksi CBF'yi ANLAMLİ DÜŞÜRMEDİ AMA serebrovasküler
             konduktans %12 azaldi -> EVIDENCE + MEASUREMENT_ABSENT
             + KARŞI-YÖN.
    42631391 2026 (J Appl Physiol) — 87 genç: kadınlarda istirahat
             CBF'i yüksek AMA CO2 CVR'de CINSIYET FARKI YOK
             -> EVIDENCE + MEASUREMENT_ABSENT + KARŞI-YÖN.
    42295834 2026 (Am J Physiol Regul Integr Comp Physiol) — Obez
             yetişkinlerde akut egzersiz intranazal insülin sonrasi
             SBP artisini baskiladi, beyin sapı/HIPOTALAMUS CBF'ini
             ARTIRDI -> EVIDENCE + PARTIAL + hipotalamus koprusu.

  -> farkli kaynak 35 -> 38; 9 kenar. K13 on-kayit: scratch/k13-va342.md.
  NOT: K5 aleyhte arama 42462266 (CBF değişmedi, konduktans düştü),
       42631391 (CVR cinsiyet farkı yok), 42295834 (egzersiz CBF'yi
       artirdi) ve 41877528'i (nitrat kan akimini korudu) getirdi;
       42755846/42554911/42978998/41596611/42642765/42323164/
       42196588 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+CBF+fruktoz+iştah/leptin beslisi acik;
       insan pcASL kohortlari; fruktoz/iştah/leptin aynı protokolde
       yok (K12e korundu).
  Dedup uygulanir. Matris v278. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42462266", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:42462266", "mek:CBF", "PARTIAL_MEASUREMENT"),
    ("PMID:42462266", "mek:CBF", "MEASUREMENT_ABSENT"),
    ("PMID:42631391", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:42631391", "mek:CBF", "PARTIAL_MEASUREMENT"),
    ("PMID:42631391", "mek:CBF", "MEASUREMENT_ABSENT"),
    ("PMID:42295834", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:42295834", "mek:CBF", "PARTIAL_MEASUREMENT"),
    ("PMID:42295834", "mek:hipotalamus", "EVIDENCE_LINK"),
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
    with ((C / "VA341-kanonik-v266.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CBF")

    with (C / "VA342-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42462266", "HUMAN 15 young adults, 3T pcASL normoxia versus isocapnic hyperoxia 2026 (J Appl Physiol)",
                    "hyperoxia did not significantly reduce cerebral blood flow at whole-brain, lobar or 65 regional-of-interest levels, while cerebrovascular conductance fell about 12% globally with similar decreases in grey and white matter",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (CBF unchanged) + PARTIAL (counter-direction: conductance versus flow)"])
        w.writerow(["42631391", "HUMAN 87 healthy young adults, pcASL and 4-D flow MRI 2026 (J Appl Physiol)",
                    "females had higher resting cerebral blood flow but no sex differences in CO2 cerebrovascular reactivity at whole-brain, grey/white matter, arterial or regional levels after controlling for menstrual cycle and contraception",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no CVR sex difference) + PARTIAL"])
        w.writerow(["42295834", "HUMAN 15 adults with obesity, acute exercise and intranasal insulin with pCASL 2026 (Am J Physiol Regul Integr Comp Physiol)",
                    "an acute exercise bout blunted the systolic blood-pressure rise after intranasal insulin and increased fasting brainstem and hypothalamic cerebral blood flow, with hypothalamic CBF related to the reduced pressure response",
                    "yes - EVIDENCE + PARTIAL (counter-direction: exercise raises CBF) + hypothalamus bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA342")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CBF")
    genuinely_new = after - before

    with (C / "VA342-kanonik-v267.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA341-matris-v277.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 175: cerebral blood flow 35 -> 38 sources; hyperoxia lowers conductance without changing measured flow, resting flow differs by sex while CO2 reactivity does not, and acute exercise raises brainstem/hypothalamic perfusion while blunting insulin-mediated pressure rises — VA342")
    with (C / "VA342-matris-v278.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA342-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 175)"])
        w.writerow(["target", "mek:CBF"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_results", "42462266 no significant CBF change despite reduced conductance; 42631391 no sex difference in CO2 cerebrovascular reactivity despite higher resting CBF in females"])
        w.writerow(["counter_direction", "42295834 acute exercise increased hypothalamic and brainstem CBF while blunting the intranasal-insulin blood-pressure rise"])
        w.writerow(["bridges", "42295834 -> hypothalamus via pCASL-measured hypothalamic perfusion"])
        w.writerow(["already_in_graph", "42755846, 42554911, 42978998, 41596611, 42642765, 42323164, 42196588 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human pcASL cohorts; no hypothalamic CBF + fructose + appetite/leptin measurement in one protocol"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"CBF sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
