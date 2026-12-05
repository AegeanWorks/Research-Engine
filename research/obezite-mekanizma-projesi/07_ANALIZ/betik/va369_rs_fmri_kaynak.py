"""VA369 — 7. KURAL 202. UYGULAMA: mek:RS_fMRI (66 kenar, 39 kaynak).
  Denetim SIFIRDAN; 39-kaynak katmaninda RS_fMRI (alfabetik ilk;
  son hedef VA351'de 36→39 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42763643 2026 (Int J Endocrinol Metab) — 676 HCP yetiskini:
             BMI/HbA1c/TSH/BP/hematokrit-biliş ilişkisini geniş
             dinlenme ağlari ARACILIK etti -> EVIDENCE + PARTIAL
             (aracılık, nedensellik değil).
    42975146 2026 (Brain Behav) — 50 hiperlipidemi + 54 kontrol,
             rs-fMRI ALFF/ReHo/FC: SDMT düştü, frontal/temporal/
             serebellar değişim; sağ inferior temporal bulgu KEŞİFSEL
             -> EVIDENCE + PARTIAL.
    41332183 2025 (Physiol Rep) — Perinatal batı diyeti, Japon
             makak bebekleri: duyusal rs-fMRI bağlantıları değişti,
             AMİGDALA bağlantıları model katkısında ÖNEMLİ DEĞİL
             -> EVIDENCE + MEASUREMENT_ABSENT + PARTIAL.

  -> farkli kaynak 39 -> 42; 10 kenar. K13 on-kayit: scratch/k13-va369.md.
  NOT: K5 aleyhte arama 41332183 (amigdala katkısı yok), 42975146
       (keşifsel bölgesel ilişki), 42763643 (aracılık modeli) ve
       42780438/42058712/42755846/41794671/42280314 zaten grafikte,
       derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+RS_fMRI+fruktoz+iştah/leptin beslisi acik;
       rs-fMRI kortikal/ağ düzeyi ölçer, hipotalamik fruktoz ölçümü
       yok (K12e korundu).
  Dedup uygulanir. Matris v305. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42763643", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:42763643", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
    ("PMID:42975146", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:42975146", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
    ("PMID:41332183", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:41332183", "mek:RS_fMRI", "ANIMAL_MECHANISM"),
    ("PMID:41332183", "mek:RS_fMRI", "MEASUREMENT_ABSENT"),
    ("PMID:41332183", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
    ("PMID:41332183", "mek:istah_davranis", "EVIDENCE_LINK"),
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
    with ((C / "VA368-kanonik-v293.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:RS_fMRI")

    with (C / "VA369-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42763643", "HUMAN 676 young adults from the Human Connectome Project, rs-fMRI independent-component networks 2026 (International Journal of Endocrinology and Metabolism)",
                    "BMI, haematocrit and TSH were significantly associated with cognition and with large-scale resting-state network connectivity, and network connectivity mediated those metabolic-cognition associations in adjusted regression models",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (mediation model, not causal)"])
        w.writerow(["42975146", "HUMAN 50 hyperlipidaemia patients and 54 controls, rs-fMRI ALFF/ReHo/functional connectivity 2026 (Brain and Behavior)",
                    "patients had lower SDMT scores and altered spontaneous activity and connectivity in frontal, temporal and cerebellar regions; associations involving the right inferior temporal gyrus were explicitly exploratory",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (exploratory regional finding)"])
        w.writerow(["41332183", "MACAQUE infant Japanese macaques exposed perinatally to a Western-style diet, rs-fMRI at four months 2025 (Physiological Reports)",
                    "a machine-learning classifier distinguished diet groups from sensory-network connectivity, with somatomotor, visual-auditory and intra-visual connections contributing most; amygdala connections were not major contributors to model performance",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT (amygdala not a contributor) + PARTIAL + appetite bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA369")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:RS_fMRI")
    genuinely_new = after - before

    with (C / "VA369-kanonik-v294.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA368-matris-v304.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 202: RS-fMRI 39 -> 42 sources; large-scale networks mediate metabolic-cognition links in young adults, hyperlipidaemia alters spontaneous frontal/temporal activity with exploratory regional associations, and perinatal Western diet shifts infant macaque sensory connectivity without amygdala contribution — VA369")
    with (C / "VA369-matris-v305.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA369-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 202)"])
        w.writerow(["target", "mek:RS_fMRI"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "41332183 amygdala connectivity was not a major contributor to the perinatal-diet classifier; MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "42763643 large-scale networks mediate rather than simply reflect metabolic-cognition associations; 41332183 sensory networks changed while amygdala did not"])
        w.writerow(["bridges", "41332183 -> appetite via perinatal Western-diet feeding context; human network studies kept at network level"])
        w.writerow(["already_in_graph", "42780438, 42058712, 42755846, 41794671, 42280314 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human connectome/hyperlipidaemia cohorts and macaque diet model; no hypothalamic RS-fMRI + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"RS_fMRI sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
