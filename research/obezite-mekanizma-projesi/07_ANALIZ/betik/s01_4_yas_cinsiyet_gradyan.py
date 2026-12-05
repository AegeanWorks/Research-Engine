# S01.4 — YAŞ-CİNSİYET GRADYANI (NHANES MİKROVERİ, T306)
#
# BİRİNCİL SONLANIM (önceden belirlenmiş, veriye dokunulmadan yazıldı):
#   NHANES 1999-2000 → 2021-2023 döngülerinde 20+ örneklemde
#   10-yıllık yaş-bandı × cinsiyet hücrelerinde ağırlıklı ortalama kilo/BMI;
#   birincil test = 1999-2023 arası hücre-eğimleri sıralaması
#   (beklenti: kadın 20–29 ve erkek 60–74 en-dik).
#
# ÖNCEDEN YAZILMIŞ YORUM KURALI:
#   F20–29 ve M60–74 ilk-2'deyse → gradyan doğrulandı (Ö1);
#   hücre-eğimleri homojense (aralık < 2 SE bandı) → gradyan YOK (falsifikatör).
#   Aksi hâlde → kısmi (farklı sürükleyici-küme).
# DURDURMA KURALI: tek koşum; etki çıkana kadar tekrar YOK.
#
# Çıktılar (Kural 11):
#   07_ANALIZ/cikti/s01_4_hucre_trend.csv   (dongu × cinsiyet × yas-bandi + n + ortalamalar + SE)
#   07_ANALIZ/cikti/s01_4_sonuclar.csv      (birincil + K5-karsilastirma metrikleri)

import io
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import requests

KOK = Path(__file__).resolve().parents[1]
CIKTI_DIR = KOK / "cikti"
CIKTI_DIR.mkdir(parents=True, exist_ok=True)

MANIFEST_CSV = KOK / "cikti" / "yerel_ayna_manifest.csv"
UA = {"User-Agent": "Mozilla/5.0 (obezite-mekanizma-projesi T307 S01.4)"}

import hashlib

# (etiket, manifest-yillar, demo-dosya, bmx-dosya)
DONGULER = [
    ("1999-2000", "1999-2000", "DEMO", "BMX"),
    ("2001-2002", "2001-2002", "DEMO_B", "BMX_B"),
    ("2003-2004", "2003-2004", "DEMO_C", "BMX_C"),
    ("2005-2006", "2005-2006", "DEMO_D", "BMX_D"),
    ("2007-2008", "2007-2008", "DEMO_E", "BMX_E"),
    ("2009-2010", "2009-2010", "DEMO_F", "BMX_F"),
    ("2011-2012", "2011-2012", "DEMO_G", "BMX_G"),
    ("2013-2014", "2013-2014", "DEMO_H", "BMX_H"),
    ("2015-2016", "2015-2016", "DEMO_I", "BMX_I"),
    ("2017-2018", "2017-2018", "DEMO_J", "BMX_J"),
    ("2021-2023", "2021-2023", "DEMO_L", "BMX_L"),
]
YAS_BANTLARI = [(20, 29), (30, 39), (40, 49), (50, 59), (60, 69), (70, 120)]


def manifest_satiri(manifest, yillar, dosya):
    satir = manifest[(manifest["yillar"] == yillar) & (manifest["dosya_adi"] == dosya)]
    if satir.empty:
        raise ValueError(f"Manifestoda yok: {yillar}/{dosya}")
    return satir.iloc[0]


def indir_dogrula(url, beklenen_boyut, beklenen_sha):
    r = requests.get(url, headers=UA, timeout=120)
    r.raise_for_status()
    veri = r.content
    if abs(len(veri) - int(beklenen_boyut)) > max(1024, int(beklenen_boyut * 0.05)):
        raise ValueError(f"Boyut uyumsuz ({len(veri)} vs {beklenen_boyut}): {url}")
    ozet = hashlib.sha256(veri).hexdigest()
    if ozet != str(beklenen_sha).strip():
        raise ValueError(f"SHA256 uyumsuz ({ozet[:12]}...): {url}")
    if veri[:6] != b"HEADER":
        raise ValueError(f"XPORT imzası yok: {url}")
    return veri


def agirlikli_ortalama(df, degisken, agirlik, tabaka, psu):
    d = df.dropna(subset=[degisken, agirlik]).copy()
    w = d[agirlik].to_numpy(float)
    y = d[degisken].to_numpy(float)
    ort = float(np.sum(w * y) / np.sum(w))
    d = d.assign(_e=(y - ort) * w)
    varyans = 0.0
    for _, g in d.groupby(tabaka):
        z_h = np.array([gg["_e"].sum() for _, gg in g.groupby(psu)])
        n_h = len(z_h)
        if n_h > 1:
            varyans += n_h / (n_h - 1) * float(np.sum((z_h - z_h.mean()) ** 2))
    se = float(np.sqrt(varyans) / np.sum(w))
    return ort, se, int(len(d))


