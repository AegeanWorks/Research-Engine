"""VA416 — 7. KURAL 248. UYGULAMA: mek:poliyol_yolu (47 kaynak).
  Denetim SIFIRDAN; dalga-7 poliyol raporu
  (ses_dd8260a6dffe3xGoY5776tUe3i), uc PMID onceki turda EPMC
  core EXT_ID ve grafik karsilatmasiyla dogrulandi:
    41150823 2025 (Sci Signal) — mikrobiyomsuz balikta bağırsak
             sorbitolü karaciğerde F1P'ye dönüp steatoz yaptı;
             inhibisyon korudu -> endojen_fruktoz/KHK/DNL.
    40003995 2025 (IJMS) — epalrestat galaktitolü BASKILAMADI ama
             ROS/ER stresini azalttı -> MEASUREMENT_ABSENT + KARŞI-YÖN.
    40487600 2025 (World J Diabetes) — aukubin AR aracılı mikroglia
             glikoliz/iltihabı düzeltti -> iltihap.

  -> farkli kaynak 47 -> 50; 14 kenar. K13: scratch/k13-va416.md.
  NOT: 41102162 tümör, 38538210 SORD yineleme, 39275261 düşük
       katkı, 41096989 anlamsız, 42931501 böcek/araç; elendi.
  NOT: insan+hipotalamus+poliyol_yolu+fruktoz+iştah/leptin beslisi
       acik; balık/hücre/fare; merkezi fruktoz ölçümü yok (K12e).
  Dedup uygulanir. Matris v351. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41150823", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:41150823", "mek:poliyol_yolu", "ANIMAL_MECHANISM"),
    ("PMID:41150823", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
    ("PMID:41150823", "mek:endojen_fruktoz_yolu", "EVIDENCE_LINK"),
    ("PMID:41150823", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:41150823", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:41150823", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:40003995", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:40003995", "mek:poliyol_yolu", "MEASUREMENT_ABSENT"),
    ("PMID:40003995", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
    ("PMID:40487600", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:40487600", "mek:poliyol_yolu", "ANIMAL_MECHANISM"),
    ("PMID:40487600", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
    ("PMID:40487600", "mek:inflamasyon", "EVIDENCE_LINK"),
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
    with ((C / "VA414-kanonik-v339.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:poliyol_yolu")

    with (C / "VA416-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41150823", "ZEBRAFISH microbiome depletion with isotope tracing and sorbitol-synthesis inhibition 2025 (Science Signaling)",
                    "microbiome depletion on standard diets caused steatotic liver disease; host intestinal cells converted dietary glucose to sorbitol that normally was degraded by bacteria but reached liver without microbiota, becoming fructose-1-phosphate that activated glucokinase and raised glycolytic flux, glycogen and fat, while inhibiting sorbitol production or colonising with Aeromonas prevented steatosis",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + counter-direction + endogenous-fructose/fructose/KHK/DNL bridges"])
        w.writerow(["40003995", "CELL schwann cells under high galactose with ranirestat and epalrestat 2025 (International Journal of Molecular Sciences)",
                    "high galactose raised galactitol, reactive oxygen species and endoplasmic-reticulum stress; ranirestat inhibited galactitol dose-dependently but epalrestat failed to do so, yet epalrestat still blocked ROS, ER stress and glycosylation defects at sub-inhibitory doses while ranirestat did not affect glycosylation, dissociating aldose-reductase inhibition from protection",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no galactitol inhibition by epalrestat) + PARTIAL (counter-direction)"])
        w.writerow(["40487600", "MOUSE streptozotocin diabetic neuropathic pain with aucubin and AKR1B1 shRNA in BV-2 cells 2025 (World Journal of Diabetes)",
                    "aucubin improved pain and anxiety behaviour and restored microglial aerobic glycolysis and inflammation, docking and AKR1B1 silencing identified aldose reductase as the target, and aucubin failed under AKR1B1 deficiency",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (sorbitol/fructose not assayed) + inflammation bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA416")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:poliyol_yolu")
    genuinely_new = after - before

    with (C / "VA416-kanonik-v340.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA414-matris-v350.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 248: polyol pathway 47 -> 50 sources; gut-derived sorbitol reaches the liver without bacteria and becomes fructose-1-phosphate driving steatosis, epalrestat protects Schwann cells without inhibiting galactitol, and aucubin suppresses microglial glycolysis and inflammation through aldose reductase — VA416 (subagent research re-verified in main session)")
    with (C / "VA416-matris-v351.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA416-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 248)"])
        w.writerow(["target", "mek:poliyol_yolu"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "41150823 bacterial sorbitol degradation protective while microbiome depletion worsens steatosis; 40003995 protection without galactitol inhibition"])
        w.writerow(["null_result", "40003995 epalrestat failed to inhibit galactitol; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "41150823 -> endogenous fructose/fructose/KHK/DNL; 40487600 -> inflammation"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd8260a6dffe3xGoY5776tUe3i; 3 PMIDs re-verified via EPMC core EXT_ID and graph check in main session"])
        w.writerow(["already_in_graph", "41102162 tumour, 38538210 SORD overlap, 39275261 low value, 41096989 nonsignificant, 42931501 insect vehicle; excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "zebrafish, cell and mouse models; no hypothalamic polyol + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"poliyol_yolu sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
