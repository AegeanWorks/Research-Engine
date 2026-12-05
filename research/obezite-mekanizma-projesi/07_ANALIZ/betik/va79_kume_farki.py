"""VA79 — OpenAlex 'cites' listesi hala 429 (polite mailto ile de). Bunun
yerine Semantic Scholar (SS) ve Europe PMC (EPMC) alinti kumeleri PMID
uzerinden TAM KUME FARKI yapildi; farkdaki eserlerin ozet/tam metni
dogrulandi. Brandes + matris v15 uretilir. Ledger'a YAZMAZ.

Kume kaynagi:
  SS: /paper/DOI:10.1073/pnas.1503358112/citations (2 sayfa, 105 kayit,
      77 PMID) -- ham JSON tokens alinti cikti dosyasindan okundu.
  EPMC: /MED/25941364/citations (76 kayit, 75 PMID + 1 Qeios preprint).
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

SS_PMIDS = set("""26079112 26184340 26376619 26653329 27001641 27068180 27411574 27583555
27760995 28228517 28239653 28375878 28383298 28389137 28551112 28592611 28608806
28698018 28911135 29056518 29193741 29352524 29388924 29403396 29452266 29501837
29504262 29593582 29723574 29772560 30340032 30364080 30401926 30572328
30576726 30987278 31126118 31484186 31495451 31540873 31846028 31905727 31927758
31982461 32224933 32516689 33024433 33057854 33120899 33212947 33411311
33437204 33484819 33499690 33841723 33923531 34010200 34225957 34497431
35406040 36335736 36774227 37108533 37442219 37596353 38904956 39025460 40360019
40478896 40653085 40724577 41914164 41998215 42221942 42269609 42446595 26478187""".split())
# Kaynak: ham SS JSON'dan okunan 76 PMID + 2. sayfadaki 26478187 = 77.
EPMC_PMIDS = set("""42446595 41998215 41914164 40653085 40724577 40478896 40360019 42221942
39025460 38904956 37596353 37442219 37108533 36774227 36335736 35406040 34497431
34182019 34010200 33923531 33499690 33484819 33411311 34225957 33437204 33841723
31927758 33212947 33120899 33057854 33024433 31846028 32516689 32224933 31982461
31905727 31540873 31495451 31484186 31126118 30987278 30572328 30401926 30364080
30340032 29723574 29593582 29504262 29501837 29452266 29388924 29352524 29403396
29193741 29056518 28911135 28698018 28383298 28375878 28608806 28592611 28551112
28389137 28239653 28228517 27760995 27583555 27411574 27068180 27001641 26653329
26478187 26376619 26184340 26079112""".split())

# Farkdaki 5 eserin dogrulanmis ozetleri
DIFF = [
    dict(pmid="34182019", side="EPMC_ONLY", title="Neural mechanisms underlying the role of fructose in overfeeding",
         kind="REVIEW (NBCI, 2021)", verdict="REVIEW_LINK", target="mek:fruktoz",
         note="insan+hayvan derlemesi; birincil ucu olcumu yok, K12g"),
    dict(pmid="29772560", side="SS_ONLY", title="Impact of sugar on the body, brain, and behavior",
         kind="REVIEW (Front Biosci, 2018)", verdict="REVIEW_LINK", target="mek:fruktoz",
         note="seker+beyin+davranis derlemesi; birincil ucu yok"),
    dict(pmid="30576726", side="SS_ONLY", title="Memory-game with vegetable images and children's vegetable intake",
         kind="RCT (Appetite, 2019)", verdict="IRRELEVANT_CITATION", target="",
         note="fruktoz/CNS/leptin icermez; alinti baglami artefakti, grafe eklenmedi"),
    dict(pmid="42221942", side="SS_ONLY", title="US infant formulas contain primarily added sugars",
         kind="ANALYSIS (J Food Compost Anal, 2025)", verdict="IRRELEVANT_CITATION", target="",
         note="bebek mamasi seker analizi; fruktoz+CNS+leptin uculusu yok"),
    dict(pmid="42269609", side="SS_ONLY", title="Attenuated hypothalamic response to fructose (AgRP, mice)",
         kind="ANIMAL PRIMARY (Neuron, 2026)", verdict="ALREADY_LINKED_VA77", target="",
         note="VA77'de zaten ANIMAL_MECHANISM olarak bagli"),
    dict(pmid="PPR1155779", side="EPMC_ONLY_PREPRINT", title="The KHK-Polyol Axis as a Convergent Energetic Bottleneck",
         kind="Qeios preprint", verdict="PREPRINT_UNVERIFIED", target="",
         note="DOI 10.32388/r2nfg9 yalnizca kunstu; tam metin erisilemedi, VA78'de mevcut"),
]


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
    ep_only = sorted(EPMC_PMIDS - SS_PMIDS)
    ss_only = sorted(SS_PMIDS - EPMC_PMIDS)
    inter = SS_PMIDS & EPMC_PMIDS
    with (C / "VA79-kume-farki.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["SS_PMIDs",len(SS_PMIDS)]); w.writerow(["EPMC_PMIDs",len(EPMC_PMIDS)])
        w.writerow(["intersection",len(inter)])
        w.writerow(["EPMC_only",",".join(ep_only)])
        w.writerow(["SS_only",",".join(ss_only)])
        w.writerow(["EPMC_preprint","PPR1155779"])
        w.writerow(["new_human_triads_in_difference",0])

    with (C / "VA79-fark-eserleri.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["pmid","side","title","kind","verdict","target","note"])
        w.writeheader(); w.writerows(DIFF)

    with ((C / "VA78-kanonik-v5.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(r["source"], r["target"], r["edge_type"]) for r in canon}
    for r in DIFF:
        if r["target"] and r["verdict"] == "REVIEW_LINK":
            key = ("PMID:" + r["pmid"], r["target"], r["verdict"])
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA79"))
    with (C / "VA79-kanonik-v6.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA78-matris-v14.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; SS/EPMC citation sets differenced "
                                           "(74 shared, 4 unique) -> no new triad (VA79)")
    with (C / "VA79-matris-v15.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA79-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["openalex_cited_by","HTTP 429 (polite mailto also failed)"])
        w.writerow(["ss_pmids",len(SS_PMIDS)]); w.writerow(["epmc_pmids",len(EPMC_PMIDS)])
        w.writerow(["shared",len(inter)]); w.writerow(["epmc_only",len(ep_only)])
        w.writerow(["ss_only",len(ss_only)])
        w.writerow(["difference_new_triads",0])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"SS={len(SS_PMIDS)} EPMC={len(EPMC_PMIDS)} shared={len(inter)} ep_only={ep_only} ss_only={ss_only}")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes; 0 new triads in difference")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
