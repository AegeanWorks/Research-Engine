"""VA310 — 7. KURAL 143. UYGULAMA: mek:poliyol_yolu (46 kenar, 29 kaynak).
  Denetim SIFIRDAN; 29-kaynak katmaninin SON düğümü poliyol_yolu
  (son hedef VA292'de 26→29 olmustu). Bu turdan sonra 29 katmani biter.

  EPMC core REST (fetch zaman asimi/HTTP000 ve bir sorgu timeout verdi;
  core abstract'ler curl.exe --max-time ile ayni REST uç noktalarindan
  EXT_ID ile alindi):
    43085071 2026 (Eur J Med Chem) — Cift ALR2/SDH inhibitörü 6l:
             diyabetik sıçanlarda sorbitol/fruktoz azaldi, myo-inozitol
             geri geldi; karaciger/bobrek korumasi ve antioksidan etki
             -> ANIMAL + PARTIAL + fruktoz koprusu.
    42792145 2026 (Antioxidants) — Soursop bağırsak metabolitleri
             fruktoz kaynakli adipotoksisitede poliyol yolu aktivasyonu,
             glutatyon/glioksalaz bozulmasi ve LOX artisini geri cevirdi
             -> ANIMAL + PARTIAL + fruktoz/iltihap koprusti.
    43027891 2026 (IJMS) — DHP türevi DHP3: hiperglisemik lensde
             opakligi %89.1, sorbitol birikimini %57.48 azaltti AMA
             KALSİYUM IÇERIĞİ DEĞİŞMEDİ -> EVIDENCE + MEASUREMENT_ABSENT
             + PARTIAL.

  -> farkli kaynak 29 -> 32; 10 kenar. K13 on-kayit: scratch/k13-va310.md.
  NOT: K5 aleyhte arama 43085071/42792145 (koruyucu) ve 43027891'i
       (kalsiyum null'u) getirdi; 42926079/42548485/42940272/
       41998215 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+poliyol+fruktoz+iştah/leptin beslisi acik;
       sıçan/lens/adipoz kompartmanlari, merkeze aktarim yok (K12e).
  Dedup uygulanir. Matris v246. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:43085071", "mek:poliyol_yolu", "ANIMAL_MECHANISM"),
    ("PMID:43085071", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
    ("PMID:43085071", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:42792145", "mek:poliyol_yolu", "ANIMAL_MECHANISM"),
    ("PMID:42792145", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
    ("PMID:42792145", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:42792145", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:43027891", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:43027891", "mek:poliyol_yolu", "MEASUREMENT_ABSENT"),
    ("PMID:43027891", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA309-kanonik-v234.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:poliyol_yolu")

    with (C / "VA310-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["43085071", "RAT dual ALR2/SDH inhibitor 6l, diabetic rats 2026 (Eur J Med Chem)",
                    "nanomolar dual inhibitor reduced renal sorbitol and fructose and restored myo-inositol, with lower AST/ALT/creatinine, reduced malondialdehyde and enhanced catalase/glutathione-peroxidase",
                    "yes - ANIMAL + PARTIAL (protective) + fructose bridge"])
        w.writerow(["42792145", "RAT ex-vivo fructose adipotoxicity plus soursop gut metabolites 2026 (Antioxidants)",
                    "fructose activated the polyol pathway, impaired glutathione and glyoxalase-1 and raised 5-LOX/12,15-LOX; soursop-fermentation metabolites dose-dependently reversed these changes and restored lipid homeostasis",
                    "yes - ANIMAL + PARTIAL (protective) + fructose/inflammation bridges"])
        w.writerow(["43027891", "RABBIT lens ex-vivo, dihydropyridine AR inhibitor DHP3 2026 (IJMS)",
                    "DHP3 reduced hyperglycaemia-induced lens opacity by 89.1% and sorbitol accumulation by 57.48%, but calcium content did not change significantly; docking scores did not correlate with inhibitory potency",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (calcium unchanged) + PARTIAL"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA310")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:poliyol_yolu")
    genuinely_new = after - before

    with (C / "VA310-kanonik-v235.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA309-matris-v245.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 143: polyol pathway 29 -> 32 sources; dual ALR2/SDH inhibition lowers renal sorbitol and fructose, soursop gut metabolites reverse fructose-driven adipotoxicity, and lens AR inhibition reduces opacity without changing calcium — VA310")
    with (C / "VA310-matris-v246.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA310-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 143)"])
        w.writerow(["target", "mek:poliyol_yolu"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "43027891 lens opacity and sorbitol fell but calcium content did not change; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "43085071 -> fructose; 42792145 -> fructose and inflammation"])
        w.writerow(["already_in_graph", "42926079, 42548485, 42940272, 41998215 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out, one query returned HTTP 000 and another timed out; core abstracts retrieved via curl.exe EXT_ID against the same REST endpoint"])
        w.writerow(["human_triad", "rat/rabbit ex-vivo and in-vivo; no human hypothalamic polyol + fructose + appetite/leptin measurement"])
        w.writerow(["tier_cleared", "no 29-source mek nodes remain after VA310"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"polyol sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
