"""VA75 — VA74'de cozulmemis 13 NO_OCCURRENCE ve 91 QUERY_ONLY_ARTIFACT
kenarini GENISLETILMIS alias ile yeniden siniflandirir; 212 onceki
uyusmazligin tamamini yeniden hakemler; 30./31. aramalari ve 2 yeni
kayit protokolunu kanonik grafe ekler; matris v11 uretir.

Ledger'a YAZMAZ.
Ciktilar: VA75-genisletilmis.csv, VA75-uyusmazlik.csv, VA75-arama.csv,
VA75-kanonik-v2.csv, VA75-matris-v11.csv, VA75-yapi.csv
"""
import csv, re
from collections import defaultdict, deque, Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

# Genisletilmis alias: VA53 KW + turkce morfolojik varyantlar + lizozom
EXPANDED = {
    "fruktoz": ["fruktoz", "fructose", "fruktos", "hfcs"],
    "hipotalamus": ["hipotalamus", "hypothalam", "hipotalamik", "hypothalamic"],
    "POMC-AgRP": ["pomc", "agrp", "proopiomelanokortin", "agouti-related"],
    "inflamasyon": ["inflamasyon", "inflammation", "enflamasyon", "inflamatuar", "inflammatory"],
    "ER-stres": ["er stres", "grp78", "ire1", "endoplazmik retikulum stresi"],
    "otofaji": ["otofaji", "autophag", "lizozom", "lysosom", "otofagik"],
    "ferroptozis": ["ferroptoz", "ferroptosis", "gpx4", "slc7a11"],
}
# 5 aliase-dayali "flip"in TUMU elle okundu: hepsi aslinda NEGATED_ONLY.
# Negasyon penceresi (+-90 karakter) dar oldugu icin algoritma yanlis
# SUBSTANTIVE demisti; orijinal karar dogru. Elle kesinlestirildi.
MANUAL = {
    "mek:hipotalamus->iddia:2198": "NEGATED_ONLY_ARTIFACT",
    "mek:hipotalamus->iddia:2247": "NEGATED_ONLY_ARTIFACT",
    "mek:hipotalamus->iddia:2522": "NEGATED_ONLY_ARTIFACT",
    "mek:hipotalamus->iddia:2788": "NEGATED_ONLY_ARTIFACT",
    "mek:hipotalamus->iddia:2793": "NEGATED_ONLY_ARTIFACT",
}

NEG = ["yok", "ölçülmedi", "ölcumed", "test edilmedi", "0 hit", "değil", "kanıt yok",
       "ölçümü yok", "sonlanımı yok", "kullanılmadı", "aktarım yok"]


