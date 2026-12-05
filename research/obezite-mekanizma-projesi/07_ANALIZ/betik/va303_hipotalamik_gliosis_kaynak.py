"""VA303 — 7. KURAL 136. UYGULAMA: mek:hipotalamik_gliosis (49 kenar, 28 kaynak).
  Denetim SIFIRDAN; 28-kaynak katmaninda hipotalamik_gliosis
  (son hedef VA286'da 25→28 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42932041 2026 (Mol Biol Rep) — HCHF sican melatonin: hipokampus VE
             hipotalamusta GFAP+ astrosit/sitokin/lipit peroksidasyonu
             AZALDI, calisma belleği düzeldi AMA glukoz toleransi ve
             lipid profili DEGISMEDI -> ANIMAL + MEASUREMENT_ABSENT
             + astrosit/iltihap/hipotalamus koprusti.
    41594774 2025 (Brain Sci) — Gestasyonel HFD fetal LHA'da hucre
             cogalmasi/oreksin nöron yogunlugu ASTROSiT REAKTiViTESI
             artirdi -> ANIMAL + PARTIAL + astrosit/hipotalamus/iştah.
    43026981 2026 (Biology) — 5xFAD fare: hipotalamik aromataz EN ERKEN
             asamada dustu; astrositik aromataz Bifazik (önce artip sonra
             azaldi); nöronal insulin direnci ile negatif korelasyon
             -> EVIDENCE + PARTIAL + hipotalamus koprusu.

  -> farkli kaynak 28 -> 31; 14 kenar. K13 on-kayit: scratch/k13-va303.md.
  NOT: K5 aleyhte arama 42932041 (sistemik metabolizma düzelmedi),
       41594774 (prenatal programlama) ve 43026981'i (bifazik astrosit
       yaniti) getirdi; 42425174/42985128/42942979/42722379/40541637/
       41065953 zaten grafikte, derlemeler elendi. Baski ÖNCESI C3aR-
       mikroglia kaydi PMID'siz oldugu icin elendi.
  NOT: insan+hipotalamus+gliosis+fruktoz+iştah/leptin beslisi acik;
       sican/fare, fruktoz verilmedi (K12e korundu).
  Dedup uygulanir. Matris v239. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42932041", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
    ("PMID:42932041", "mek:hipotalamik_gliosis", "MEASUREMENT_ABSENT"),
    ("PMID:42932041", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:42932041", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:42932041", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:42932041", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:41594774", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
    ("PMID:41594774", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:41594774", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:41594774", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:41594774", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:43026981", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:43026981", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:43026981", "mek:hipotalamus", "EVIDENCE_LINK"),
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
    with ((C / "VA302-kanonik-v227.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:hipotalamik_gliosis")

    with (C / "VA303-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42932041", "RAT high-carbohydrate high-fat diet, melatonin 2026 (Mol Biol Rep)",
                    "melatonin reduced GFAP-positive astrocytes, pro-inflammatory cytokines and lipid peroxidation in hippocampus and hypothalamus and restored working memory, but did not improve glucose tolerance or lipid profiles",
                    "yes - ANIMAL + MEASUREMENT_ABSENT (systemic metabolism unchanged) + astrocyte/inflammation/hypothalamus bridges"])
        w.writerow(["41594774", "RAT fetal lateral hypothalamic area, gestational HFD 2025 (Brain Sci)",
                    "maternal 60% fat diet increased cell proliferation and orexin-neuron density and induced early astrocyte reactivity in the fetal lateral hypothalamus",
                    "yes - ANIMAL + PARTIAL (prenatal programming) + astrocyte/hypothalamus/appetite bridges"])
        w.writerow(["43026981", "MOUSE 5xFAD Alzheimer progression, aromatase 2026 (Biology)",
                    "hypothalamic aromatase declined at the earliest stage examined, preceding cortex and hippocampus; astrocytic aromatase showed a biphasic response and neuronal aromatase correlated negatively with neuronal insulin-resistance signalling",
                    "yes - EVIDENCE + PARTIAL (biphasic astrocyte response) + hypothalamus bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA303")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:hipotalamik_gliosis")
    genuinely_new = after - before

    with (C / "VA303-kanonik-v228.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA302-matris-v238.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 136: hypothalamic gliosis 28 -> 31 sources; melatonin reduces hypothalamic astrocyte reactivity without correcting systemic metabolism, gestational HFD programs orexin neurons and astrocytes prenatally, and hypothalamic aromatase loss precedes other regions with biphasic astrocytic response — VA303")
    with (C / "VA303-matris-v239.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA303-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 136)"])
        w.writerow(["target", "mek:hipotalamik_gliosis"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "42932041 reduced gliosis and improved memory without improving glucose tolerance or lipid profile; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "42932041 -> astrocyte/inflammation/hypothalamus; 41594774 -> astrocyte/hypothalamus/appetite; 43026981 -> hypothalamus"])
        w.writerow(["already_in_graph", "42425174, 42985128, 42942979, 42722379, 40541637, 41065953 present; C3aR preprint (no PMID) excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "rat/mouse; no fructose; no human hypothalamic gliosis + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"hypothalamic gliosis sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
