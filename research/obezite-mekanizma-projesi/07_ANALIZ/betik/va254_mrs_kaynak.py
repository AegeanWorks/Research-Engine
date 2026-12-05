"""VA254 — 7. KURAL 87. UYGULAMA: mek:MRS_BRAIN_FRUCTOZ (20 kaynak).
  Denetim SIFIRDAN; 20 kaynakli kalan mek grubunda MRS (son hedef VA228).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    40717267 2025 (NMR Biomed) — INSAN T1D n=17, ayni kisilerde 3T vs 7T
             hipotalamik MRS: profiller benzer AMA Glc+Tau ve PE sistemik
             sapma var; tCr referansi sapmayi azaltmadi, artirdi
             -> EVIDENCE + PARTIAL (yontem siniri) + hipotalamus koprusu.
    38922704 2024 (J Neurochem) — FARE 13C-MRS: kan kaynakli gliseraldehit
             (fruktoz/glukoz metaboliti) BBB'yi gecip beyinde glikolize
             oluyor -> EVIDENCE + BBB koprusu.
    38472611 2024 (Eur Radiol Exp) — INSAN 3T DMI tekrarlanabilirlik:
             glukoz/glutamat+laktat CoV ~%10, FDG-PET ile karsilastirilabilir
             -> EVIDENCE + PARTIAL (glukoz tracer, fruktoz degil).

  -> farkli kaynak 20 -> 23; 7 kenar. K13 on-kayit: scratch/k13-va254.md.
  NOT: K5 aleyhte arama 40717267 (sistematik sapma) ve 38472611'i getirdi;
       41185142/42216701/41873554 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+MRS+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v190. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:40717267", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:40717267", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:40717267", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:38922704", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:38922704", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:38472611", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:38472611", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA253-kanonik-v178.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:MRS_BRAIN_FRUCTOZ")

    with (C / "VA254-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40717267", "HUMAN T1D n=17, 3T vs 7T 2025 (NMR Biomed)",
                    "hypothalamic and prefrontal MRS profiles highly similar across fields but several metabolites (glucose+taurine, phosphoethanolamine) showed systematic water-referenced biases; creatine referencing did not remove them and added more differences",
                    "yes - EVIDENCE + PARTIAL (field/reference bias) + hypothalamus bridge"])
        w.writerow(["38922704", "MOUSE [U-13C]-glyceraldehyde 2024 (J Neurochem)",
                    "13C MRS of brain extracts showed blood-borne glyceraldehyde crosses the BBB and is metabolised to lactate and glutamate in brain cells; not explained by hepatic conversion to labelled glucose/lactate",
                    "yes - EVIDENCE + BBB bridge"])
        w.writerow(["38472611", "HUMAN healthy n=6, 3T DMI 2024 (Eur Radiol Exp)",
                    "deuterated-glucose DMI of brain glutamine+glutamate, lactate and glucose: within-subject CoV about -10% and between-subject -20%, best at 120 min; repeatability on par with FDG-PET",
                    "yes - EVIDENCE + PARTIAL (glucose tracer, small male sample)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA254")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:MRS_BRAIN_FRUCTOZ")
    genuinely_new = after - before

    with (C / "VA254-kanonik-v179.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA253-matris-v189.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 87: brain MRS 20 -> 23 sources; 3T-vs-7T hypothalamic field bias with worse creatine correction, 13C-MRS shows blood-borne glyceraldehyde crossing the BBB, and deuterium-MI repeatability is only comparable to FDG-PET — VA254")
    with (C / "VA254-matris-v190.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA254-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 87)"])
        w.writerow(["target", "mek:MRS_BRAIN_FRUCTOZ"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["method_limit", "40717267 3T-vs-7T systematic biases and creatine referencing made differences worse"])
        w.writerow(["bridges", "40717267 -> hypothalamus; 38922704 -> BBB (blood-borne glyceraldehyde)"])
        w.writerow(["partial", "38472611 deuterium glucose tracer, n=6 males, not fructose-specific"])
        w.writerow(["already_in_graph", "41185142, 42216701, 41873554 present; not re-counted"])
        w.writerow(["human_triad", "human hypothalamic MRS but no fructose and no appetite/leptin outcome"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"MRS sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
