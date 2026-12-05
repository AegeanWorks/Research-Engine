# S01.1 — CİNSİYET-AYRIŞMALI PLATO ZAMANLAMASI (NHANES MİKROVERİ, T308)
#
# BİRİNCİL SONLANIM (önceden belirlenmiş, veriye dokunulmadan yazıldı):
#   NHANES 1999-2000 → 2021-2023 döngülerinde 20+ örneklemde
#   cinsiyet-katmanlı ağırlıklı ortalama kilo/BMI + ırk×cinsiyet-hücre
#   ortalamaları; birincil test = erkek-genel eğim ≈ 0 (plato) vs kadın-genel > 0.
#
# ÖNCEDEN YAZILMIŞ YORUM KURALI:
#   Erkek-genel NS + kadın-genel anlamlı-pozitif → ayrışma doğrulandı (Ö1);
#   ırk×cinsiyet-hücrelerinde plato-yeri farklıysa → sürükleyici-alt-grup tanımlanır;
#   İki cinsiyet de anlamlı-sürüyorsa → S01.1 negatif-kapanır (falsifikatör).
# DURDURMA KURALI: tek koşum; etki çıkana kadar tekrar YOK.
#
# Çıktılar (Kural 11):
#   07_ANALIZ/cikti/s01_1_cinsiyet_trend.csv   (dongu × cinsiyet + irk-hucre ortalamalar + SE + n)
#   07_ANALIZ/cikti/s01_1_sonuclar.csv        (birincil + hucre-egim metrileri)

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
UA = {"User-Agent": "Mozilla/5.0 (obezite-mekanizma-projesi T309 S01.1)"}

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
IRK_ADI = {1: "Meksika", 2: "Diger-Hispanik", 3: "Beyaz", 4: "Siyah", 5: "Diger"}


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
    seqn = "seqn"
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
            demo[[seqn, wt_col, "sdmvpsu", "sdmvstra", "ridageyr", "riagendr", "ridreth1"]],
            bmx[[seqn, "bmxbmi", "bmxwt"]],
            on=seqn, how="inner",
        )
        birlesik = birlesik[(birlesik["ridageyr"] >= 20) & (birlesik[wt_col] > 0)].copy()
        birlesik = birlesik[birlesik["bmxbmi"].notna() & birlesik["bmxwt"].notna()]
        # Cinsiyet-genel
        for cins, et in [(1, "E"), (2, "K")]:
            g = birlesik[birlesik["riagendr"] == cins]
            o_k, se_k, n = agirlikli_ortalama(g, "bmxwt", wt_col, "sdmvstra", "sdmvpsu")
            o_b, se_b, _ = agirlikli_ortalama(g, "bmxbmi", wt_col, "sdmvstra", "sdmvpsu")
            satirlar.append({"dongu": etiket, "grup": et, "n": n,
                             "kilo": round(o_k, 2), "kilo_se": round(se_k, 3),
                             "bmi": round(o_b, 2), "bmi_se": round(se_b, 3)})
        # Irk×cinsiyet (n>=50 hücresi)
        for cins, et in [(1, "E"), (2, "K")]:
            for irk, ad in IRK_ADI.items():
                g = birlesik[(birlesik["riagendr"] == cins) & (birlesik["ridreth1"] == irk)]
                if len(g) < 50:
                    continue
                o_k, se_k, n = agirlikli_ortalama(g, "bmxwt", wt_col, "sdmvstra", "sdmvpsu")
                o_b, se_b, _ = agirlikli_ortalama(g, "bmxbmi", wt_col, "sdmvstra", "sdmvpsu")
                satirlar.append({"dongu": etiket, "grup": f"{et}-{ad}", "n": n,
                                 "kilo": round(o_k, 2), "kilo_se": round(se_k, 3),
                                 "bmi": round(o_b, 2), "bmi_se": round(se_b, 3)})
        print(f"{etiket}: E-genel n={(birlesik['riagendr']==1).sum()} K-genel n={(birlesik['riagendr']==2).sum()}")
    df = pd.DataFrame(satirlar)
    # Birincil: cinsiyet-genel eğimler (kilo)
    yillar = sorted(df["dongu"].unique().tolist())
    ymap = {e: float(e.split("-")[0]) for e in yillar}
    ozet = []
    for grup in sorted(df["grup"].unique().tolist()):
        g = df[df["grup"] == grup].sort_values("dongu")
        if len(g) < 8:
            continue
        x = np.array([ymap[e] for e in g["dongu"]], float)
        xc = x - x.mean()
        for kol in ["kilo", "bmi"]:
            y = g[kol].to_numpy(float)
            egim, _ = np.polyfit(xc, y, 1)
            yh = egim * xc + y.mean()
            n = len(x)
            se = float(np.sqrt(np.sum((y - yh) ** 2) / (n - 2) / np.sum(xc ** 2))) if n > 2 else float("nan")
            ozet.append({"grup": grup, "olcu": kol, "egim": round(float(egim), 4),
                         "se": round(se, 4) if se == se else None,
                         "delta": round(float(y[-1] - y[0]), 2)})
    oz = pd.DataFrame(ozet)
    print("EN-DIK 5 (kilo):")
    print(oz[oz["olcu"] == "kilo"].sort_values("egim", ascending=False).head(5).to_string(index=False))
    print("EN-DUZ 3 (kilo):")
    print(oz[oz["olcu"] == "kilo"].sort_values("egim").head(3).to_string(index=False))
    # Segment: 1999-2006 vs 2007-2023 (P1'in 2005-06 kirilma-iddiasi testi; E/K-genel + P1 hucreleri)
    ham = pd.DataFrame(satirlar)
    ymap2 = {e: float(e.split("-")[0]) for e in yillar}
    for grup in ["E", "K", "E-Siyah", "K-Meksika"]:
        g = ham[(ham["grup"] == grup)].sort_values("dongu")
        x = np.array([ymap2[e] for e in g["dongu"]], float)
        for ad, mask in [("erken", x <= 2006.5), ("gec", x > 2006.5)]:
            xx, yy = x[mask] - x[mask].mean(), g["kilo"].to_numpy(float)[mask]
            e, _ = np.polyfit(xx, yy, 1)
            print(f"SEGMENT {grup} {ad}: egim={float(e):.4f} kg/yil")
    ham_yol = CIKTI_DIR / "s01_1_cinsiyet_trend.csv"
    son_yol = CIKTI_DIR / "s01_1_sonuclar.csv"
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
