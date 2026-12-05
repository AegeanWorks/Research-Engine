"""VA74 — TUM siniflandirilmis mekanizma kenarlarinin (904+610+233) ORNEKLEM
OLMADAN, satir bazli, deterministik yeniden dogrulanmasi.

Her kenar icin: mekanizma alias'lari, backtick query icinde/prose'de olumlu/
prose'de olumsuz gecis sayilari + kanit metni + NIHAI karar uretilir.
Onceki kararlarla karsilastirilir. Kanonik 22 kenar (VA73) ile kesisim kontrolu.

Ledger'a YAZMAZ. Ciktilar: VA74-tam-dogrulama.csv, VA74-karsilastirma.csv,
VA74-yapi.csv
"""
import csv, re, importlib.util, sys
from collections import defaultdict, deque, Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"; B = ROOT / "07_ANALIZ/betik"
spec = importlib.util.spec_from_file_location("va53", B / "va53_negasyon_siniflandir.py")
va53 = importlib.util.module_from_spec(spec); sys.modules["va53"] = va53; spec.loader.exec_module(va53)

ALIAS = va53.KW
NEG = ["yok", "ölçülmedi", "ölcumed", "test edilmedi", "0 hit", "değil", "kanıt yok",
       "ölçümü yok", "sonlanımı yok", "kullanılmadı", "aktarım yok"]


def occ(text, low, span, mech):
    """Bir mekanizma kenari icin gecis sayilari + ilk kanit."""
    query = qpos = qneg = 0
    evidence = ""
    spans = [(m.start(), m.end()) for m in re.finditer(r"`([^`]+)`", text)]
    for a in ALIAS.get(mech, [mech.lower()]):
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


def main():
    with ((ROOT / "09_SENTEZ/iddia-register.csv")).open(encoding="utf-8-sig") as fh:
        rows = {x["id"]: x for x in csv.DictReader(fh)}
    # TUM kenarlari birlestir (tekilleştir)
    edges = set()
    for f in ["VA53-siniflandirma.csv", "VA54-substantive-reaudit.csv", "VA55-mixed-denetim.csv"]:
        if (C / f).exists():
            with ((C / f)).open(encoding="utf-8") as fh:
                for r in csv.DictReader(fh):
                    edges.add(r["edge"])
    edges = sorted(edges)
    out = []
    for edge in edges:
        src, tgt = edge.split(">")
        mech = src[4:].rstrip("-")
        cid = tgt[6:]
        txt = rows[cid]["claim"] or "" if cid in rows else ""
        low = txt.lower()
        q, pos, neg, ev = occ(txt, low, None, mech)
        if pos > 0:
            verdict = "SUBSTANTIVE"
        elif neg > 0:
            verdict = "NEGATED_ONLY_ARTIFACT"
        elif q > 0:
            verdict = "QUERY_ONLY_ARTIFACT"
        else:
            verdict = "NO_OCCURRENCE"
        out.append(dict(edge=edge, mech=mech, claim=cid, in_query=str(q),
                        prose_pos=str(pos), prose_neg=str(neg), verdict=verdict,
                        evidence=ev[:150]))
    with (C / "VA74-tam-dogrulama.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["edge","mech","claim","in_query","prose_pos","prose_neg","verdict","evidence"])
        w.writeheader(); w.writerows(out)

    counts = Counter(r["verdict"] for r in out)
    print(f"TUM dogrulanan kenar: {len(out)} (ornekleme YOK)")
    print("verdicts:", dict(counts))

    # onceki kararlarla karsilastir
    prev = {}
    for f in ["VA53-siniflandirma.csv", "VA54-substantive-reaudit.csv", "VA55-mixed-denetim.csv"]:
        if (C / f).exists():
            with ((C / f)).open(encoding="utf-8") as fh:
                for r in csv.DictReader(fh):
                    prev[r["edge"]] = r["verdict"]
    cmp = []
    for r in out:
        old = prev.get(r["edge"], "?")
        old_sub = old in ("SUBSTANTIVE", "OZSEL_PROSE")
        new_sub = r["verdict"] == "SUBSTANTIVE"
        if old_sub != new_sub:
            cmp.append(dict(edge=r["edge"], old=old, new=r["verdict"],
                            evidence=r["evidence"][:120]))
    with (C / "VA74-karsilastirma.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["edge","old","new","evidence"])
        w.writeheader(); w.writerows(cmp)
    print(f"onceki kararla uyusmayan: {len(cmp)} / {len(out)}")

    # kanonik 22 kenarla kesisim
    with ((C / "VA73-kanonik-kenarlar.csv")).open(encoding="utf-8") as fh:
        canon = {(r["source"], r["target"]) for r in csv.DictReader(fh)}
    overlap = [r["edge"] for r in out if (r["edge"].split(">")[0].rstrip("-"), r["edge"].split(">")[1]) in canon]
    print(f"kanonik 22 kenarla kesisen dogrulama kenari: {len(overlap)}")

    # betweenness (kanonik graf — degismedi)
    with ((C / "VA73-kanonik-kenarlar.csv")).open(encoding="utf-8") as fh:
        edges73 = list(csv.DictReader(fh))
    adj = defaultdict(set)
    for e in edges73:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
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
    bet = {v: round(bet[v]/2.0, 3) for v in bet}
    rk=sorted(adj,key=lambda v:(-bet[v],v))

    with (C / "VA74-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w=csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["edges_fully_verified",len(out)])
        w.writerow(["sampling","NONE (exhaustive)"])
        for k,v in counts.items(): w.writerow([f"verdict_{k}",v])
        w.writerow(["prior_disagreements",len(cmp)])
        w.writerow(["canonical_overlap",len(overlap)])
        w.writerow(["canonical_edges_unchanged",len(edges73)])
        for i,v in enumerate(rk[:10],1): w.writerow([f"top_bet_{i}",f"{v}={bet[v]}"])


if __name__=="__main__":
    main()
