"""VA45 — Tam veri seti bağlantı ağının kenar listesini üretir.

Ledger'a YAZMAZ. Yalnızca 09_SENTEZ/iddia-register.csv okur;
07_ANALIZ/cikti/VA45-baglanti-kenar-listesi.csv yazar.
"""
import csv
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REG = ROOT / "09_SENTEZ/iddia-register.csv"
OUT = ROOT / "07_ANALIZ/cikti/VA45-baglanti-kenar-listesi.csv"

MECH = {
    'fruktoz': ['fruktoz', 'fructose', 'fruktos'],
    'hipotalamus': ['hipotalamus', 'hypothalam'],
    'leptin': ['leptin', 'leptın'],
    'POMC-AgRP': ['pomc', 'agrp'],
    'inflamasyon': ['inflamasyon', 'inflammation'],
    'ER-stres': ['er stres', 'endoplazmik retikulum', 'unfolded protein', 'ire1', 'chop', 'grp78'],
    'mitokondri': ['mitokondri', 'mitochondr'],
    'otofaji': ['otofaji', 'autophag', 'lizozom'],
    'ferroptozis': ['ferroptoz'],
    'insulin-direnci': ['insülin direnci', 'insulin resist'],
    'lipid': ['lipid', 'yağ asidi', 'triaçilgliserol'],
    'sirkadiyen': ['sirkadiyen', 'circadian', 'uyku'],
    'purinergik': ['purinergik', 'adenozin', 'atp sal', 'p2x'],
    'BBB': ['bbb', 'kan-beyin', 'blood-brain'],
    'stres-HPA': ['kortikosteron', 'corticosterone', 'hpa', 'stres ekseni'],
    'mikrobiyota': ['mikrobiyota', 'microbiota', 'gut'],
    'sukroz': ['sukroz', 'sucrose'],
}


def pmid_set(text):
    return set(re.findall(r'(?<!\d)(\d{7,8})(?!\d)', text))


def main():
    with REG.open(encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))
    by_id = {r['id']: r for r in rows}

    pmid_claims = defaultdict(set)
    claim_mech = {}
    for x in rows:
        txt = (x['source'] or '') + ' ' + (x['claim'] or '')
        lo = txt.lower()
        for p in pmid_set(txt):
            pmid_claims[p].add(x['id'])
        claim_mech[x['id']] = {m for m, keys in MECH.items() if any(k in lo for k in keys)}

    hubs = {p: ids for p, ids in pmid_claims.items() if len(ids) >= 4}

    edges = []
    def add(t, s, tgt, ev, note=''):
        edges.append({'edge_type': t, 'source': s, 'target': tgt, 'evidence': ev, 'note': note})

    # 1) hub PMID -> claim edges
    for p, ids in hubs.items():
        for cid in sorted(ids, key=int):
            r = by_id[cid]
            add('pmid_claim', f'PMID:{p}', f'iddia:{cid}',
                f"range={r['range']};bucket={r['bucket']}")

    # 2) cross-era claim<->claim edges (same PMID, different range)
    cross_pairs = 0
    for p, ids in hubs.items():
        rlist = [by_id[c] for c in ids]
        ranges = set(r['range'] for r in rlist)
        if len(ranges) < 2:
            continue
        for i in range(len(rlist)):
            for j in range(i + 1, len(rlist)):
                if rlist[i]['range'] != rlist[j]['range']:
                    add('cross_era_claim', f"iddia:{rlist[i]['id']}", f"iddia:{rlist[j]['id']}",
                        f'PMID:{p}', 'ayni birincil kaynak, farkli ID araligi')
                    cross_pairs += 1

    # 3) mechanism -> claim edges for the dominant spine + top pairs
    for m in ['fruktoz', 'hipotalamus', 'leptin', 'POMC-AgRP', 'inflamasyon', 'ER-stres', 'otofaji', 'ferroptozis']:
        for cid, ms in claim_mech.items():
            if m in ms:
                add('mechanism_claim', f'mek:{m}', f'iddia:{cid}', by_id[cid]['range'])

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['edge_type', 'source', 'target', 'evidence', 'note'])
        w.writeheader()
        w.writerows(edges)

    print(f'claims: {len(rows)}')
    print(f'hub PMIDs (>=4 claims): {len(hubs)}')
    print(f'cross-era PMIDs: {sum(1 for ids in hubs.values() if len(set(by_id[c]["range"] for c in ids)) >= 2)}')
    print(f'cross-era claim pairs: {cross_pairs}')
    print(f'edges written: {len(edges)} -> {OUT.relative_to(ROOT)}')
    print(f'leptin-mentioning claims: {sum(1 for ms in claim_mech.values() if "leptin" in ms)}')


if __name__ == '__main__':
    main()
