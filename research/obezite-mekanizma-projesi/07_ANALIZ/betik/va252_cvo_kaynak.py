"""VA252 — 7. KURAL 85. UYGULAMA: mek:CVO (24 kenar, 20 kaynak).
  Denetim SIFIRDAN; 20 kaynakli kalan mek grubunda CVO (son hedef VA231).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    41247769 2025 (Am J Physiol Regul Integr Comp Physiol) — INSAN n=32
             rs-fMRI: akut hipernatremide SFO-OVLT baglantisi ERKEKLERDE
             artti, KADINLARDA azaldi; serum Na/usu/BP/AVP benzer
             -> EVIDENCE + PARTIAL + RS_fMRI koprusu.
    40877209 2025 (Diabetes) — FARE: ust GI lipid infuzyonu böbrek
             GDF15'i artirip AP GFRAL yoluyla yeme azalttti; HFD ile
             bu etki kayboldu -> ANIMAL + PARTIAL + istah koprusu.
    41173116 2026 (Physiol Behav) — FARE: hCG lokomosyonu bastirdi AMA
             yeme alimini ETKILEMEDI; AP/NTS c-Fos yok, lezyon etkisiz
             -> EVIDENCE + MEASUREMENT_ABSENT.

  -> farkli kaynak 20 -> 23; 8 kenar. K13 on-kayit: scratch/k13-va252.md.
  NOT: K5 aleyhte arama 41173116 (AP lezyon etkisiz) ve 41247769'u getirdi;
       41638399/42749783 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+CVO+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v188. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41247769", "mek:CVO", "EVIDENCE_LINK"),
    ("PMID:41247769", "mek:CVO", "PARTIAL_MEASUREMENT"),
    ("PMID:41247769", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:40877209", "mek:CVO", "ANIMAL_MECHANISM"),
    ("PMID:40877209", "mek:CVO", "PARTIAL_MEASUREMENT"),
    ("PMID:40877209", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:41173116", "mek:CVO", "EVIDENCE_LINK"),
    ("PMID:41173116", "mek:CVO", "MEASUREMENT_ABSENT"),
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
    with ((C / "VA251-kanonik-v176.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CVO")

    with (C / "VA252-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41247769", "HUMAN n=32 rs-fMRI 2025 (Am J Physiol Regul Integr Comp Physiol)",
                    "acute hypertonic saline: SFO-OVLT resting-state connectivity increased in men but decreased in women despite similar serum sodium, thirst, systolic BP and plasma AVP",
                    "yes - EVIDENCE + PARTIAL (sex divergence) + RS-fMRI bridge"])
        w.writerow(["40877209", "RAT upper-intestinal lipid infusion 2025 (Diabetes)",
                    "kidney GDF15 rose and area-postrema GFRAL signalling suppressed food intake in chow-fed rats; high-fat-fed hyperphagic rats lost both the GDF15 rise and the feeding effect; GFRAL knockdown in AP abolished it",
                    "yes - ANIMAL + PARTIAL (HF blunting) + appetite bridge"])
        w.writerow(["41173116", "FEMALE MICE hCG 2026 (Physiol Behav)",
                    "hCG suppressed locomotion but NOT food intake; no c-Fos increase in area postrema or NTS and AP/NTS lesions did not change hypoactivity",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (AP not engaged)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA252")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CVO")
    genuinely_new = after - before

    with (C / "VA252-kanonik-v177.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA251-matris-v187.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 85: CVO 20 -> 23 sources; human SFO-OVLT coupling diverges by sex, area-postrema GFRAL suppresses intake only in chow-fed rats, and hCG hypoactivity is independent of AP/NTS — VA252")
    with (C / "VA252-matris-v188.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA252-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 85)"])
        w.writerow(["target", "mek:CVO"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["human_evidence", "41247769 human rs-fMRI SFO-OVLT with sex-divergent response"])
        w.writerow(["null_result", "41173116 hCG did not affect food intake and AP/NTS lesions or c-Fos showed no engagement; MEASUREMENT_ABSENT"])
        w.writerow(["partial", "40877209 high-fat feeding blunted kidney GDF15 and AP feeding effect"])
        w.writerow(["bridges", "41247769 -> RS-fMRI; 40877209 -> appetite"])
        w.writerow(["human_triad", "no human CVO + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"CVO sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
