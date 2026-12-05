"""VA149 — CELISKI KURALI 6. UYGULAMA: mek:leptin (4+/3-).
  16 absans/hata kenarinin 11'i MEASUREMENT_ABSENT: her biri
  fruktoz+beyin olcup LEPTIN OLCMEMIS ayri kayit. 5'i
  REGISTERED_NO_RESULTS NCT kayitlari. Bunlar KAYNAGA OZGU
  yokluklar; dugumun kendisinin olculmedigi anlamina gelmez
  (25941364 ve 23280226 zaten leptin olctu).
  -> BUTUN ABSANS KENARLARI KORUNDU; bayrak yine YANLIS POZITIF.

  Yeni aramada fruktoz+leptin ayni INSAN protokolu BULUNAMADI.
  Dogrulanan 4 kayittan 3'u baglandi, 1'i karsilik dugum yok.

  3 yeni kenar, 3 yeni dugum, matris v85. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "40381807": [("mek:istah_davranis", "REVIEW_LINK")],
    "42356152": [("mek:bagirsak_beyin_ekseni", "REVIEW_LINK")],
    "42514335": [("mek:istah_davranis", "REVIEW_LINK")],
}
UNMAPPED = {"42819189": "extrusion-processed chocolate crossover: glucose/insulin/triglycerides, no matching node"}
UNRESOLVED = "PMC12205327 fullTextXML timed out; leptin-specific content NOT confirmed at full-text level"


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
    with ((C / "VA148-kanonik-v73.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA149-celiski-cozum.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["flag", "detail", "verdict"])
        w.writerow(["11 MEASUREMENT_ABSENT on leptin", "each from a distinct fructose/brain record that did not draw leptin",
                    "FALSE POSITIVE at node level — source-specific absences, kept"])
        w.writerow(["5 REGISTERED_NO_RESULTS on leptin", "NCT00651001/06671756/01797042/03032120/02876796",
                    "registry-level absence; publication-venue issue (VA145), kept"])
        w.writerow(["counter-evidence already in graph", "PMID 25941364 and 23280226 measured leptin in human fructose protocols",
                    "node-level absence claim is therefore untenable"])
        w.writerow(["new search", "fructose + leptin in one human protocol", "NO NEW PROTOCOL FOUND"])

    with (C / "VA149-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "connected", "finding"])
        w.writerow(["40381807", 1, "aspartame systematic review/meta-analysis: glucose, insulin, appetite-related hormones; " + UNRESOLVED])
        w.writerow(["42356152", 1, "synthetic sweeteners review: metabolic, gut microbiota, neurological and behavioural effects"])
        w.writerow(["42514335", 1, "plant-derived adjuncts for obesity management; appetite/energy intake"])
        w.writerow(["42819189", 0, UNMAPPED["42819189"]])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=et, origin="VA149")); added += 1
    with (C / "VA149-kanonik-v74.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA148-matris-v84.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; leptin absence flag = source-level false positive (25941364/23280226 "
                "did measure leptin); all absence edges kept; no new human fructose+leptin protocol — VA149")
    with (C / "VA149-matris-v85.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA149-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "contradiction pairs (application 6)"])
        w.writerow(["target", "mek:leptin"])
        w.writerow(["verdict", "source-level false positive; all 16 absence/error edges kept"])
        w.writerow(["counter_evidence", "PMID 25941364 and 23280226 measured leptin"])
        w.writerow(["new_human_fructose_leptin_protocol", 0])
        w.writerow(["fulltext_issue", UNRESOLVED])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("leptin flag = source-level FALSE POSITIVE; absence edges kept")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}; components={len(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
