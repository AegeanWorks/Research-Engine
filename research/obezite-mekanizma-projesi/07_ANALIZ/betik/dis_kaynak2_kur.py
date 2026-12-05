"""
DIŞ KAYNAKLAR — 2. TUR İNDİRME

Yoklamada (dis_kaynak2_yokla.py) çalıştığı DOĞRULANAN uç noktalar indirilir.
Çıktı: veri/dis2/

1. USDA FoodData Central (SR Legacy + Foundation)
     Gıda başına besin öğesi bileşimi. Hangi gıdalar niasin taşıyor?
     -> VA-17d: "artan niasin nereden geliyor?" sorusunun bileşim ayağı.

2. Open Food Facts — KATKI MADDESİ maruziyeti
     Ürün düzeyinde E-numarası etiketleri. Katkı × ülke ürün sayısı.
     -> Kullanıcının "katkı maddelerine tek tek bak" isteğinin veri ayağı.
     ⚠ Bu bir TÜKETİM ölçüsü DEĞİL, ürün ÇEŞİTLİLİĞİ ölçüsüdür (§sınırlamalar).

3. GTEx — doku başına gen ifadesi
     NNMT (H34), KHK/AKR1B1 (H03 fruktoz), HSD11B1/H6PD (Tur 14),
     LRRC8A (Tur 10), GDF15/FGF21/KLB/LCN2/SOST (Tur 16-17).
     -> Mekanizma iplerinin hangi dokuda ifade edildiği.

4. WHO GHO — tam gösterge listesi (hangi ekolojik testler mümkün)
5. Eurostat EHIS — Avrupa BMI
6. OECD — vücut ağırlığı göstergeleri
"""
from __future__ import annotations

import io
import time
import zipfile

import pandas as pd
import requests

import nhanes as nh

DIS2 = nh.KOK / "veri" / "dis2"
DIS2.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": nh.UA}

# ---- 3. GTEx gen listesi: projedeki mekanizma iplerinin genleri ----
GENLER = {
    "NNMT": "H34 — nikotinamid N-metiltransferaz (Nature 2014)",
    "KHK": "H03 — fruktokinaz",
    "ALDOB": "H03 — aldolaz B",
    "AKR1B1": "Tur 10 — aldoz redüktaz (poliol yolu)",
    "SORD": "Tur 10 — sorbitol dehidrogenaz",
    "HSD11B1": "Tur 14 — 11β-HSD1",
    "H6PD": "Tur 14 — H6PDH (ER NADPH)",
    "LRRC8A": "Tur 10 — SWELL1",
    "GDF15": "Tur 16 — GDF15",
    "FGF21": "Tur 16 — FGF21",
    "KLB": "Tur 16 — β-klotho",
    "KL": "Tur 16 — α-klotho",
    "LCN2": "Tur 17 — lipokalin-2",
    "SOST": "Tur 17 — sklerostin",
    "GFRAL": "Tur 16 — GDF15 reseptörü",
    "ADRB3": "H33 — β3-adrenerjik reseptör",
    "LOX": "H33 — lizil oksidaz (ECM çapraz bağ)",
    "SLC2A5": "H03 — GLUT5 (fruktoz taşıyıcı)",
    "AVPR2": "Tur 10 — vazopressin V2 reseptörü",
    "NAMPT": "H34 — NAD+ kurtarma yolu",
}

# ---- 2. Open Food Facts: incelenecek katkı maddeleri ----
KATKILAR = {
    "en:e330": "sitrik asit", "en:e322": "lesitin", "en:e412": "guar gam",
    "en:e415": "ksantan gam", "en:e466": "CMC (karboksimetil selüloz)",
    "en:e433": "polisorbat 80", "en:e471": "mono/digliseritler",
    "en:e621": "MSG", "en:e951": "aspartam", "en:e955": "sukraloz",
    "en:e950": "asesülfam-K", "en:e960": "steviol glikozitleri",
    "en:e420": "sorbitol", "en:e968": "eritritol",
    "en:e250": "sodyum nitrit", "en:e211": "sodyum benzoat",
    "en:e202": "potasyum sorbat", "en:e102": "tartrazin",
    "en:e171": "titanyum dioksit", "en:e500": "sodyum bikarbonat",
}
ULKELER = ["united-states", "france", "germany", "united-kingdom", "spain", "turkey"]