def main():
    manifest = pd.read_csv(MANIFEST_CSV, encoding="utf-8")
    satirlar = []
    for etiket, yillar, demo_f, bmx_f in DONGULER:
        m_demo = manifest_satiri(manifest, yillar, demo_f)
        m_bmx = manifest_satiri(manifest, yillar, bmx_f)
        demo = pd.read_sas(io.BytesIO(indir_dogrula(
            m_demo["xpt_url"], m_demo["boyut"], m_demo["sha256"])), format="xport")
        bmx = pd.read_sas(io.BytesIO(indir_dogrula(
            m_bmx["xpt_url"], m_bmx["boyut"], m_bmx["sha256"])), format="xport")
        demo.columns = [c.strip().lower() for c in demo.columns]
        bmx.columns = [c.strip().lower() for c in bmx.columns]
        wt_adaylar = [c for c in demo.columns if c.startswith("wtmec") and "yr" in c]
        if not wt_adaylar:
            raise ValueError(f"{etiket}: MEC ağırlığı yok")
        wt_col = wt_adaylar[0]
        seqn = "seqn"
        birlesik = pd.merge(
            demo[[seqn, wt_col, "sdmvpsu", "sdmvstra", "ridageyr", "riagendr"]],
            bmx[[seqn, "bmxbmi", "bmxwt"]],
            on=seqn, how="inner",
        )
        birlesik = birlesik[(birlesik["ridageyr"] >= 20) & (birlesik[wt_col] > 0)].copy()
        # BMXWT (tartı-kg, lb değil); yoksa bmxwt sütunu zaten merge'de var
        for cins, cins_et in [(1, "E"), (2, "K")]:
            for alt, ust in YAS_BANTLARI:
                hucre = birlesik[(birlesik["riagendr"] == cins)
                                 & (birlesik["ridageyr"] >= alt)
                                 & (birlesik["ridageyr"] <= ust)].copy()
                hucre = hucre[hucre["bmxwt"].notna() & hucre["bmxbmi"].notna()]
                if len(hucre) < 30:
                    continue
                o_kg, se_kg, n = agirlikli_ortalama(hucre, "bmxwt", wt_col, "sdmvstra", "sdmvpsu")
                o_bmi, se_bmi, _ = agirlikli_ortalama(hucre, "bmxbmi", wt_col, "sdmvstra", "sdmvpsu")
                satirlar.append({
                    "dongu": etiket, "cinsiyet": cins_et, "yas": f"{alt}-{ust}",
                    "n": n,
                    "kilo_kg": round(o_kg, 2), "kilo_se": round(se_kg, 3),
                    "bmi": round(o_bmi, 2), "bmi_se": round(se_bmi, 3),
                })
    df = pd.DataFrame(satirlar)
    print(df.groupby("dongu").size().to_string())
    # Birincil: hücre-eğimleri (kilo, 1999→2023)
    yillar = sorted(df["dongu"].unique().tolist())
    ymap = {e: float(e.split("-")[0]) for e in yillar}
    ozet = []
    for (cins, yas), g in df.groupby(["cinsiyet", "yas"]):
        g = g.sort_values("dongu")
        x = np.array([ymap[e] for e in g["dongu"]], float)
        xc = x - x.mean()
        for kol in ["kilo_kg", "bmi"]:
            y = g[kol].to_numpy(float)
            egim, _ = np.polyfit(xc, y, 1)
            ozet.append({"cinsiyet": cins, "yas": yas, "olcu": kol,
                         "egim": round(float(egim), 4),
                         "delta_ilk_son": round(float(y[-1] - y[0]), 2)})
    oz = pd.DataFrame(ozet)
    print("EN-DIK 3 (kilo):")
    print(oz[oz["olcu"] == "kilo_kg"].sort_values("egim", ascending=False).head(3).to_string(index=False))
    ham_yol = CIKTI_DIR / "s01_4_hucre_trend.csv"
    son_yol = CIKTI_DIR / "s01_4_sonuclar.csv"
    with open(ham_yol, "w", newline="", encoding="utf-8") as f:
        df.to_csv(f, index=False)
        f.flush()
        os.fsync(f.fileno())
    with open(son_yol, "w", newline="", encoding="utf-8") as f:
        oz.to_csv(f, index=False)
        f.flush()
        os.fsync(f.fileno())
    print(f"YAZILDI: {ham_yol.name}, {son_yol.name}")


if __name__ == "__main__":
    try:
        main()
    except requests.RequestException as e:
        print(f"VERİ-ERİŞİM-HATASI (tur kapanışı erişim-negatif olur): {e}")
        sys.exit(2)
    except ValueError as e:
        print(f"DOĞRULAMA-HATASI (tur kapanışı erişim-negatif olur): {e}")
        sys.exit(2)
