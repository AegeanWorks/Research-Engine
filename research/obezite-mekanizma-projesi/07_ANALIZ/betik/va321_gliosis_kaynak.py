"""VA321 — 7. KURAL 154. UYGULAMA: mek:hipotalamik_gliosis (56 kenar, 31 kaynak).
  Denetim SIFIRDAN; 31-kaynak katmaninda hipotalamik_gliosis (son hedef
  VA302'de 28→31 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    40418155 2025 (Am J Physiol Endocrinol Metab) — Sıçan VMH leptin
             reseptörü: ERKEKlerde 3 gün HFD'de enerji alımı ARTTI,
             dişi değil; Lep-Sap ile VMH reseptör silinmesi ilk
             hyperfajiyi ÖNLEDI ama sonraki alım/adipozite/glukoz
             DEGISMEDI -> EVIDENCE + PARTIAL (cinsiyet/gecicilik) +
             MEASUREMENT_ABSENT + leptin/iştah koprusti.
    43026953 2026 (Biology) — Cafeteria diyet sıçan hipotalamik
             proteomik: DÜŞÜK kilo alan Q1, kontrolen yüksek kilo
             alan Q4'ten DAHA UZAK; 17 proteinden 16'sı Q1'de farkli
             -> EVIDENCE + PARTIAL (KARŞI-YÖN) + hipotalamus koprusu.
    41818388 2026 (Science) — Mikroglia Rank sinyali: mikroglia Rank
             deletionsi hipogonadotropik hipogonadizm, median eminensde
             mikroglia aktivasyon/morfoloji bozuklugu, GnRH terminal
             temas/yiutme azaldi; insan RANK varyantlari HH hastalarinda
             -> ANIMAL_MECHANISM + EVIDENCE + mikroglia/hipotalamus koprusti.

  -> farkli kaynak 31 -> 34; 12 kenar. K13 on-kayit: scratch/k13-va321.md.
  NOT: K5 aleyhte arama 40418155 (etki sadece ilk 3 gün/erkek, sonrası
       null), 43026953 (düşük kilo alan daha büyük proteomik sapma) ve
       41818388'i (Rank kaybı GnRH'yi bozdu) getirdi; 40240914/
       42997298/42722379/41065953/41748769/42392258/42942979/
       43024513/42936480 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+hipotalamik_gliosis+fruktoz+iştah/leptin beslisi
       acik; sıçan VMH/proteomik, insan RANK genetiği üreme ekseni,
       fruktoz aynı protokolde yok (K12e korundu).
  Dedup uygulanir. Matris v257. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:40418155", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:40418155", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:40418155", "mek:hipotalamik_gliosis", "MEASUREMENT_ABSENT"),
    ("PMID:40418155", "mek:leptin", "EVIDENCE_LINK"),
    ("PMID:40418155", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:43026953", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:43026953", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:43026953", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:41818388", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
    ("PMID:41818388", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:41818388", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:41818388", "mek:hipotalamus", "EVIDENCE_LINK"),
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
    with ((C / "VA320-kanonik-v245.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:hipotalamik_gliosis")

    with (C / "VA321-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40418155", "RAT VMH leptin-receptor deletion by leptin-saporin 2025 (Am J Physiol Endocrinol Metab)",
                    "male but not female rats raised energy intake for 3 days on a 45% fat diet; deleting VMH leptin-receptor cells prevented the initial hyperphagia in males but did not change subsequent energy intake, expenditure, adiposity or glucose clearance; leptin-sensitive rats showed greater sucrose preference but more accurate compensation",
                    "yes - EVIDENCE + PARTIAL (sex-specific/transient) + MEASUREMENT_ABSENT (no later metabolic change) + leptin/appetite bridges"])
        w.writerow(["43026953", "RAT cafeteria-diet hypothalamic LC-MS/MS proteomics 2026 (Biology)",
                    "lower-weight-gain quartile Q1 was significantly farther from the control centroid than higher-weight-gain Q4 despite identical ad libitum cafeteria access; 16 of 17 FDR-significant proteins differed in Q1 versus control and only one in Q4; no major locomotion, anxiety or exploration differences except reduced grooming",
                    "yes - EVIDENCE + PARTIAL (counter-direction: lower gain shows greater divergence) + hypothalamus bridge"])
        w.writerow(["41818388", "MOUSE microglia Rank depletion plus HUMAN rare RANK variants 2026 (Science)",
                    "whole-body and microglia-specific Rank depletion caused hypogonadotropic hypogonadism with defective microglia activation and median-eminence morphological changes that reduced contacts and engulfment of GnRH terminals and impaired kisspeptin responses; rare human RANK variants were found in patients with hypogonadotropic hypogonadism",
                    "yes - ANIMAL_MECHANISM + EVIDENCE (human genetics) + microglia/hypothalamus bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA321")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:hipotalamik_gliosis")
    genuinely_new = after - before

    with (C / "VA321-kanonik-v246.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA320-matris-v256.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 154: hypothalamic gliosis 31 -> 34 sources; VMH leptin receptors drive only the first days of male rat hyperphagia, lower-weight-gain cafeteria rats show larger hypothalamic proteome divergence, and microglia Rank signalling controls median-eminence GnRH terminals with rare human RANK variants — VA321")
    with (C / "VA321-matris-v257.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA321-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 154)"])
        w.writerow(["target", "mek:hipotalamik_gliosis"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "40418155 VMH leptin-receptor loss changed only the initial 3-day hyperphagia; no later intake/expenditure/adiposity/glucose-clearance change"])
        w.writerow(["counter_direction", "43026953 lower-weight-gain Q1 rats were farther from controls than higher-weight-gain Q4 rats on hypothalamic proteomics"])
        w.writerow(["bridges", "40418155 -> leptin/appetite; 43026953 -> hypothalamus; 41818388 -> microglia/hypothalamus"])
        w.writerow(["already_in_graph", "40240914, 42997298, 42722379, 41065953, 41748769, 42392258, 42942979, 43024513, 42936480 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "rat VMH/proteomics and human RANK genetics in reproductive hypogonadism; no hypothalamic gliosis + fructose + appetite/leptin in one protocol"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"hipotalamik_gliosis sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