def indir(url: str, ad: str, timeout: int = 600) -> bytes | None:
    for k in range(3):
        try:
            r = requests.get(url, headers=UA, timeout=timeout)
            if r.status_code == 200 and len(r.content) > 400:
                print(f"    ✓ {ad}: {len(r.content):,} bayt")
                return r.content
            print(f"    · {ad}: HTTP {r.status_code} (deneme {k + 1})")
            time.sleep(3 * (k + 1))
        except Exception as e:
            print(f"    · {ad}: {type(e).__name__} (deneme {k + 1})")
            time.sleep(3 * (k + 1))
    print(f"    ✗ {ad}: alınamadı")
    return None


# --------------------------------------------------------------------------- #
def fdc():
    print("\n[1] USDA FoodData Central")
    kaynaklar = {
        "fdc_sr_legacy": "https://fdc.nal.usda.gov/fdc-datasets/FoodData_Central_sr_legacy_food_csv_2018-04.zip",
        "fdc_foundation": "https://fdc.nal.usda.gov/fdc-datasets/FoodData_Central_foundation_food_csv_2024-10-31.zip",
    }
    for ad, url in kaynaklar.items():
        ham = indir(url, ad)
        if ham is None:
            continue
        try:
            with zipfile.ZipFile(io.BytesIO(ham)) as z:
                icler = [n for n in z.namelist() if n.lower().endswith(".csv")]
                print(f"      zip içi {len(icler)} csv: {[n.rsplit('/', 1)[-1] for n in icler][:8]}")
                for n in icler:
                    taban = n.rsplit("/", 1)[-1].rsplit(".", 1)[0]
                    if taban not in ("food", "nutrient", "food_nutrient", "food_category",
                                     "branded_food", "foundation_food", "sr_legacy_food"):
                        continue
                    with z.open(n) as fh:  # hygiene: allow binary zip member stream, not text
                        df = pd.read_csv(fh, low_memory=False)
                    df.to_parquet(DIS2 / f"{ad}__{taban}.parquet", index=False)
                    print(f"      -> {ad}__{taban}.parquet  {df.shape[0]:,} × {df.shape[1]}")
        except Exception as e:
            print(f"      ✗ zip: {str(e)[:70]}")


# --------------------------------------------------------------------------- #
def off():
    print("\n[2] Open Food Facts — katkı maddesi × ülke ürün sayısı")
    print("    ⚠ Bu bir TÜKETİM ölçüsü değil, ürün ÇEŞİTLİLİĞİ ölçüsüdür.")
    temel = "https://world.openfoodfacts.org/api/v2/search"
    satir = []
    for kod, tr in KATKILAR.items():
        for ulke in ULKELER:
            url = f"{temel}?additives_tags={kod}&countries_tags_en={ulke}&fields=code&page_size=1"
            n = None
            for k in range(3):
                try:
                    r = requests.get(url, headers=UA, timeout=90)
                    if r.status_code == 200:
                        n = r.json().get("count")
                        break
                    time.sleep(2 * (k + 1))
                except Exception:
                    time.sleep(2 * (k + 1))
            satir.append({"katki_kodu": kod, "katki_adi": tr, "ulke": ulke, "urun_sayisi": n})
            time.sleep(0.6)                       # OFF'a karşı kibar ol
        toplam = [s["urun_sayisi"] for s in satir if s["katki_kodu"] == kod]
        print(f"    {kod:10s} {tr:26s} {toplam}")
    df = pd.DataFrame(satir)
    df.to_parquet(DIS2 / "off_katki_ulke.parquet", index=False)
    print(f"    -> off_katki_ulke.parquet  {df.shape[0]} satır")

    # Ayrıca: toplam ürün sayısı (payda)
    payda = []
    for ulke in ULKELER:
        try:
            r = requests.get(f"{temel}?countries_tags_en={ulke}&fields=code&page_size=1",
                             headers=UA, timeout=90)
            payda.append({"ulke": ulke, "toplam_urun": r.json().get("count") if r.status_code == 200 else None})
        except Exception:
            payda.append({"ulke": ulke, "toplam_urun": None})
        time.sleep(0.6)
    pd.DataFrame(payda).to_parquet(DIS2 / "off_ulke_payda.parquet", index=False)
    print(f"    -> off_ulke_payda.parquet  {payda}")


