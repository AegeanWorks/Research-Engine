"""VA368 — 7. KURAL 201. UYGULAMA: mek:POMC-AgRP (81 kenar, 39 kaynak).
  Denetim SIFIRDAN; 39-kaynak katmaninda POMC-AgRP (alfabetik ilk;
  son hedef VA350'de 36→39 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42958748 2026 (Adv Sci) — UBE3A silinmesi AgRP nöronlarinda
             hiperfaji/obezite/hiperleptinemi yapti; GSK-J4 düzeltti
             AMA UTX'in nedensel katkisi KANITLANMADI -> EVIDENCE +
             MEASUREMENT_ABSENT + iştah/leptin/hipotalamus.
    40956393 2025 (Pharmacol Rep) — Anne fruktoz diyeti yavrularda
             Pomc/Agrp/Mc4r ifadesini ve MC4R proteinini değiştirdi,
             erkeklerde sukroz tüketimi artti -> EVIDENCE + ANIMAL
             + PARTIAL + fruktoz/iştah (mezokortikolimbik kapsam).
    42680850 2026 (EMBO Rep) — POMC AMPKα1 silinmesi ERKEK farelerde
             BAT termojenezi/obezite direnci sağladi, DİŞİLERDE ETKİ
             YOK -> MEASUREMENT_ABSENT + KARŞI-YÖN + AMPK/hipotalamus.

  -> farkli kaynak 39 -> 42; 18 kenar. K13 on-kayit: scratch/k13-va368.md.
  NOT: K5 aleyhte arama 42680850 (dişi null), 41679434 (AgRP FGFR1
       KO HFD'de kötüleştirdi), 42958748 (UTX nedenselliği kanıtlanmadı)
       ve 42893998'i getirdi; 42883940/42827204/42522895/42741020/
       42269609/42265978 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+POMC-AgRP+fruktoz+iştah/leptin beslisi acik;
       fare/sıçan ARC ve mezokortikolimbik; 40956393 hipotalamik değil
       (K12e korundu).
  Dedup uygulanir. Matris v304. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42958748", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:42958748", "mek:POMC-AgRP", "ANIMAL_MECHANISM"),
    ("PMID:42958748", "mek:POMC-AgRP", "PARTIAL_MEASUREMENT"),
    ("PMID:42958748", "mek:POMC-AgRP", "MEASUREMENT_ABSENT"),
    ("PMID:42958748", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:42958748", "mek:leptin", "EVIDENCE_LINK"),
    ("PMID:42958748", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:40956393", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:40956393", "mek:POMC-AgRP", "ANIMAL_MECHANISM"),
    ("PMID:40956393", "mek:POMC-AgRP", "PARTIAL_MEASUREMENT"),
    ("PMID:40956393", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:40956393", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:42680850", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:42680850", "mek:POMC-AgRP", "ANIMAL_MECHANISM"),
    ("PMID:42680850", "mek:POMC-AgRP", "MEASUREMENT_ABSENT"),
    ("PMID:42680850", "mek:POMC-AgRP", "PARTIAL_MEASUREMENT"),
    ("PMID:42680850", "mek:AMPK", "EVIDENCE_LINK"),
    ("PMID:42680850", "mek:hipotalamus", "EVIDENCE_LINK"),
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
    with ((C / "VA367-kanonik-v292.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:POMC-AgRP")

    with (C / "VA368-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42958748", "MOUSE hypothalamic Ube3a deletion including AgRP-neuron-specific deletion under high-fat diet 2026 (Advanced Science)",
                    "hypothalamic Ube3a loss caused hyperphagia, obesity, hyperleptinaemia and impaired glucose homeostasis, and AgRP-specific deletion recapitulated the phenotype; UBE3A normally destabilises UTX, and GSK-J4 improved outcomes while the specific causal contribution of hypothalamic UTX/ATF4 remained to be established",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (UTX causality unestablished) + appetite/leptin/hypothalamus bridges"])
        w.writerow(["40956393", "RAT offspring of dams fed glucose or fructose during pregnancy and lactation 2025 (Pharmacological Reports)",
                    "maternal fructose raised dams' sugar calories, increased sucrose consumption in young adult male offspring and dysregulated glucose homeostasis in males; Pomc, Agrp, Mc4r and Mrap2 expression and synaptosomal MC4R protein changed region-, sex- and age-specifically in nucleus accumbens, prelimbic cortex, dorsal striatum and basolateral amygdala",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (mesocorticolimbic rather than hypothalamic) + fructose/appetite bridges"])
        w.writerow(["42680850", "MOUSE POMC-neuron-specific AMPKalpha1 deletion, male and female, high-fat diet 2026 (EMBO Reports)",
                    "AMPKalpha1 ablation in POMC neurons protected males but not females from diet-induced obesity through increased brown-adipose thermogenesis, with altered arcuate phosphoproteome, reduced ER stress and lower ceramide content",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT (no female protection) + PARTIAL (sex-dependent) + AMPK/hypothalamus bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA368")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:POMC-AgRP")
    genuinely_new = after - before

    with (C / "VA368-kanonik-v293.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA367-matris-v303.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 201: POMC/AgRP 39 -> 42 sources; AgRP-specific UBE3A loss drives hyperphagia and hyperleptinaemia with unproven UTX causality, maternal fructose programs mesocorticolimbic melanocortin expression, and POMC AMPKalpha1 deletion protects male but not female mice — VA368")
    with (C / "VA368-matris-v304.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA368-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 201)"])
        w.writerow(["target", "mek:POMC-AgRP"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "42680850 POMC AMPKalpha1 deletion protects males rather than causing obesity; 42958748 AgRP UBE3A loss drives hyperphagia"])
        w.writerow(["null_result", "42680850 no protection in females; 42958748 UTX causal contribution to the metabolic phenotype not established; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "42958748 -> appetite/leptin/hypothalamus; 40956393 -> fructose/appetite; 42680850 -> AMPK/hypothalamus"])
        w.writerow(["scope_note", "40956393 measures mesocorticolimbic rather than hypothalamic Pomc/Agrp; recorded with PARTIAL_MEASUREMENT"])
        w.writerow(["already_in_graph", "42883940, 42827204, 42522895, 42741020, 42269609, 42265978 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse and rat models only; no hypothalamic POMC/AgRP + fructose + appetite/leptin measurement in one record"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"POMC-AgRP sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