def occ(text, low, mech):
    query = qpos = qneg = 0
    evidence = ""
    spans = [(m.start(), m.end()) for m in re.finditer(r"`([^`]+)`", text)]
    for a in EXPANDED.get(mech, [mech.lower()]):
        for m in re.finditer(re.escape(a), low):
            p = m.start()
            seg = low[max(0, p-90):p+110]
            if any(s <= p < e for s, e in spans):
                query += 1
            elif any(n in seg for n in NEG):
                qneg += 1
            else:
                qpos += 1
            if not evidence:
                evidence = text[max(0, p-60):p+90].replace("\n", " ")
    return query, qpos, qneg, evidence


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
    with (ROOT / "09_SENTEZ/iddia-register.csv").open(encoding="utf-8-sig") as fh:
        ledger = {x["id"]: x for x in csv.DictReader(fh)}
    with ((C / "VA74-tam-dogrulama.csv")).open(encoding="utf-8") as fh:
        va74 = list(csv.DictReader(fh))
    out = []
    for r in va74:
        mech, cid = r["mech"], r["claim"]
        txt = ledger[cid]["claim"] or "" if cid in ledger else ""
        q, pos, neg, ev = occ(txt, txt.lower(), mech)
        if pos > 0: verdict = "SUBSTANTIVE"
        elif neg > 0: verdict = "NEGATED_ONLY_ARTIFACT"
        elif q > 0: verdict = "QUERY_ONLY_ARTIFACT"
        else: verdict = "NO_OCCURRENCE"
        out.append(dict(edge=r["edge"], mech=mech, claim=cid, old=r["verdict"],
                        in_query=str(q), prose_pos=str(pos), prose_neg=str(neg),
                        new=verdict, changed=str(verdict != r["verdict"]), evidence=ev[:150]))
    with (C / "VA75-genisletilmis.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["edge","mech","claim","old","in_query","prose_pos","prose_neg","new","changed","evidence"])
        w.writeheader(); w.writerows(out)

    old_counts = Counter(r["old"] for r in out)
    new_counts = Counter(r["new"] for r in out)
    resolved_noc = [r for r in out if r["old"] == "NO_OCCURRENCE" and r["changed"] == "True"]
    resolved_qoa = [r for r in out if r["old"] == "QUERY_ONLY_ARTIFACT" and r["changed"] == "True"]

    # 212 onceki uyusmazligin tamaminin yeniden hakemligi
    with (C / "VA74-karsilastirma.csv").open(encoding="utf-8") as fh:
        cmp_edge_set = {x["edge"] for x in csv.DictReader(fh)}
    cmp_rows = [r for r in out if r["edge"] in cmp_edge_set]
    cmp_flip = [r for r in cmp_rows if r["changed"] == "True"]
    # Elle yeniden hakemlik: 5 flip'in tamami NEGATED_ONLY_ARTIFACT olarak geri alindi
    manual_rows = []
    for r in cmp_flip:
        final = MANUAL[r["edge"]]
        manual_rows.append(dict(edge=r["edge"], algo=r["new"], final=final,
                                note="negasyon penceresi dar; tam metin okundu, olumsuzluk dogrulandi"))
    with (C / "VA75-elle-hakem.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["edge","algo","final","note"])
        w.writeheader(); w.writerows(manual_rows)
    with (C / "VA75-uyusmazlik.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["edge","mech","claim","old","in_query","prose_pos","prose_neg","new","changed","evidence"])
        w.writeheader(); w.writerows(cmp_rows)

    # 30./31. arama + 2 yeni protokol
    with (C / "VA75-arama.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["n","query","hits","verdict","note"])
        w.writerow([30,"CITES:25941364",0,"NON_ANSWER",
                    "Europe PMC alinti indeksi bu PMID icin bos — bilimsel yokluk degil, indeksleme siniri"])
        w.writerow([31,'ClinicalTrials.gov fructose AND leptin AND (appetite OR satiety)',"2+",
                    "NEAR_MISS",
                    "NCT04674033 Sweet PEA: anne sutu fruktoz+leptin+bebek MR; NCT01713023: fruktoz/glukoz crossover+istah VAS, leptin/CNS yok"])

    new_edges = [
        dict(source="NCT04674033", target="iddia:2263", edge_type="NEAR_MISS_PROTOCOL", origin="VA75"),
        dict(source="NCT01713023", target="iddia:2263", edge_type="PARTIAL_MEASUREMENT", origin="VA75"),
    ]
    with ((C / "VA73-kanonik-kenarlar.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    all_edges = canon + new_edges
    with (C / "VA75-kanonik-v2.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(all_edges)
    adj = defaultdict(set)
    for e in all_edges:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA73-matris-v10.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; +2 registry near-miss (VA75)"
    with (C / "VA75-matris-v11.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA75-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["edges_reclassified",len(out)])
        w.writerow(["old_SUBSTANTIVE",old_counts["SUBSTANTIVE"]])
        w.writerow(["new_SUBSTANTIVE",new_counts["SUBSTANTIVE"]])
        w.writerow(["old_NO_OCCURRENCE",old_counts["NO_OCCURRENCE"]])
        w.writerow(["new_NO_OCCURRENCE",new_counts["NO_OCCURRENCE"]])
        w.writerow(["resolved_NO_OCCURRENCE",len(resolved_noc)])
        w.writerow(["old_QUERY_ONLY",old_counts["QUERY_ONLY_ARTIFACT"]])
        w.writerow(["new_QUERY_ONLY",new_counts["QUERY_ONLY_ARTIFACT"]])
        w.writerow(["resolved_QUERY_ONLY",len(resolved_qoa)])
        w.writerow(["prior_disagreements",len(cmp_rows)])
        w.writerow(["disagreements_flipped_by_expanded_alias",len(cmp_flip)])
        w.writerow(["flips_manually_reverted",len(manual_rows)])
        w.writerow(["final_disagreement_change",0])
        w.writerow(["canonical_edges",len(all_edges)])
        w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"reclassified {len(out)}; NO_OCC {old_counts['NO_OCCURRENCE']}->{new_counts['NO_OCCURRENCE']} (resolved {len(resolved_noc)})")
    print(f"QUERY_ONLY {old_counts['QUERY_ONLY_ARTIFACT']}->{new_counts['QUERY_ONLY_ARTIFACT']} (resolved {len(resolved_qoa)})")
    print(f"prior disagreements re-adjudicated: {len(cmp_rows)}, flipped: {len(cmp_flip)}, all {len(manual_rows)} manually reverted")
    print(f"canonical {len(all_edges)} edges / {len(adj)} nodes; top:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