# --------------------------------------------------------------------------- #
def gtex():
    print("\n[3] GTEx — doku başına medyan gen ifadesi")
    kimlik = {}
    for gen in GENLER:
        try:
            r = requests.get(f"https://gtexportal.org/api/v2/reference/gene?geneId={gen}",
                             headers=UA, timeout=90)
            d = r.json().get("data", []) if r.status_code == 200 else []
            tam = [x for x in d if x.get("geneSymbol", "").upper() == gen]
            if tam:
                kimlik[gen] = tam[0]["gencodeId"]
        # hygiene: allow optional file: a missing cycle is expected
        except Exception:
            pass
        time.sleep(0.3)
    print(f"    çözümlenen gen: {len(kimlik)}/{len(GENLER)}")

    satir = []
    for gen, gid in kimlik.items():
        try:
            r = requests.get("https://gtexportal.org/api/v2/expression/medianGeneExpression",
                             params={"gencodeId": gid, "itemsPerPage": 100},
                             headers=UA, timeout=120)
            for x in (r.json().get("data", []) if r.status_code == 200 else []):
                satir.append({"gen": gen, "aciklama": GENLER[gen],
                              "doku": x.get("tissueSiteDetailId"),
                              "medyan_tpm": x.get("median")})
        except Exception as e:
            print(f"    · {gen}: {str(e)[:50]}")
        time.sleep(0.4)
    if satir:
        df = pd.DataFrame(satir)
        df.to_parquet(DIS2 / "gtex_ifade.parquet", index=False)
        print(f"    -> gtex_ifade.parquet  {df.shape[0]:,} satır, {df.gen.nunique()} gen")
        yag = df[df.doku.astype(str).str.contains("Adipose", na=False)]
        if len(yag):
            print("\n    Adipoz dokuda medyan TPM:")
            for _, r_ in yag.sort_values("medyan_tpm", ascending=False).head(14).iterrows():
                print(f"      {r_.gen:9s} {str(r_.doku):28s} {r_.medyan_tpm:9.2f}")


# --------------------------------------------------------------------------- #
def who_eurostat_oecd():
    print("\n[4-6] WHO GHO gösterge listesi · Eurostat · OECD")
    ham = indir("https://ghoapi.azureedge.net/api/Indicator", "WHO gösterge listesi")
    if ham:
        d = pd.json_normalize(pd.read_json(io.BytesIO(ham))["value"])
        d.to_parquet(DIS2 / "who_gosterge_listesi.parquet", index=False)
        print(f"      -> {len(d):,} gösterge")
        anahtar = d[d.IndicatorName.astype(str).str.contains(
            "obes|BMI|body mass|diabet|overweight|physical activ", case=False, na=False)]
        print(f"      obezite/BMI/diyabet ile ilgili: {len(anahtar)}")
        anahtar.to_csv(nh.CIKTI / "who_ilgili_gostergeler.csv", index=False, encoding="utf-8")

    ham = indir("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/hlth_ehis_bm1e?format=JSON&lang=EN",
                "Eurostat EHIS BMI")
    if ham:
        (DIS2 / "eurostat_bmi.json").write_bytes(ham)
        print("      -> eurostat_bmi.json")

    ham = indir("https://sdmx.oecd.org/public/rest/data/OECD.ELS.HD,DSD_HEALTH_LVNG@DF_HEALTH_LVNG_BW,/all?format=csvfile",
                "OECD vücut ağırlığı")
    if ham:
        try:
            d = pd.read_csv(io.BytesIO(ham), low_memory=False)
            d.to_parquet(DIS2 / "oecd_vucut_agirligi.parquet", index=False)
            print(f"      -> oecd_vucut_agirligi.parquet  {d.shape[0]:,} × {d.shape[1]}")
        except Exception as e:
            print(f"      ✗ OECD csv: {str(e)[:60]}")


def main():
    print("=" * 78); print("DIŞ KAYNAKLAR — 2. TUR"); print("=" * 78)
    fdc(); gtex(); who_eurostat_oecd(); off()
    print("\n" + "=" * 78); print("ÜRETİLEN"); print("=" * 78)
    for p in sorted(DIS2.glob("*")):
        try:
            d = pd.read_parquet(p)
            print(f"  {p.name:42s} {d.shape[0]:>9,} × {d.shape[1]}")
        except Exception:
            print(f"  {p.name:42s} (parquet değil)")


if __name__ == "__main__":
    main()
