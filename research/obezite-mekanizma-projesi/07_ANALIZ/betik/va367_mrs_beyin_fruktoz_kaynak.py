"""VA367 — 7. KURAL 200. UYGULAMA: mek:MRS_BRAIN_FRUCTOZ (73 kenar, 39 kaynak).
  Denetim SIFIRDAN; 39-kaynak katmaninda MRS_BRAIN_FRUCTOZ (alfabetik
  ilk; son hedef VA349'te 36→39 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42228217 2026 (Neurochem Res) — Yüksek fruktoz / yağ+fruktoz
             fare PFC'sinde aminoasit-glukoz dengesi bozuldu,
             tanıma belleği kötüleşti -> EVIDENCE + ANIMAL + PARTIAL
             + fruktoz kopru (doku metabolomu, MRS değil).
    42613015 2026 (NMR Biomed) — 7T 1H/31P MRS, hiperglisemik
             klemp, insan frontal korteks: Glc+Tau ve fosfat
             oranları arttı -> EVIDENCE + PARTIAL (yöntemsel,
             glukoz; fruktoz ölçülmedi) + beyin-metabolizma görüntüleme.
    43090453 2026 (Metabolites) — db/db fare beyin metabolomu +
             mikrobiyom: yalnızca ERKEKlerde Y-maze biliş bozukluğu
             -> MEASUREMENT_ABSENT (dişi null) + KARŞI-YÖN +
             bağırsak-beyin kopru.

  -> farkli kaynak 39 -> 42; 11 kenar. K13 on-kayit: scratch/k13-va367.md.
  NOT: K5 aleyhte arama 43090453 (dişilerde biliş bozukluğu yok),
       41219687 (hyperpolarize piruvat kinetiği yöntemsel), 41893947/
       42712815/42978998 zaten grafikte, derlemeler birincil olmadigi
       icin elendi.
  NOT: insan+hipotalamus+MRS_BRAIN_FRUCTOZ+fruktoz+iştah/leptin
       beslisi acik; MRS kortikal/bölgesel sinyal verir, hipotalamik
       fruktoz+iştah ölçümü yok (K12e korundu).
  Dedup uygulanir. Matris v303. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42228217", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:42228217", "mek:MRS_BRAIN_FRUCTOZ", "ANIMAL_MECHANISM"),
    ("PMID:42228217", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:42228217", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:42613015", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:42613015", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:42613015", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:43090453", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:43090453", "mek:MRS_BRAIN_FRUCTOZ", "ANIMAL_MECHANISM"),
    ("PMID:43090453", "mek:MRS_BRAIN_FRUCTOZ", "MEASUREMENT_ABSENT"),
    ("PMID:43090453", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:43090453", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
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
    with ((C / "VA366-kanonik-v291.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:MRS_BRAIN_FRUCTOZ")

    with (C / "VA367-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42228217", "MOUSE control, high-fat, high-fructose and combined diets for 10 weeks, prefrontal-cortex profiling 2026 (Neurochemical Research)",
                    "body weight and visceral adiposity were driven mainly by saturated fat while hyperglycaemia appeared across diets; the combined diet most impaired recognition memory, and all diets produced distinct prefrontal amino-acid profiles with Gad1 upregulation and diet-specific glucose-metabolism gene induction",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL_MEASUREMENT (tissue neurochemistry rather than MRS) + fructose bridge"])
        w.writerow(["42613015", "HUMAN five healthy adults, 7 T interleaved 1H-MRS and 31P-MRSI during a hyperglycaemic clamp 2026 (NMR in Biomedicine)",
                    "frontal-cortex Glc+Tau rose significantly from baseline into hyperglycaemia and posterior high-energy-phosphate ratios PCr/Pi and gamma-ATP/Pi showed smaller but significant glycemia-linked changes, demonstrating a feasible multinuclear protocol",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (methodological glucose, not fructose) + brain-metabolic-imaging bridge"])
        w.writerow(["43090453", "MOUSE nine-month-old db/db and wild-type mice of both sexes, brain metabolomics plus gut microbiome and Y-maze 2026 (Metabolites)",
                    "db/db mice showed increased brain fatty acids, altered glycerophospholipids, elevated corticosterone and microbiome shifts; sex-specific metabolite and bacterial changes were present, but only male db/db mice showed Y-maze cognitive dysfunction",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT (no female cognitive deficit) + PARTIAL (sex-dependent) + gut-brain bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA367")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:MRS_BRAIN_FRUCTOZ")
    genuinely_new = after - before

    with (C / "VA367-kanonik-v292.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA366-matris-v302.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 200: brain fructose MRS node 39 -> 42 sources; high-fructose diets remodel prefrontal amino-acid/glucose profiles with memory deficits, 7 T multinuclear MRS tracks hyperglycaemic energy responses, and aged db/db mice show brain-metabolome and gut-microbiome changes with cognitive dysfunction only in males — VA367")
    with (C / "VA367-matris-v303.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA367-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 200)"])
        w.writerow(["target", "mek:MRS_BRAIN_FRUCTOZ"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "43090453 female db/db mice showed brain metabolome and microbiome shifts without Y-maze cognitive dysfunction"])
        w.writerow(["null_result", "43090453 no cognitive deficit in female db/db mice; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "42228217 -> fructose; 42613015 -> brain metabolic imaging; 43090453 -> gut-brain axis"])
        w.writerow(["scope_note", "42228217 is tissue neurochemistry not MRS; 42613015 measures glucose not fructose; both recorded with PARTIAL_MEASUREMENT"])
        w.writerow(["already_in_graph", "41893947, 42712815, 42978998, 42071250, 39705365, 40820229 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human hyperglycaemic-clamp MRS and mouse diet/diabetes models; no hypothalamic fructose MRS + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"MRS_BRAIN_FRUCTOZ sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
