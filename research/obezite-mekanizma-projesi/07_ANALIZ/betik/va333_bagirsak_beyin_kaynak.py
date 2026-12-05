"""VA333 — 7. KURAL 166. UYGULAMA: mek:bagirsak_beyin_ekseni (44 kenar, 33 kaynak).
  Denetim SIFIRDAN; 33-kaynak katmaninda bagirsak_beyin_ekseni (alfabetik ilk).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42860590 2026 (Gut Microbes) — Sirt3 KO farelerde mikrobiyom degisimi
             ve davranis bozuklugu; subdiafragmatik VAGOTOMI etkiyi
             GERI ALDI (NTS GABA, amigdala/BNST) -> ANIMAL + PARTIAL
             (KARŞI-YÖN/mudyet).
    42343675 2026 (Zhen ci yan jiu) — Kisa HFD vagal afferent
             DESENSITIZASYONU yaratti; ST36 elektroakupunktur yemeği
             azaltti, vagotomi bu etkiyi ortadan kaldirdi -> ANIMAL +
             MEASUREMENT_ABSENT + PARTIAL + iştah koprusu.
    42916053 2026 (J Agric Food Chem) — HFFD obez farelerde quercetin
             mikrobiyomu/baraferi düzeltti, nöroiltihabi bastirdi,
             hipokampal PI3K/AKT/GSK3b'yi aktive etti -> ANIMAL +
             PARTIAL + iltihap/fruktoz koprusti.

  -> farkli kaynak 33 -> 36; 13 kenar. K13 on-kayit: scratch/k13-va333.md.
  NOT: K5 aleyhte arama 42860590 (vagotomi davranis etkisini silmedi?
       silip WT'ye döndürdü), 42343675 (HFD vagal sinyali DUYARSIZLASTIRDI)
       ve 42916053'ü (cok omik, tek mekanizma degil) getirdi; 42942979/
       42883860/42195997/40893427/42662784/43047723 zaten grafikte,
       derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+bagirsak_beyin_ekseni+fruktoz+iştah/leptin
       beslisi acik; fare vagus/mikrobiyom modelleri, hipotalamus
       dogrudan ölçülmedi (K12e korundu).
  Dedup uygulanir. Matris v269. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42860590", "mek:bagirsak_beyin_ekseni", "ANIMAL_MECHANISM"),
    ("PMID:42860590", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
    ("PMID:42860590", "mek:bagirsak_beyin_ekseni", "PARTIAL_MEASUREMENT"),
    ("PMID:42343675", "mek:bagirsak_beyin_ekseni", "ANIMAL_MECHANISM"),
    ("PMID:42343675", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
    ("PMID:42343675", "mek:bagirsak_beyin_ekseni", "PARTIAL_MEASUREMENT"),
    ("PMID:42343675", "mek:bagirsak_beyin_ekseni", "MEASUREMENT_ABSENT"),
    ("PMID:42343675", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:42916053", "mek:bagirsak_beyin_ekseni", "ANIMAL_MECHANISM"),
    ("PMID:42916053", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
    ("PMID:42916053", "mek:bagirsak_beyin_ekseni", "PARTIAL_MEASUREMENT"),
    ("PMID:42916053", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:42916053", "mek:fruktoz", "EVIDENCE_LINK"),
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
    with ((C / "VA332-kanonik-v257.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:bagirsak_beyin_ekseni")

    with (C / "VA333-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42860590", "MOUSE Sirt3 knockout, cohousing and subdiaphragmatic vagotomy 2026 (Gut Microbes)",
                    "Sirt3-KO mice showed mood-related behavioural changes, altered amygdala/BNST synaptic genes and gut-microbiome composition, with elevated plasma choline and reduced NTS GABA; vagotomy returned these measures toward wild-type levels",
                    "yes - ANIMAL + EVIDENCE + PARTIAL (counter-direction via vagotomy)"])
        w.writerow(["42343675", "MOUSE short-term high-fat diet and electroacupuncture at ST36 with vagotomy 2026 (Zhen ci yan jiu)",
                    "4 weeks of high-fat diet desensitized gastric vagal afferents with reduced gastric emptying, serum CCK, antral PGP9.5/CGRP and nodose-ganglion c-Fos; electroacupuncture suppressed food intake by restoring vagal afferent signalling, and vagotomy removed the effect",
                    "yes - ANIMAL + MEASUREMENT_ABSENT (vagal desensitization) + PARTIAL + appetite bridge"])
        w.writerow(["42916053", "MOUSE high-fat high-fructose diet with dietary quercetin 2026 (J Agric Food Chem)",
                    "quercetin reduced body-weight gain, improved lipids and cognition, reshaped the microbiota with more Akkermansia muciniphila, restored barrier function, suppressed neuroinflammation and activated hippocampal PI3K/AKT/GSK3beta while reducing tau phosphorylation",
                    "yes - ANIMAL + EVIDENCE + PARTIAL (multi-omic, not a single isolated target) + inflammation/fructose-context bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA333")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:bagirsak_beyin_ekseni")
    genuinely_new = after - before

    with (C / "VA333-kanonik-v258.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA332-matris-v268.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 166: gut-brain axis 33 -> 36 sources; Sirt3-linked microbiome effects depend on vagal signalling, short-term high-fat diet desensitizes gastric vagal afferents and electroacupuncture restores intake control, and quercetin reshapes microbiota to reduce obesity-linked neuroinflammation — VA333")
    with (C / "VA333-matris-v269.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA333-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 166)"])
        w.writerow(["target", "mek:bagirsak_beyin_ekseni"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "42860590 vagotomy returned Sirt3-KO behavioural and NTS measures toward wild type; 42343675 high-fat diet desensitized vagal afferents and vagotomy removed the acupuncture effect"])
        w.writerow(["bridges", "42343675 -> appetite; 42916053 -> inflammation and fructose-context diet"])
        w.writerow(["already_in_graph", "42942979, 42883860, 42195997, 40893427, 42662784, 43047723 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse vagotomy/microbiome/diet models; no human hypothalamic gut-brain + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"bagirsak_beyin_ekseni sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
