"""VA329 — 7. KURAL 162. UYGULAMA: mek:KHK (52 kenar, 33 kaynak).
  Denetim SIFIRDAN; 33-kaynak katmaninda KHK (alfabetik ilk; son hedef
  VA310'da 30→33 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    27465991 2016 (Am J Physiol Renal Physiol) — 2 YIL normal diyetle
             yaslanan WT farelerde albuminuri/glomerul hasari; KHK KO
             bazal ve tuz yükü sonrasi KORUNDU, eNOS Ser1177 fosforilasyonu
             yüksek -> ANIMAL + TEMPORAL + PARTIAL + fruktoz koprusti.
    29533924 2018 (J Clin Invest) — Kalitsal fruktoz intoleransinda
             Khk yoklugu/inhibisyonu hypoglysemi ve karaciger/bagirsak
             hasarini önledi; KHK-C izoformu KORUYUCU, KHK-A degil
             -> ANIMAL + PARTIAL (KARŞI-YÖN/izoform özgüllüğü) + fruktoz.
    41781320 2026 (ACS Chem Biol) — Hiperpolarize [2-13C]fruktoz MRS
             AÇ/BEKLEMIS karacigerde direkt glukoneogenezi ayirt etti
             (KHK aracili F1P) -> EVIDENCE + TEMPORAL + PARTIAL + fruktoz.

  -> farkli kaynak 33 -> 36; 13 kenar. K13 on-kayit: scratch/k13-va329.md.
  NOT: K5 aleyhte arama 29533924 (KHK-C koruyucu, KHK-A degil),
       27465991 (düsük fruktoz diyetinde yaslanan KHK KO korumali) ve
       41781320'yu (beslenme durumuna gore sinyal degisimi) getirdi;
       42910225/43016920/41555787/42336330/41214144/42178306/
       41408829/40186919/40358849 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+KHK+fruktoz+iştah/leptin beslisi acik;
       fare böbrek/karaciger ve in vivo MRS; merkez/iştah ölçümü yok
       (K12e korundu).
  Dedup uygulanir. Matris v265. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:27465991", "mek:KHK", "ANIMAL_MECHANISM"),
    ("PMID:27465991", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:27465991", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:27465991", "mek:KHK", "TEMPORAL_CONTEXT"),
    ("PMID:27465991", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:29533924", "mek:KHK", "ANIMAL_MECHANISM"),
    ("PMID:29533924", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:29533924", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:29533924", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:41781320", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:41781320", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:41781320", "mek:KHK", "TEMPORAL_CONTEXT"),
    ("PMID:41781320", "mek:fruktoz", "EVIDENCE_LINK"),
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
    with ((C / "VA328-kanonik-v253.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:KHK")

    with (C / "VA329-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["27465991", "MOUSE wild-type versus fructokinase knockout, 2-year normal diet 2016 (Am J Physiol Renal Physiol)",
                    "aged wild-type mice developed systolic hypertension, mild albuminuria and mesangial expansion, amplified by a 3-week high-salt challenge, while fructokinase-knockout mice were protected with higher renal phosphorylated-eNOS Ser1177",
                    "yes - ANIMAL + TEMPORAL_CONTEXT (2-year ageing) + PARTIAL + fructose bridge"])
        w.writerow(["29533924", "MOUSE genetic and pharmacological KHK inhibition in hereditary fructose intolerance 2018 (J Clin Invest)",
                    "absence or inhibition of KHK prevented hypoglycaemia and liver/intestinal injury caused by aldolase-B deficiency; protection was specific to the KHK-C isoform and not KHK-A",
                    "yes - ANIMAL + PARTIAL (counter-direction: isoform-specific protection) + fructose bridge"])
        w.writerow(["41781320", "MOUSE in-vivo hyperpolarised 13C-fructose MR spectroscopy, fed versus 6-hour fasted 2026 (ACS Chem Biol)",
                    "hyperpolarised [U-2H,2-13C]fructose spectroscopy distinguished direct hepatic gluconeogenesis through KHK-mediated fructose-1-phosphate production between fed and fasted states",
                    "yes - EVIDENCE + TEMPORAL_CONTEXT (nutritional state) + PARTIAL + fructose bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA329")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:KHK")
    genuinely_new = after - before

    with (C / "VA329-kanonik-v254.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA328-matris-v264.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 162: KHK 33 -> 36 sources; fructokinase deletion protects aged mouse kidney, KHK-C rather than KHK-A inhibition rescues hereditary fructose intolerance, and hyperpolarised fructose MRS resolves KHK-dependent gluconeogenesis across fed and fasted states — VA329")
    with (C / "VA329-matris-v265.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA329-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 162)"])
        w.writerow(["target", "mek:KHK"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "29533924 protection is specific to KHK-C and not KHK-A; 27465991 knockout protects even on a low-fructose normal diet during ageing"])
        w.writerow(["bridges", "27465991, 29533924 and 41781320 -> fructose; ageing and fed/fasted encoded as TEMPORAL_CONTEXT"])
        w.writerow(["already_in_graph", "42910225, 43016920, 41555787, 42336330, 41214144, 42178306, 41408829, 40186919, 40358849 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse kidney/liver and in-vivo MRS; no hypothalamic KHK + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"KHK sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
