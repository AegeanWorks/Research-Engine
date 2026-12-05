"""VA53 — VA52'de olumsuzlama belirteci tasiyan 904 mekanizma kenarini
konumsal olarak siniflandirir: mekanizma kelimesi HER ZAMAN olumsuzlama
penceresindeyse (test edilmedi / 0 hit / olcumed i / kanal bos) -> KESIN ARTEFAKT,
aksi halde (baska sonlanim olumsuzlansa bile) -> OZSEL.

Sadece KESIN artefaktlar kalici olarak cikarilir; baglanti ve Brandes yeniden olculur.

Ledger'a YAZMAZ. Ciktilar:
  VA53-siniflandirma.csv   -- 904 kenarin karari + kanit baglam
  VA53-kalici-artefakt.csv -- sadece cikarilanlar
  VA53-yapi-sonrasi.csv    -- once/sonra bilesen + betweenness ilk 10
"""
import csv, re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
REG = ROOT / "09_SENTEZ/iddia-register.csv"

KW = {
    "fruktoz": ["fruktoz", "fructose"],
    "hipotalamus": ["hipotalamus", "hypothalam"],
    "POMC-AgRP": ["pomc", "agrp"],
    "inflamasyon": ["inflamasyon", "inflammation"],
    "ER-stres": ["er stres", "grp78", "ire1"],
    "otofaji": ["otofaji", "autophag"],
    "ferroptozis": ["ferroptoz", "ferroptosis", "gpx4", "slc7a11"],
}
NEG = ["ölçülmedi", "ölcumed", "test edilmedi", "0 hit", "sıfır hit", "kanalı boş",
       "yok (k12", "değil (k12", "sonlanımı yok", "ölçümü yok", "kanıtı yok",
       "doğrudan çalışma yok", "birincil yok", "ölçülmemiş"]


def build_adj(remove=()):
    adj = defaultdict(set)
    with ((C / "VA46-birlesik-kenarlar.csv")).open(encoding="utf-8") as fh:
        for e in csv.DictReader(fh):
            adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    with ((C / "VA48-yeniden-baglama.csv")).open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            a, b, e = r["isolated_claim"], r["entity"], r["main_claim"]
            adj[a].add(e); adj[e].add(a); adj[e].add(b); adj[b].add(e)
    # VA51 kalici artefaktlar + VA52 geri baglama (bos leptini kullanilmadi)
    for bad in ["iddia:1943", "iddia:2258", "iddia:2718"]:
        adj[bad].discard("mek:leptin"); adj["mek:leptin"].discard(bad)
    with ((C / "VA52-ada-baglama.csv")).open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            a, e, b = r["island_claim"], r["entity"], r["main_claim"]
            adj[a].add(e); adj[e].add(a); adj[e].add(b); adj[b].add(e)
    for s, t in remove:
        adj[s].discard(t); adj[t].discard(s)
    return adj


def classify(mech, text):
    keys = KW.get(mech, [mech.lower()])
    low = text.lower()
    positions = []
    for k in keys:
        for m in re.finditer(re.escape(k), low):
            positions.append(m.start())
    if not positions:
        return "NO_KEYWORD", ""
    substantive = 0
    contexts = []
    for p in positions[:6]:
        w = low[max(0, p - 80): p + 120]
        hit = [n for n in NEG if n in w]
        if hit:
            contexts.append(f"NEG[{hit[0]}]" + text[max(0, p - 40): p + 60].replace("\n", " ")[:90])
        else:
            substantive += 1
            contexts.append("SUBST:" + text[max(0, p - 30): p + 50].replace("\n", " ")[:70])
    if substantive == 0:
        return "CONFIRMED_ARTIFACT", " || ".join(contexts[:2])
    return "SUBSTANTIVE", " || ".join(contexts[:2])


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
            if w != s:
                bet[w] += delta[w]
    return {v: round(bet[v] / 2.0, 3) for v in bet}


def comps(adj):
    seen, out = set(), []
    for n in sorted(adj):
        if n in seen: continue
        q, c = deque([n]), []; seen.add(n)
        while q:
            u = q.popleft(); c.append(u)
            for v in sorted(adj[u]):
                if v not in seen: seen.add(v); q.append(v)
        out.append(sorted(c))
    out.sort(key=len, reverse=True)
    return out


def main():
    with (REG).open(encoding="utf-8-sig") as fh:
        rows = {x["id"]: x for x in csv.DictReader(fh)}
    with ((C / "VA52-mekanizma-denetim.csv")).open(encoding="utf-8") as fh:
        negrows = [a for a in csv.DictReader(fh)
               if a["negation_marker"] != "none"]
    decisions, remove = [], []
    for a in negrows:
        src, tgt = a["edge"].split(">")
        mech = src[4:].rstrip("-")
        cid = tgt[6:]
        decision, ctx = classify(mech, rows[cid]["claim"] or "" if cid in rows else "")
        decisions.append(dict(edge=a["edge"], verdict=decision, context=ctx))
        if decision == "CONFIRMED_ARTIFACT":
            remove.append((src.rstrip("-"), tgt))
    from collections import Counter
    print(f"classified {len(decisions)}:", dict(Counter(d["verdict"] for d in decisions)))
    with (C / "VA53-siniflandirma.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["edge", "verdict", "context"])
        w.writeheader(); w.writerows(decisions)
    with (C / "VA53-kalici-artefakt.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["source", "target"])
        w.writerows(sorted(set(remove)))

    adj0 = build_adj()
    adj1 = build_adj(remove)
    c0, c1 = comps(adj0), comps(adj1)
    bet = brandes(adj1)
    rk = sorted(adj1, key=lambda v: (-bet[v], v))[:10]
    print(f"removed={len(set(remove))} edges")
    print(f"before: components={len(c0)} sizes={[len(c) for c in c0[:3]]}")
    print(f"after:  components={len(c1)} sizes={[len(c) for c in c1[:3]]}")
    print("top betweenness after:", [(v, bet[v]) for v in rk[:6]])
    with (C / "VA53-yapi-sonrasi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["classified_edges", len(decisions)])
        w.writerow(["confirmed_artifacts_removed", len(set(remove))])
        w.writerow(["components_before", len(c0)]); w.writerow(["components_after", len(c1)])
        w.writerow(["largest_before", len(c0[0])]); w.writerow(["largest_after", len(c1[0])])
        for i, v in enumerate(rk, 1):
            w.writerow([f"top_betweenness_{i}", f"{v}={bet[v]}"])


if __name__ == "__main__":
    main()
