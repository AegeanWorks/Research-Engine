# S01.4 — 70+ AYRIŞIMI + YAŞ-STANDARDİZASYON DUYARLILIĞI (NHANES, T314)
#
# BİRİNCİL SONLANIM (önceden belirlenmiş, veriye dokunulmadan yazıldı):
#   (a) 70-74 vs 75+ ayrışmış kilo/BMI eğimleri (T309'un 70+-toplulaştırma varsayımı testi);
#   (b) yaş-standardize (2000-Census) hücre-eğimleri ve ham-sıralamayla uyumu.
#
# ÖNCEDEN YAZILMIŞ YORUM KURALI:
#   70-74 ile 75+ AYNI yön/büyüklükteyse → toplulaştırma masumdur (Ö1 tutar);
#   standardize-sıralama ham-sıralamayla aynıysa → gradyan standardizasyon-dayanıklıdır (Ö2 tutar);
#   Aksi hâlde ilgili Ö çöker, S01.4 ölçüm-şerhine düşer (falsifikatör).
# DURDURMA KURALI: tek koşum; etki çıkana kadar tekrar YOK.
#
# Çıktılar (Kural 11):
#   07_ANALIZ/cikti/s01_4_yas_duyarlilik.csv       (dongu × hucre + std + SE)
#   07_ANALIZ/cikti/s01_4_duyarlilik_sonuclar.csv  (segment + duyarlilik metrikleri)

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
UA = {"User-Agent": "Mozilla/5.0 (obezite-mekanizma-projesi T314 S01.4)"}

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
# 2000 Census dagilimi (70+ ayrisimli; kalan bantlar T309 ile ayni)
YAS_AGIRLIK = {(20, 29): 0.192, (30, 39): 0.198, (40, 49): 0.217,
               (50, 59): 0.157, (60, 69): 0.109, (70, 74): 0.055, (75, 120): 0.072}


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
    se = float(np.sqrt(varyany) / np.sum(w)) if False else float(np.sqrt(varyans) / np.sum(w))
    return ort, se, int(len(d))


def main():
    manifest = pd.read_csv(MANIFEST_CSV, encoding="utf-8")
    seqn = "seqn"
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
        birlesik = pd.merge(
            demo[[seqn, wt_col, "sdmvpsu", "sdmvstra", "ridageyr", "riagendr"]],
            bmx[[seqn, "bmxbmi", "bmxwt"]],
            on=seqn, how="inner",
        )
        birlesik = birlesik[(birlesik["ridageyr"] >= 20) & (birlesik[wt_col] > 0)].copy()
        birlesik["kilo"] = pd.to_numeric(birlesik["bmxwt"], errors="coerce")
        birlesik["bmi"] = pd.to_numeric(birlesik["bmxbmi"], errors="coerce")
        birlesik = birlesik[birlesik["kilo"].notna() & birlesik["bmi"].notna()]
        # Yas-standardize ortalama (70+ ayrisimli)
        for ad, wdict in [("std2000", YAS_AGIRLIK)]:
            p, v = 0.0, 0.0
            for (alt, ust), w0 in wdict.items():
                g = birlesik[(birlesik["ridageyr"] >= alt) & (birlesik["ridageyr"] <= ust)]
                if len(g) < 30:
                    continue
                o, se, _ = agirlikli_ortalama(g, "kilo", wt_col, "sdmvstra", "sdmvpsu")
                p += w0 * o
                v += (w0 ** 2) * (se ** 2)
                o2, se2, n2 = agirlikli_ortalama(g, "bmi", wt_col, "sdmvstra", "sdmvpsu")
                satirlar.append({"dongu": etiket, "grup": f"STD-{alt}-{ust}", "n": int(n2),
                                 "kilo": round(o, 2), "kilo_se": round(se, 3),
                                 "bmi": round(o2, 2), "bmi_se": round(se2, 3)})
            satirlar.append({"dongu": etiket, "grup": f"STD-TOPLAM-{ad}", "n": int(birlesik[birlesik["ridageyr"] >= 20].shape[0]),
                             "kilo": round(p, 2), "kilo_se": round(float(np.sqrt(v)), 3), "bmi": float("nan"), "bmi_se": float("nan")})
        # Ham cinsiyet (karsilastirma çapasi: T309 degerleriyle ayni olmali)
        for cins, et in [(1, "E"), (2, "K")]:
            g = birlesik[birlesik["riagendr"] == cins]
            o, se, n = agirlikli_ortalama(g, "kilo", wt_col, "sdmvstra", "sdmvpsu")
            satirlar.append({"dongu": etiket, "grup": et, "n": int(n),
                             "kilo": round(o, 2), "kilo_se": round(se, 3), "bmi": float("nan"), "bmi_se": float("nan")})
    df = pd.DataFrame(satirlar)
    print(df[df["dongu"] == "2021-2023"].to_string(index=False))
    yillar = sorted(df["dongu"].unique().tolist())
    ymap = {e: float(e.split("-")[0]) for e in yillar}
    oz = []
    for grup, g in df.groupby("grup"):
        if not grup.startswith("STD-") and "-" not in grup.replace("STD-", ""):
            pass
        gg = g.sort_values("dongu")
        x = np.array([ymap[e] for e in gg["dongu"]], float)
        xc = x - x.mean()
        y = gg["kilo"].to_numpy(float)
        mask = ~np.isnan(y)
        if mask.sum() < 3:
            continue
        egim, _ = np.polyfit(xc[mask], y[mask], 1)
        yh = egim * xc[mask] + y[mask].mean()
        n = int(mask.sum())
        se = float(np.sqrt(np.sum((y[mask] - yh) ** 2) / max(n - 2, 1) / np.sum(xc[mask] ** 2))) if n > 2 else float("nan")
        oz.append({"grup": grup, "egim": round(float(egim), 4), "se": se,
                   "delta": round(float(y[mask][-1] - y[mask][0]), 2), "n_dongu": n})
    oz = pd.DataFrame(oz).sort_values("egim", ascending=False)
    print(oz.to_string(index=False))
    ham_yol = CIKTI_DIR / "s01_4_yas_duyarlilik.csv"
    son_yol = CIKTI_DIR / "s01_4_duyarlilik_sonuclar.csv"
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
