"""VA55 — VA54'te kalan 3 NO_KEYWORD ve 233 MIXED kenarini cozer:
  - NO_KEYWORD: tam metinde alias ara; yoksa KESIN_ARTEFAKT
  - MIXED: 'prose' gecisler cumle duzeyinde olumsuzlama iceriyorsa KESIN_ARTEFAKT,
           en az bir olumlu prose cumlesi varsa OZSEL
Sadece kesin artefaktlar cikarilir; bilesen + Brandes yeniden olculur.

Ledger'a YAZMAZ. Ciktilar: VA55-nokeyword-cozum.csv, VA55-mixed-denetim.csv,
VA55-yapi.csv
"""
import csv, re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
REG = ROOT / "09_SENTEZ/iddia-register.csv"
ALIAS = {
    "fruktoz": ["fructose", "fruktoz", "fruktos", "hfcs"],
    "hipotalamus": ["hypothalamus", "hipotalamus", "hypothalamic", "hipotalamik"],
    "POMC-AgRP": ["pomc", "agrp", "nöropeptit", "cpe", "pcsk1", "pcsk2"],
    "inflamasyon": ["inflammation", "inflamasyon", "nlrp3", "il-1"],
    "ER-stres": ["er stress", "er stres", "grp78", "ire1", "bip/chop"],
    "otofaji": ["autophag", "otofaji", "lizozom", "lysosom", "chmp4b"],
    "ferroptozis": ["ferroptosis", "ferroptoz", "gpx4", "slc7a11"],
}
NEG = ["yok", "ölçülmedi", "ölcumed", "test edilmedi", "0 hit", "değil",
       "kanıt yok", "ölçümü yok", "sonlanımı yok", "kullanılmadı", "aktarım yok"]


def sentence_of(text, pos):
    """Procedure: pos'u iceren cumleyi (madde isaretleriyle sinirli) dondur."""
    starts = [0] + [m.end() for m in re.finditer(r"[.!?]\s|\*\*", text)]
    starts = sorted(set(s for s in starts if s <= pos))
    s = starts[-1]
    # cumle sonu
    ends = [m.start() for m in re.finditer(r"[.!?]\s|\*\*", text) if m.start() > pos]
    e = min(ends) if ends else len(text)
    return text[s:e]


