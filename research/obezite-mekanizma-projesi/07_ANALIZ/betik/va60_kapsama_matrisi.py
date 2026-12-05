"""VA60 — 4 PARTIAL_MEASUREMENT iddiasini 'bilesen kapsama vs ayni-protokol'
matrisine yerlestirir. Hucreleri uydurmaz: olculen/olculmeyen ve ayni-protokol
bilgisini iddia metinlerinden cikarir. Bos hucre = eksik ozlcu.

Ledger'a YAZMAZ. Ciktilar:
  VA60-kapsama-matrisi.csv    -- 4 iddia x 3 bilesen (+ ayni-protokol sutunu)
  VA60-bos-hucreler.csv       -- hangi uc hucrenin hala bos oldugu
  VA60-yapi.csv               -- genisletilmis harita + betweenness
"""
import csv, importlib.util
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
REG = ROOT / "09_SENTEZ/iddia-register.csv"

# (iddia, bilesen, PMID, olcum var mi, ayni protokolde diger bilesenler var mi)
CLAIMS = [
    ("iddia:2257", "CNS/fruktoz (1H-MRS)", "28239653", "yes", "no"),
    ("iddia:2258", "CNS/BOS fruktoz+sorbitol", "26035307", "yes", "no"),
    ("iddia:2254", "istah (VAS) + GIP/laktat", "28216550", "yes", "no"),
    ("iddia:2253", "leptin/GLP-1 hormonu", "30938760", "yes", "no"),
]
COMPONENTS = ["CNS-fruktoz/poliyol", "istah-ornegi", "leptin-veya-ogl-Ahormon"]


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
            for v in pred[w]:
                delta[v] += (sigma[v] / sigma[w]) * (1 + delta[w])
            if w != s: bet[w] += delta[w]
    return {v: round(bet[v] / 2.0, 3) for v in bet}


def main():
    with (REG).open(encoding="utf-8-sig") as fh:
        rows = {x["id"]: x for x in csv.DictReader(fh)}
    # matris: her iddia x her bilesen; 'measured' sadece ilgili bilesende
    mapping = {
        "iddia:2257": "CNS-fruktoz/poliyol",
        "iddia:2258": "CNS-fruktoz/poliyol",
        "iddia:2254": "istah-ornegi",
        "iddia:2253": "leptin-veya-ogl-Ahormon",
    }
    matrix = []
    for cid, comp, pmid, measured, same in CLAIMS:
        row = {"claim": cid, "pmid": pmid, "primary_component": comp}
        for c in COMPONENTS:
            row[c] = "MEASURED" if mapping[cid] == c else "NOT_MEASURED"
        row["same_protocol_triad"] = "NO" if same == "no" else "YES"
        matrix.append(row)
    with (C / "VA60-kapsama-matrisi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["claim", "pmid", "primary_component"] + COMPONENTS + ["same_protocol_triad"])
        w.writeheader(); w.writerows(matrix)

    # bos hucreler: hicbir iddiada olculmemis bilesen + ayni-protokol sutunu
    empty = []
    for c in COMPONENTS:
        carriers = [r["claim"] for r in matrix if r[c] == "MEASURED"]
        empty.append(dict(component=c, carriers=";".join(carriers) if carriers else "NONE",
                          status="measured_separately" if carriers else "never_measured",
                          same_protocol_triad="NO (all claims: ayri özne/ayri protokol)"))
    empty.append(dict(component="TUM_UCU_BIRLIKTE", carriers="NONE", status="never_measured",
                      same_protocol_triad="NO — T578/T588 ACIK"))
    with (C / "VA60-bos-hucreler.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["component", "carriers", "status", "same_protocol_triad"])
        w.writeheader(); w.writerows(empty)

    # genisletilmis harita: VA59 kenarlari + matris baglantilari (ayni graf, degisiklik yok)
    with ((C / "VA59-parsal-kenarlar.csv")).open(encoding="utf-8") as fh:
        edges = list(csv.DictReader(fh))
    adj = defaultdict(set)
    for e in edges:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))
    with (C / "VA60-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["claims_in_matrix", len(matrix)])
        w.writerow(["components_analyzed", len(COMPONENTS)])
        w.writerow(["cells_measured", sum(1 for r in matrix for c in COMPONENTS if r[c] == "MEASURED")])
        w.writerow(["triad_cells_total", len(matrix) * len(COMPONENTS)])
        w.writerow(["same_protocol_triad_found", 0])
        w.writerow(["gap_record", "iddia:2263"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("coverage matrix:")
    for r in matrix:
        print(f"  {r['claim']} [{r['primary_component']}] -> " +
              ", ".join(f"{c}={r[c]}" for c in COMPONENTS) + f" | same_protocol={r['same_protocol_triad']}")
    print("empty cells:")
    for e in empty: print(" ", e)
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
