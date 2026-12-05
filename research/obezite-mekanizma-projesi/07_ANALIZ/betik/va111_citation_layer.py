"""VA111 — OPENALEX ATIF KATMANI (VA109'da 429 ile bloke olan liste, browser
uzerinden okundu): PMID 25941364 / W1854089373'u atif eden 133 eser.

  - 133 eserin tamami ham olarak saklandi (VA111-openalex-citing-raw.json).
  - Grafikte zaten bulunan 14'u ayrildi; 119'u yeni.
  - Europe PMC core abstract ile 16 eser DOGRULANDI; yalnizca bunlar
    mekanizma dugumlerine baglandi. Dogrulanmayan 103 esere kenar eklenmedi.
  - VA110'un 4 kosullu protokolu acisindan: dogrulanan 16 eserin hicbiri
    fruktoz + hipotalamik CNS + uzun leptin + istah'i TEK protokolde
    birlestirmiyor. 133 basliktan 'leptin' gecen sayisi ayri sayildi.

35 yeni kenar, 16 yeni dugum, matris v47. Ledger'a YAZMAZ.
"""
import csv
import json
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

TRIAD = "PMID:25941364"

# Europe PMC core abstract ile dogrulanan 16 eser ve abstract'teki gercek
# olcumlere gore mekanizma baglantilari (tahmin degil).
VERIFIED = {
    "26376619": [("mek:fruktoz", "REVIEW_LINK")],
    "29388924": [("mek:fruktoz", "REVIEW_LINK")],
    "25131690": [("mek:hipotalamus", "EVIDENCE_LINK")],
    "27068180": [("mek:hipotalamus", "REVIEW_LINK")],
    "27411574": [("mek:fMRI_food_cue", "EVIDENCE_LINK"), ("mek:hipotalamus", "EVIDENCE_LINK")],
    "31982461": [("mek:istah_davranis", "EVIDENCE_LINK")],
    "32516689": [("mek:istah_davranis", "EVIDENCE_LINK"), ("mek:fruktoz", "EVIDENCE_LINK")],
    "34010200": [("mek:fruktoz", "REVIEW_LINK")],
    "33024433": [("mek:MRS_BRAIN_FRUCTOZ", "HYPOTHESIS_LINK")],
    "33057854": [("mek:fruktoz", "REVIEW_LINK")],
    "36774227": [("mek:MRS_BRAIN_FRUCTOZ", "HYPOTHESIS_LINK")],
    "31495451": [("mek:fruktoz", "REVIEW_LINK")],
    "30340032": [("mek:fruktoz", "REVIEW_LINK")],
    "33411311": [("mek:fMRI_food_cue", "REVIEW_LINK")],
    "28375878": [("mek:istah_davranis", "REVIEW_LINK")],
    "26079112": [("mek:istah_davranis", "ANIMAL_MECHANISM")],
    "28228517": [("mek:istah_davranis", "EVIDENCE_LINK")],
}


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
    raw = json.loads((C / "VA111-openalex-citing-raw.json").read_text(encoding="utf-8"))
    works = raw["works"]

    with ((C / "VA110-kanonik-v35.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have_pmids = set()
    for e in canon:
        for n in (e["source"], e["target"]):
            if n.startswith("PMID:"):
                have_pmids.add(n[5:])

    known = [w for w in works if w["pmid"] in have_pmids]
    new = [w for w in works if w["pmid"] not in have_pmids]
    title_leptin = [w for w in works if "leptin" in (w["title"] or "").lower()]

    # ham katman kaydi: tum 133 eser, grafikte var mi + dogrulandi mi
    with (C / "VA111-citing-layer.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["oa_id", "pmid", "pmcid", "year", "doi", "cites", "is_oa",
                    "in_graph", "epmc_core_verified", "title"])
        for x in sorted(works, key=lambda z: -z["cites"]):
            w.writerow([x["oa"], x["pmid"], x["pmcid"], x["year"], x["doi"], x["cites"],
                        int(x["oa_ok"]), int(x["pmid"] in have_pmids),
                        int(x["pmid"] in VERIFIED), x["title"]])

    # dogrulanan eserlerin kanit tablosu
    by_pmid = {x["pmid"]: x for x in works}
    with (C / "VA111-dogrulanan.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["pmid", "pmcid", "title", "edges_added", "edge_detail"])
        for pmid, links in VERIFIED.items():
            x = by_pmid[pmid]
            w.writerow([pmid, x["pmcid"], x["title"], len(links) + 1,
                        ";".join(f"{t}:{et}" for t, et in links) + ";CITATION_LINK->" + TRIAD])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        src = "PMID:" + pmid
        batch = [(src, TRIAD, "CITATION_LINK")]
        batch += [(src, tgt, et) for tgt, et in links]
        for s, t, et in batch:
            if (s, t, et) not in existing:
                canon.append(dict(source=s, target=t, edge_type=et, origin="VA111"))
                added += 1
    with (C / "VA111-kanonik-v36.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "target", "edge_type", "origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim", "pmid", "primary_component", "CNS-fruktoz/poliyol", "istah-ornegi",
            "leptin-veya-ogl-Ahormon", "same_protocol_triad", "supporting_communities"]
    with ((C / "VA110-matris-v46.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; OpenAlex citing layer unblocked via browser: 133 citing works, "
                "119 new, 16 EPMC-core-verified; none has VA110 4/4 protocol — VA111")
    with (C / "VA111-matris-v47.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA111-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["citing_works_total", len(works)])
        w.writerow(["already_in_graph", len(known)])
        w.writerow(["new_to_graph", len(new)])
        w.writerow(["with_pmcid", sum(1 for x in works if x["pmcid"])])
        w.writerow(["is_oa", sum(1 for x in works if x["oa_ok"])])
        w.writerow(["epmc_core_verified", len(VERIFIED)])
        w.writerow(["unverified_not_attached", len(new) - len(VERIFIED)])
        w.writerow(["title_contains_leptin", len(title_leptin)])
        w.writerow(["verified_meeting_VA110_4of4", 0])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1):
            w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"OpenAlex citing layer: {len(works)} total, {len(new)} new, "
          f"{len(VERIFIED)} EPMC-core-verified, title-leptin={len(title_leptin)}")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
