"""
GTEx ve Open Food Facts — DÜZELTME VE TAMAMLAMA

DÜZELTİLEN İKİ KUSUR (dis_kaynak2_kur.py ilk çalıştırmasında):
  1. GTEx medianGeneExpression, `datasetId=gtex_v8` PARAMETRESİ OLMADAN
     HTTP 200 + BOŞ LİSTE döndürüyor. Hata yok, sessiz boş sonuç.
     -> 20 genin 19'u kayboldu. datasetId zorunlu.
  2. OFF sorgularının bir kısmı geçici olarak başarısız olup None bıraktı;
     yeniden denenir.
"""
from __future__ import annotations

import time

import pandas as pd
import requests

import nhanes as nh

DIS2 = nh.KOK / "veri" / "dis2"
UA = {"User-Agent": nh.UA}
DATASET = "gtex_v8"              # ⚠ zorunlu

GENLER = {
    "NNMT": "H34 — nikotinamid N-metiltransferaz",
    "NAMPT": "H34 — NAD+ kurtarma yolu",
    "KHK": "H03 — fruktokinaz",
    "ALDOB": "H03 — aldolaz B",
    "SLC2A5": "H03 — GLUT5 fruktoz taşıyıcı",
    "AKR1B1": "Tur 10 — aldoz redüktaz",
    "SORD": "Tur 10 — sorbitol dehidrogenaz",
    "LRRC8A": "Tur 10 — SWELL1",
    "AVPR2": "Tur 10 — vazopressin V2R",
    "HSD11B1": "Tur 14 — 11β-HSD1",
    "H6PD": "Tur 14 — H6PDH",
    "GDF15": "Tur 16 — GDF15",
    "GFRAL": "Tur 16 — GDF15 reseptörü",
    "FGF21": "Tur 16 — FGF21",
    "KLB": "Tur 16 — β-klotho",
    "KL": "Tur 16 — α-klotho",
    "LCN2": "Tur 17 — lipokalin-2",
    "SOST": "Tur 17 — sklerostin",
    "ADRB3": "H33 — β3-adrenerjik reseptör",
    "LOX": "H33 — lizil oksidaz",
}


def gtex():
    print("=" * 78); print("GTEx — doku başına medyan ifade (datasetId düzeltmesiyle)"); print("=" * 78)
    satir = []
    for gen, aciklama in GENLER.items():
        gid = None
        for k in range(3):
            try:
                r = requests.get(f"https://gtexportal.org/api/v2/reference/gene?geneId={gen}",
                                 headers=UA, timeout=60)
                if r.status_code == 200:
                    tam = [x for x in r.json().get("data", [])
                           if x.get("geneSymbol", "").upper() == gen]
                    if tam:
                        gid = tam[0]["gencodeId"]
                    break
                time.sleep(2 * (k + 1))
            except Exception:
                time.sleep(2 * (k + 1))
        if not gid:
            print(f"  ✗ {gen}: gencodeId çözülemedi"); continue

        n = 0
        for k in range(3):
            try:
                r = requests.get("https://gtexportal.org/api/v2/expression/medianGeneExpression",
                                 params={"gencodeId": gid, "datasetId": DATASET,
                                         "itemsPerPage": 250},
                                 headers=UA, timeout=120)
                if r.status_code == 200:
                    for x in r.json().get("data", []):
                        satir.append({"gen": gen, "aciklama": aciklama,
                                      "doku": x.get("tissueSiteDetailId"),
                                      "medyan_tpm": x.get("median")})
                        n += 1
                    break
                time.sleep(2 * (k + 1))
            except Exception:
                time.sleep(2 * (k + 1))
        print(f"  {'✓' if n else '✗'} {gen:9s} {n:3d} doku   {aciklama}")
        time.sleep(0.4)

    df = pd.DataFrame(satir)
    df.to_parquet(DIS2 / "gtex_ifade.parquet", index=False)
    print(f"\n  -> gtex_ifade.parquet  {len(df):,} satır, {df.gen.nunique()} gen")

    if len(df):
        print("\n" + "=" * 78)
        print("ADİPOZ DOKU (subkutan vs visseral) — medyan TPM")
        print("=" * 78)
        p = df[df.doku.isin(["Adipose_Subcutaneous", "Adipose_Visceral_Omentum"])]
        piv = p.pivot_table(index="gen", columns="doku", values="medyan_tpm")
        piv = piv.join(df.groupby("gen").aciklama.first())
        piv = piv.sort_values("Adipose_Subcutaneous", ascending=False)
        print(f"  {'gen':9s} {'subkutan':>10s} {'visseral':>10s}  açıklama")
        for g, r_ in piv.iterrows():
            sk = r_.get("Adipose_Subcutaneous", float('nan'))
            vs = r_.get("Adipose_Visceral_Omentum", float('nan'))
            print(f"  {g:9s} {sk:10.2f} {vs:10.2f}  {r_.aciklama}")

        print("\n" + "=" * 78)
        print("HER GEN İÇİN EN YÜKSEK 3 DOKU")
        print("=" * 78)
        for g, gr in df.groupby("gen"):
            ust = gr.nlargest(3, "medyan_tpm")
            print(f"  {g:9s} " + " | ".join(f"{r_.doku}={r_.medyan_tpm:.0f}" for _, r_ in ust.iterrows()))