def build_adj(remove):
    adj = defaultdict(set)
    with ((C / "VA46-birlesik-kenarlar.csv")).open(encoding="utf-8") as fh:
        for e in csv.DictReader(fh):
            adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    with ((C / "VA48-yeniden-baglama.csv")).open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            a, b, e = r["isolated_claim"], r["entity"], r["main_claim"]
            adj[a].add(e); adj[e].add(a); adj[e].add(b); adj[b].add(e)
    for bad in ["iddia:1943", "iddia:2258", "iddia:2718"]:
        adj[bad].discard("mek:leptin"); adj["mek:leptin"].discard(bad)
    with ((C / "VA52-ada-baglama.csv")).open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            a, e, b = r["island_claim"], r["entity"], r["main_claim"]
            adj[a].add(e); adj[e].add(a); adj[e].add(b); adj[b].add(e)
    for f in ["VA53-kalici-artefakt.csv"]:
        with ((C / f)).open(encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                adj[r["source"]].discard(r["target"]); adj[r["target"]].discard(r["source"])
    # VA54 query-only + NO_KEYWORD artefaktlari
    with ((C / "VA54-substantive-reaudit.csv")).open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["verdict"] == "QUERY_ONLY_ARTIFACT":
                s, t = r["edge"].split(">") ; s = s.rstrip("-")
                adj[s].discard(t); adj[t].discard(s)
    with ((C / "VA54-nokeyword-duzeltme.csv")).open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["verdict"] == "RESOLVED_ARTIFACT":
                s, t = r["edge"].split(">") ; s = s.rstrip("-")
                adj[s].discard(t); adj[t].discard(s)
    for s, t in remove:
        adj[s].discard(t); adj[t].discard(s)
    return adj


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
    with ((C / "VA54-nokeyword-duzeltme.csv")).open(encoding="utf-8") as fh:
        nk = [r for r in csv.DictReader(fh)
          if r["verdict"] == "STILL_UNRESOLVED"]
    nk_dec = []
    for r in nk:
        src, tgt = r["edge"].split(">")
        mech = src[4:].rstrip("-"); cid = tgt[6:]
        full = (rows[cid]["claim"] or "").lower()
        hits = [a for a in ALIAS.get(mech, []) if a in full]
        dec = "HAS_KEYWORD_SUBSTANTIVE" if hits else "KEYWORD_ABSENT_CONFIRMED_ARTIFACT"
        nk_dec.append(dict(edge=r["edge"], verdict=dec, alias_hits=";".join(hits),
                           snippet=full[:100]))
    with (C / "VA55-nokeyword-cozum.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["edge", "verdict", "alias_hits", "snippet"])
        w.writeheader(); w.writerows(nk_dec)
    print("NO_KEYWORD:", [(r["edge"], r["verdict"]) for r in nk_dec])

    with ((C / "VA54-substantive-reaudit.csv")).open(encoding="utf-8") as fh:
        mixed = [r for r in csv.DictReader(fh)
             if r["verdict"] == "MIXED"]
    mdec = []
    for r in mixed:
        src, tgt = r["edge"].split(">")
        mech = src[4:].rstrip("-"); cid = tgt[6:]
        txt = rows[cid]["claim"] or ""
        low = txt.lower()
        spans = [(m.start(), m.end()) for m in re.finditer(r"`([^`]+)`", txt)]
        positive_prose = 0; neg_prose = 0
        for a in ALIAS.get(mech, []):
            for m in re.finditer(re.escape(a), low):
                if any(s <= m.start() < e for s, e in spans):
                    continue
                sent = sentence_of(txt, m.start()).lower()
                if any(n in sent for n in NEG):
                    neg_prose += 1
                else:
                    positive_prose += 1
        verdict = "OZSEL_PROSE" if positive_prose else ("NEGATED_PROSE_ARTIFACT" if neg_prose else "BELIRSIZ")
        mdec.append(dict(edge=r["edge"], positive_prose=str(positive_prose),
                         negated_prose=str(neg_prose), verdict=verdict))
    from collections import Counter
    print("MIXED:", dict(Counter(x["verdict"] for x in mdec)))
    with (C / "VA55-mixed-denetim.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["edge", "positive_prose", "negated_prose", "verdict"])
        w.writeheader(); w.writerows(mdec)

    remove = []
    remove += [(r["edge"].split(">")[0].rstrip("-"), r["edge"].split(">")[1])
               for r in nk_dec if r["verdict"].endswith("ARTIFACT")]
    remove += [(r["edge"].split(">")[0].rstrip("-"), r["edge"].split(">")[1])
               for r in mdec if r["verdict"] == "NEGATED_PROSE_ARTIFACT"]
    adj = build_adj(remove)
    cc = comps(adj)
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))[:10]
    print(f"removed={len(set(remove))} edges; components={len(cc)} sizes={[len(c) for c in cc[:6]]}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])
    with (C / "VA55-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["nokeyword_resolved", len(nk_dec)])
        w.writerow(["mixed_audited", len(mdec)])
        w.writerow(["mixed_ozsel", sum(1 for x in mdec if x["verdict"] == "OZSEL_PROSE")])
        w.writerow(["mixed_negated_artifact", sum(1 for x in mdec if x["verdict"] == "NEGATED_PROSE_ARTIFACT")])
        w.writerow(["mixed_belirsiz", sum(1 for x in mdec if x["verdict"] == "BELIRSIZ")])
        w.writerow(["edges_removed", len(set(remove))])
        w.writerow(["components", len(cc)]); w.writerow(["largest", len(cc[0])])
        for i, v in enumerate(rk, 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])


if __name__ == "__main__":
    main()
