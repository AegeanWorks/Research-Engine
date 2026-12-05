# S01.2 — YAŞ-STANDARDİZE + TABAKALI KUYRUK TRENDİ (NHANES, T313)
#
# BİRİNCİL SONLANIM (önceden belirlenmiş, veriye dokunulmadan yazıldı):
#   (a) 2000-Census doğrudan-standardize şiddetli-% trend eğimi (≠0 testi);
#   (b) SES (PIR: <1.3 / 1.3-3.5 / >3.5) × ırk-katmanlı şiddetli-% eğimleri.
#
# ÖNCEDEN YAZILMIŞ YORUM KURALI:
#   Standardize eğim > 0 ve GA sıfırı dışlıyorsa → T305-deseni kompozisyonel-DEĞİL (Ö1);
#   tüm tabakalar anlamlı-pozitifse → yaygın-sürüş (Ö2'nin ikinci kolu);
#   tek-tabaka domine ediyorsa → sürükleyici güncellenir.
# DURDURMA KURALI: tek koşum; etki çıkana kadar tekrar YOK.
#
# Çıktılar (Kural 11):
#   07_ANALIZ/cikti/s01_2_standardize_trend.csv  (dongu × standardize + tabaka-egimler)
#   07_ANALIZ/cikti/s01_2_standardize_sonuclar.csv (birincil + duyarlilik)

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
UA = {"User-Agent": "Mozilla/5.0 (obezite-mekanizma-projesi T313 S01.2)"}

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
# 2000 Census 20+ yas dagilimi agirliklari (10-yillik bant, toplam=1; duyarlilik: 2010 Census ile tekrar)
STD2000 = {(20, 29): 0.192, (30, 39): 0.198, (40, 49): 0.217, (50, 59): 0.157, (60, 69): 0.109, (70, 120): 0.127}
STD2010 = {(20, 29): 0.183, (30, 39): 0.178, (40, 49): 0.186, (50, 59): 0.190, (60, 69): 0.141, (70, 120): 0.122}
PIR_KAT = [(0.0, 1.3, "dusuk"), (1.3, 3.5, "orta"), (3.5, 99.0, "yuksek")]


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


def agirlikli_oran(df, gosterge, agirlik, tabaka, psu):
    d = df.dropna(subset=[gosterge, agirlik]).copy()
    w = d[agirlik].to_numpy(float)
    y = d[gosterge].to_numpy(float)
    p = float(np.sum(w * y) / np.sum(w))
    d = d.assign(_e=(y - p) * w)
    varyans = 0.0
    for _, g in d.groupby(tabaka):
        z_h = np.array([gg["_e"].sum() for _, gg in g.groupby(psu)])
        n_h = len(z_h)
        if n_h > 1:
            varyans += n_h / (n_h - 1) * float(np.sum((z_h - z_h.mean()) ** 2))
    se = float(np.sqrt(varyans) / np.sum(w))
    return p, se, int(len(d))


def main():
    manifest = pd.read_csv(MANIFEST_CSV, encoding="utf-8")
    seqn = "seqn"
    ham = []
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
            demo[[seqn, wt_col, "sdmvpsu", "sdmvstra", "ridageyr", "riagendr", "ridreth1", "indfmpir"]],
            bmx[[seqn, "bmxbmi"]],
            on=seqn, how="inner",
        )
        birlesik = birlesik[(birlesik["ridageyr"] >= 20) & (birlesik[wt_col] > 0)].copy()
        birlesik["siddetli"] = (birlesik["bmxbmi"] >= 40).astype(float)
        # Yas-standardize (2000 + duyarlilik 2010)
        for ad, std in [("std2000", STD2000), ("std2010", STD2010)]:
            p_std, v_std = 0.0, 0.0
            for (alt, ust), w0 in std.items():
                g = birlesik[(birlesik["ridageyr"] >= alt) & (birlesik["ridageyr"] <= ust)]
                if len(g) < 30:
                    continue
                p, se, _ = agirlikli_oran(g, "siddetli", wt_col, "sdmvstra", "sdmvpsu")
                p_std += w0 * p
                v_std += (w0 ** 2) * (se ** 2)
            ham.append({"dongu": etiket, "grup": ad, "n": len(birlesik),
                        "siddetli_pct": round(p_std * 100, 2), "siddetli_se": round(float(np.sqrt(v_std)) * 100, 3)})
        # PIR tabakalari (irk x PIR: ana etki PIR; irk-ayrimi ikincil)
        for alt, ust, pad in PIR_KAT:
            g = birlesik[(birlesik["indfmpir"] >= alt) & (birlesik["indfmpir"] < ust)]
            if len(g) < 100:
                continue
            p, se, n = agirlikli_oran(g, "siddetli", wt_col, "sdmvstra", "sdmvpsu")
            ham.append({"dongu": etiket, "grup": f"PIR-{pad}", "n": int(n),
                        "siddetli_pct": round(p * 100, 2), "siddetli_se": round(se * 100, 3)})
        for cins, cn in [(1, "E"), (2, "K")]:
            g = birlesik[birlesik["riagendr"] == cins]
            if len(g) < 100:
                continue
            p, se, n = agirlikli_oran(g, "siddetli", wt_col, "sdmvstra", "sdmvpsu")
            ham.append({"dongu": etiket, "grup": cn, "n": int(n),
                        "siddetli_pct": round(p * 100, 2), "siddetli_se": round(se * 100, 3)})
    df = pd.DataFrame(ham)
    print(df.groupby("dongu").size().to_string())
    yillar = sorted(df["dongu"].unique().tolist())
    ymap = {e: float(e.split("-")[0]) for e in yillar}
    oz = []
    for grup, g in df.groupby("grup"):
        g = g.sort_values("dongu")
        x = np.array([ymap[e] for e in g["dongu"]], float)
        xc = x - x.mean()
        y = g["siddetli_pct"].to_numpy(float)
        egim, _ = np.polyfit(xc, y, 1)
        yh = egim * xc + y.mean()
        n = len(x)
        se = float(np.sqrt(np.sum((y - yh) ** 2) / (n - 2) / np.sum(xc ** 2))) if n > 2 else float("nan")
        oz.append({"grup": grup, "egim": round(float(egim), 4), "se": round(se, 4) if se == se else None,
                   "delta": round(float(y[-1] - y[0]), 2), "n_dongu": n})
    oz = pd.DataFrame(oz).sort_values("egim", ascending=False)
    print(oz.to_string(index=False))
    print("ARALIK (tabakalar arasi, PIR+E+K dahil):")
    cek = oz[~oz["grup"].str.startswith("std")]["egim"]
    print(f"max-min={float(cek.max()-cek.min()):.4f}")
    ham_yol = CIKTI_DIR / "s01_2_standardize_trend.csv"
    son_yol = CIKTI_DIR / "s01_2_standardize_sonuclar.csv"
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
