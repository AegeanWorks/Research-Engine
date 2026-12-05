"""VA255 — 7. KURAL 88. UYGULAMA: mek:NG2_glia (22 kenar, 20 kaynak).
  Denetim SIFIRDAN; 20 kaynakli kalan mek grubunda NG2_glia (son hedef VA229).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    28091609 2017 (Sci Rep) — FARE: leptın OPC cogaltiliyor ve remiyelinasyonu
             destekliyor; OPC'ye ozgu LepRb delesyonu etkiyi engelledi
             -> EVIDENCE + PARTIAL (koruyucu yon) + leptın koprusu.
    35693337 2022 (Front Aging Neurosci) — FARE STZ diyabet: OPC sayisi/
             fonksiyonu azaldi, ogrenme/bilis bozuldu; glukoz konsantrasyonu
             in vitro OPC'yi etkiledi -> ANIMAL + PARTIAL (fruktoz yok).
    41331284 2026 (Glia) — FARE: NG2-glia katmanlara gore morfolojik olarak
             heterojen; tek bir 'NG2-glia rolu' hukmu bu atlasla kirildi
             -> EVIDENCE + PARTIAL (yapisal, metabolik sonlanim yok).

  -> farkli kaynak 20 -> 23; 7 kenar. K13 on-kayit: scratch/k13-va255.md.
  NOT: K5 aleyhte arama 41331284 (heterojenlik) ve 28091609'u getirdi;
       39043444/38802591/41125938 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+NG2+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v191. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:28091609", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:28091609", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:28091609", "mek:leptin", "EVIDENCE_LINK"),
    ("PMID:35693337", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:35693337", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:41331284", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:41331284", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA254-kanonik-v179.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:NG2_glia")

    with (C / "VA255-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["28091609", "MOUSE demyelination model 2017 (Sci Rep)",
                    "leptin promoted OPC proliferation via ERK phosphorylation; leptin neutralisation or OPC-specific LepRb deletion inhibited proliferation and remyelination; intrathecal leptin increased OPC proliferation",
                    "yes - EVIDENCE + PARTIAL (protective direction) + leptin bridge"])
        w.writerow(["35693337", "MOUSE STZ diabetes 2022 (Front Aging Neurosci)",
                    "4- and 8-week diabetic mice showed reduced NG2+/MBP+ OPC markers and impaired water-maze, open-field, elevated-plus and tail-suspension outcomes; high glucose altered cultured OPCs",
                    "yes - ANIMAL + PARTIAL (hyperglycaemia, not fructose)"])
        w.writerow(["41331284", "MOUSE cortical morphology atlas 2026 (Glia)",
                    "StarTrack reconstruction showed layer-specific NG2-glia morphology: deep layers larger and more complex, layer 1 and corpus callosum compact; distinct subpopulations within the population",
                    "yes - EVIDENCE + PARTIAL (structural, no metabolic endpoint)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA255")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:NG2_glia")
    genuinely_new = after - before

    with (C / "VA255-kanonik-v180.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA254-matris-v190.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 88: NG2-glia 20 -> 23 sources; leptin sustains OPC proliferation/remyelination, diabetic hyperglycaemia impairs OPCs and behaviour, and a layer-specific morphology atlas breaks any single NG2-glia role — VA255")
    with (C / "VA255-matris-v191.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA255-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 88)"])
        w.writerow(["target", "mek:NG2_glia"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["protective_direction", "28091609 leptin sustains OPC proliferation and remyelination via LepRb"])
        w.writerow(["partial", "35693337 STZ hyperglycaemia not fructose; 41331284 structural atlas without metabolic endpoint"])
        w.writerow(["bridges", "28091609 -> leptin"])
        w.writerow(["already_in_graph", "39043444, 38802591, 41125938 present; not re-counted"])
        w.writerow(["human_triad", "no human hypothalamic NG2-glia + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"NG2 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