def off_tamamla():
    print("\n" + "=" * 78); print("Open Food Facts — eksik hücrelerin tekrar denenmesi"); print("=" * 78)
    yol = DIS2 / "off_katki_ulke.parquet"
    if not yol.exists():
        print("  off_katki_ulke.parquet yok, atlanıyor"); return
    df = pd.read_parquet(yol)
    eksik = df[df.urun_sayisi.isna()]
    print(f"  eksik hücre: {len(eksik)} / {len(df)}")
    temel = "https://world.openfoodfacts.org/api/v2/search"
    for i, r_ in eksik.iterrows():
        url = f"{temel}?additives_tags={r_.katki_kodu}&countries_tags_en={r_.ulke}&fields=code&page_size=1"
        for k in range(4):
            try:
                rr = requests.get(url, headers=UA, timeout=90)
                if rr.status_code == 200:
                    df.loc[i, "urun_sayisi"] = rr.json().get("count")
                    break
                time.sleep(3 * (k + 1))
            except Exception:
                time.sleep(3 * (k + 1))
        time.sleep(1.0)
    kalan = int(df.urun_sayisi.isna().sum())
    df.to_parquet(yol, index=False)
    print(f"  tamamlandı; kalan eksik: {kalan}")

    payda_yol = DIS2 / "off_ulke_payda.parquet"
    if payda_yol.exists():
        pay = pd.read_parquet(payda_yol)
        for i, r_ in pay[pay.toplam_urun.isna()].iterrows():
            for k in range(4):
                try:
                    rr = requests.get(f"{temel}?countries_tags_en={r_.ulke}&fields=code&page_size=1",
                                      headers=UA, timeout=90)
                    if rr.status_code == 200:
                        pay.loc[i, "toplam_urun"] = rr.json().get("count"); break
                    time.sleep(3 * (k + 1))
                except Exception:
                    time.sleep(3 * (k + 1))
            time.sleep(1.0)
        pay.to_parquet(payda_yol, index=False)
        print(f"  payda: {pay.to_dict('records')}")

        # Payda ile normalize edilmiş oran
        m = df.merge(pay, on="ulke")
        m["oran_bin"] = 1000 * m.urun_sayisi / m.toplam_urun
        m.to_parquet(DIS2 / "off_katki_oran.parquet", index=False)
        print("\n  KATKI MADDESİ YAYGINLIĞI (ülkedeki 1000 ürün başına)")
        piv = m.pivot_table(index="katki_adi", columns="ulke", values="oran_bin")
        print(piv.round(1).to_string())


if __name__ == "__main__":
    gtex()
    off_tamamla()
