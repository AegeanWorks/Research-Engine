"""VA48 — VA47'nin 10 yalıtık bilesenini, iddia metinlerindeki ortak
adlandırılmış varlıklarla (yazar/çalışma/mekanizma) ana grafa YENİDEN bağlar.

Ledger'a YAZMAZ. Ciktilar:
  VA48-yeniden-baglama.csv   -- yeniden baglama kenarlari (kanitli)
  VA48-komponent-ozet.csv    -- bilesen bazinda ozet
  VA48-birlesik-v2.dot       -- yalitik bilesenleri de iceren guncel graf
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REG = ROOT / "09_SENTEZ/iddia-register.csv"
COMPS = ROOT / "07_ANALIZ/cikti/VA47-baglanmamis-bilesenler.csv"
UNIFIED = ROOT / "07_ANALIZ/cikti/VA46-birlesik-kenarlar.csv"
OUT = ROOT / "07_ANALIZ/cikti"

# Her yalitik bilesen icin, ana grafidaki iddialarla gercekten paylasilan varliklar.
# (Kaynak metinlerden dogrulanmistir; VA48-raporunda ornekler verilir.)
ENTITY_MAP = {
    "C1": ["flegal", "sigara"],
    "C2": ["emzirme", "sezaryen", "sibling"],
    "C3": ["pfas", "pfoa"],
    "C4": ["paternal", "maternal", "ikiz"],
    "C5": ["klimentidis", "memeli", "çapraz"],
    "C6": ["pitolisant", "histamin", "h3"],
    "C7": ["antibiyotik", "enfeksiyon"],
    "C8": ["hall kd", "glp-1", "semaglutid"],
    "C9": ["mcas", "mastositoz"],
    "C10": ["upf", "emulgator"],
}


def main():
    with (REG).open(encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))
    by_id = {r["id"]: r for r in rows}
    with (COMPS).open(encoding="utf-8") as fh:
        comps = list(csv.DictReader(fh))
    iso_ids = set()
    comp_nodes = {}
    for c in comps:
        nodes = c["nodes"].split(";")
        comp_nodes[c["component"]] = nodes
        iso_ids |= {n[6:] for n in nodes if n.startswith("iddia:")}
    main_ids = [r["id"] for r in rows if r["id"] not in iso_ids]

    # varlik -> ana graf iddialari (tek sefer indeksle)
    ent_main = {}
    for ent in {e for v in ENTITY_MAP.values() for e in v}:
        ent_main[ent] = [cid for cid in main_ids
                         if ent in (by_id[cid]["claim"] or "").lower()]

    link_rows, summary = [], []
    for c in comps:
        comp = c["component"]
        iso_claims = [n[6:] for n in comp_nodes[comp] if n.startswith("iddia:")]
        used_ents = []
        for ent in ENTITY_MAP[comp]:
            iso_hit = [cid for cid in iso_claims if ent in (by_id[cid]["claim"] or "").lower()]
            tgt = ent_main.get(ent, [])
            if iso_hit and tgt:
                used_ents.append(ent)
                for a in iso_hit:
                    for b in tgt[:8]:  # kanit icin ilk 8 ana iddia
                        link_rows.append(dict(component=comp, isolated_claim=f"iddia:{a}",
                                              entity=ent, main_claim=f"iddia:{b}",
                                              evidence=(by_id[b]["claim"] or "")[:90]))
        summary.append(dict(component=comp, size=c["size"],
                            reattached="yes" if used_ents else "no",
                            entities=";".join(used_ents),
                            main_claims_reached=sum(len(ent_main.get(e, [])) for e in used_ents)))

    with (OUT / "VA48-yeniden-baglama.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["component", "isolated_claim", "entity", "main_claim", "evidence"])
        w.writeheader(); w.writerows(link_rows)
    with (OUT / "VA48-komponent-ozet.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["component", "size", "reattached", "entities", "main_claims_reached"])
        w.writeheader(); w.writerows(summary)

    # guncel DOT: mevcut kopru grafi + yalitik bilesenler + yeniden baglama kenarlari
    dot = ["digraph VA48_unified_v2 {", "  rankdir=LR;", "  node[shape=box,fontsize=8];",
           '  graph[label="VA44-48 unified graph + reattached islands"];']
    existing = (ROOT / "07_ANALIZ/cikti/VA46-kopru-grafi.dot").read_text(encoding="utf-8")
    body = [ln for ln in existing.splitlines()
            if ln.strip() and not ln.startswith("digraph") and not ln.startswith("}") and "label=" not in ln]
    dot += body
    for c in comps:
        comp = c["component"]
        for n in comp_nodes[comp]:
            dot.append(f'  "{n}" [shape=box,style=filled,fillcolor=mistyrose];')
    for r in link_rows:
        dot.append(f'  "{r["isolated_claim"]}" -> "{r["entity"]}" [color=orange,penwidth=0.6];')
        dot.append(f'  "{r["entity"]}" -> "{r["main_claim"]}" [color=orange,penwidth=0.6];')
    dot.append("}")
    (OUT / "VA48-birlesik-v2.dot").write_text("\n".join(dot), encoding="utf-8")

    print(f"isolated components: {len(comps)}")
    print(f"reattached: {sum(1 for s in summary if s['reattached']=='yes')}")
    print(f"reattachment edges: {len(link_rows)}")
    for s in summary:
        print(f"  {s['component']} size={s['size']} reattached={s['reattached']} "
              f"entities={s['entities']} main_claims={s['main_claims_reached']}")


if __name__ == "__main__":
    main()
