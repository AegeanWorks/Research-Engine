"""VA78 — (1) Europe PMC /MED/25941364/citations alternatif indeksi (76 eser,
SS 105 ve OpenAlex 136'dan farkli bir dilim; Qeios preprint dahil) incelendi;
(2) VA75'te kalan 11 kenarin (5 NO_OCCURRENCE + 6 QUERY_ONLY) TAMAMI elle
yeniden hakemlendi — hepsi dogrulandi, degisiklik yok.

Brandes betweenness ve matris v14 yeniden uretilir. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

# Europe PMC citations endpoint: /MED/25941364/citations?format=json&pageSize=100
# hitCount=76. Semantic Scholar'da gorunmeyen/one cikan kayitlar:
EPMC = [
    dict(id="PPR1155779", kind="preprint", title="The KHK-Polyol Axis as a Convergent Energetic Bottleneck in Chronic Disease Persistence",
         species="THEORY", components="KHK + poliyol ekseni (derleme/preprint)", missing="birincil olcum yok; insan uculusu yok",
         verdict="PREPRINT_MECHANISM", target="mek:fruktoz"),
    dict(id="32224933", kind="article", title="Dietary Fructose Intake and Hippocampal Structure and Connectivity during Childhood",
         species="HUMAN (103 child)", components="fruktoz + hipokampus hacmi/baglanim + MRI", missing="leptin YOK; hipotalamus YOK",
         verdict="NEAR_MISS_PROTOCOL", target="iddia:2263"),
    dict(id="29193741", kind="article", title="Energy Expenditure and Hormone Responses in Humans After Overeating HFCS vs Whole-Wheat",
         species="HUMAN (17)", components="HFCS + enerji harcama + insulin/ghrelin/kortizol + acilik VAS", missing="CNS YOK; leptin YOK",
         verdict="PARTIAL_MEASUREMENT", target="mek:fruktoz"),
    dict(id="28239653", kind="article", title="The human brain produces fructose from glucose",
         species="HUMAN", components="insan beyninde glukozdan fruktoz uretimi (MRS)", missing="leptin YOK; istah YOK",
         verdict="PARTIAL_MEASUREMENT", target="mek:fruktoz"),
    dict(id="28551112", kind="article", title="Resting state hypothalamic response to glucose predicts striatal food-cue attenuation",
         species="HUMAN", components="istirahat hipotalamik yanit + striatum + yem ipucu", missing="fruktoz YOK (glukoz); leptin YOK",
         verdict="PARTIAL_MEASUREMENT", target="mek:hipotalamus"),
]
SUMMARY_ROW = dict(id="SUMMARY", kind="endpoint", title="Europe PMC /MED/25941364/citations -> hitCount=76",
                   species="", components="yeni insan fruktoz+CNS+leptin uculusu: 0",
                   missing="OpenAlex 136 / SS 105 / EPMC 76 — uc indeksin kapsami farkli; kume farki hesaplanamadi",
                   verdict="NO_NEW_HUMAN_TRIAD", target="")

# VA75'te kalan 11 kenar: tam metin okunarak elle karar
MANUAL11 = [
    ("mek:POMC-AgRP->iddia:2247", "NO_OCCURRENCE", "PCSK1/2-CPE-sekretagogaj makinesi; POMC/AgRP kelimesi yok, ayri mekanizma"),
    ("mek:POMC-AgRP->iddia:2249", "NO_OCCURRENCE", "DCA-TGR5 gut-brain, hipokampus/frontal; POMC/AgRP yok"),
    ("mek:POMC-AgRP->iddia:2250", "NO_OCCURRENCE", "G3BP1/aldolaz beta-hucre insulini; POMC/AgRP yok"),
    ("mek:fruktoz->iddia:2092", "NO_OCCURRENCE", "KHK inhibitordu ama metinde 'fructose/fruktoz' kelimesi gecmiyor; KHK vasitasiyla dolayli"),
    ("mek:inflamasyon->iddia:2173", "NO_OCCURRENCE", "klozapin-GLUT5 intestinal; inflamasyon kelimesi yok"),
    ("mek:POMC-AgRP->iddia:2568", "QUERY_ONLY_ARTIFACT", "IRS2; POMC/AgRP yalnizca backtick arama sorgusunda; prose'da IRS2xleptin var"),
    ("mek:hipotalamus->iddia:2278", "QUERY_ONLY_ARTIFACT", "lipid damlacigi/perilipin sadece sorguda"),
    ("mek:hipotalamus->iddia:2307", "QUERY_ONLY_ARTIFACT", "GLUT5/KHK/AKR1B1/SORD sadece sorguda; HYPOMAP abstract'te yok"),
    ("mek:hipotalamus->iddia:2322", "QUERY_ONLY_ARTIFACT", "TRPM5/TRPV1/TRPA1 sadece sorguda"),
    ("mek:hipotalamus->iddia:2352", "QUERY_ONLY_ARTIFACT", "G6PD/PPP/NADPH sadece sorguda"),
    ("mek:hipotalamus->iddia:2377", "QUERY_ONLY_ARTIFACT", "MR/NR3C2 sadece sorguda; 36680746 HPA/stres, MR olculmedi"),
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
    with (C / "VA78-epmc-alinti.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["id","kind","title","species","components","missing","verdict","target"])
        w.writeheader(); w.writerows(EPMC); w.writerow(SUMMARY_ROW)

    with (C / "VA78-11kenar-hakem.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["edge","final_verdict","reason","changed"])
        for edge, verdict, reason in MANUAL11: w.writerow([edge, verdict, reason, "NO"])

    with ((C / "VA77-kanonik-v4.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(r["source"], r["target"], r["edge_type"]) for r in canon}
    for r in EPMC:
        src = ("PPR:" + r["id"]) if r["kind"] == "preprint" else ("PMID:" + r["id"])
        key = (src, r["target"], r["verdict"])
        if key not in existing:
            canon.append(dict(source=src, target=r["target"], edge_type=r["verdict"], origin="VA78"))
    with (C / "VA78-kanonik-v5.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA77-matris-v13.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; OpenAlex W1854089373; "
                                           "105 SS + 76 EPMC citing works -> no new triad (VA77-78)")
    with (C / "VA78-matris-v14.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA78-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["epmc_citing_works",76])
        w.writerow(["epmc_notable_entries",len(EPMC)])
        w.writerow(["new_human_triads",0])
        w.writerow(["unresolved_edges_manually_reviewed",len(MANUAL11)])
        w.writerow(["unresolved_edges_changed",0])
        w.writerow(["index_counts","OpenAlex=136 / SS=105 / EuropePMC=76"])
        w.writerow(["canonical_edges",len(canon)])
        w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"EPMC 76 citing works; {len(EPMC)} notable; 0 new triad")
    print(f"11 unresolved edges manually re-adjudicated, 0 changed")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
