# S01.2 — ŞİDDETLİ-OBEZİTE KUYRUK TRENDİ (NHANES MİKROVERİ, T305)
#
# BİRİNCİL SONLANIM (önceden belirlenmiş, veriye dokunulmadan yazıldı):
#   NHANES 1999-2000 → 2021-2023 döngülerinde muayene-ağırlıklı
#   şiddetli-obezite (BMI>=40) % + obezite (BMI>=30) % zaman serisi;
#   birincil test = şiddetli-% lineer trend eğimi (1999→2023).
#
# ÖNCEDEN YAZILMIŞ YORUM KURALI:
#   eğim > 0 ve %95 GA 0'ı dışlıyorsa → kuyruk-büyümesi doğrulandı (Ö1);
#   1999-2006 vs 2007-2023 eğim-karşılaştırması kırılma yoksa → ayrışma sürüyor (Ö2).
#   Aksi hâlde → falsifikatör ateşlenir (S01.2 negatif-kapanır).
#
# SINIRLAMALAR:
#   Ham (kaba) prevalans — yaş-standardizasyonu YOK (ikincil analiz borcu).
#   Yanıt-oranı çöküşü + GLP-1-kontaminasyonu ayarlanmadı (K5 adversarial çerçevede).
#   Taylor-SE yalnızca nokta-tahmin belirsizliği içindir; tasarım-detayı sınırlıdır.
# DURDURMA KURALI: tek koşum; etki çıkana kadar tekrar YOK.
#
# Çıktılar (Kural 11: başlık sonucu CSV'ye de yazılır):
#   07_ANALIZ/cikti/s01_2_siddetli_trend.csv   (döngü × agirlikli-yuzdeler + SE + n)
#   07_ANALIZ/cikti/s01_2_sonuclar.csv         (birincil + segment metrikleri)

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

UA = {"User-Agent": "Mozilla/5.0 (obezite-mekanizma-projesi T305 S01.2)"}
MANIFEST_CSV = KOK / "cikti" / "yerel_ayna_manifest.csv"
# URL KAYNAĞI: repo-içi yerel_ayna_manifest.csv (2026-09-21 indirme-günlüğüyle
# doğrulanmış desen: https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/<yil>/DataFiles/<DOSYA>.xpt).
# Betik URL uydurmaz; manifestoda yoksa DURUR (exit 2). 2017-Mart2020 P_ döngüsü
# 2017-2018 ile örtüştüğü + ağırlık-birleştirme karmaşası için DIŞARIDA (tasarım notu).

import hashlib

# (etiket, manifest-yillar, demo-dosya, bmx-dosya, agirlik-sutunu)
DONGULER = [
    ("1999-2000", "1999-2000", "DEMO", "BMX", "WTMEC2YR"),
    ("2001-2002", "2001-2002", "DEMO_B", "BMX_B", "WTMEC2YR"),
    ("2003-2004", "2003-2004", "DEMO_C", "BMX_C", "WTMEC2YR"),
    ("2005-2006", "2005-2006", "DEMO_D", "BMX_D", "WTMEC2YR"),
    ("2007-2008", "2007-2008", "DEMO_E", "BMX_E", "WTMEC2YR"),
    ("2009-2010", "2009-2010", "DEMO_F", "BMX_F", "WTMEC2YR"),
    ("2011-2012", "2011-2012", "DEMO_G", "BMX_G", "WTMEC2YR"),
    ("2013-2014", "2013-2014", "DEMO_H", "BMX_H", "WTMEC2YR"),
    ("2015-2016", "2015-2016", "DEMO_I", "BMX_I", "WTMEC2YR"),
    ("2017-2018", "2017-2018", "DEMO_J", "BMX_J", "WTMEC2YR"),
    ("2021-2023", "2021-2023", "DEMO_L", "BMX_L", "WTMEC2YR"),
]


def manifest_satiri(manifest, yillar, dosya):
    satir = manifest[(manifest["yillar"] == yillar) & (manifest["dosya_adi"] == dosya)]
    if satir.empty:
        raise ValueError(f"Manifestoda yok: {yillar}/{dosya} — URL uydurulamaz")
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
    # Taylor-lineerizasyonu ile SE (tabaka-PSU tasarımı)
    d = d.assign(_e=(y - p) * w)
    varyans = 0.0
    for _, g in d.groupby(tabaka):
        z_h = []
        for _, gg in g.groupby(psu):
            z_h.append(gg["_e"].sum())
        z_h = np.array(z_h)
        n_h = len(z_h)
        if n_h > 1:
            varyans += n_h / (n_h - 1) * float(np.sum((z_h - z_h.mean()) ** 2))
    se = float(np.sqrt(varyans) / np.sum(w))
    return p, se, int(len(d))


def main():
    manifest = pd.read_csv(MANIFEST_CSV, encoding="utf-8")
    satirlar = []
    for etiket, yillar, demo_f, bmx_f, wt in DONGULER:
        m_demo = manifest_satiri(manifest, yillar, demo_f)
        m_bmx = manifest_satiri(manifest, yillar, bmx_f)
        demo = pd.read_sas(io.BytesIO(indir_dogrula(
            m_demo["xpt_url"], m_demo["boyut"], m_demo["sha256"])), format="xport")
        bmx = pd.read_sas(io.BytesIO(indir_dogrula(
            m_bmx["xpt_url"], m_bmx["boyut"], m_bmx["sha256"])), format="xport")
        demo.columns = [c.strip().lower() for c in demo.columns]
        bmx.columns = [c.strip().lower() for c in bmx.columns]
        wt_col = wt.lower() if wt.lower() in demo.columns else None
        if wt_col is None:
            # 1999-2002 4-yıllık ağırlık yedeği
            aday = [c for c in demo.columns if "wtmec" in c and "yr" in c]
            if not aday:
                raise ValueError(f"{etiket}: MEC ağırlığı yok")
            wt_col = aday[0]
        seqn = "seqn"
        birlesik = pd.merge(
            demo[[seqn, wt_col, "sdmvpsu", "sdmvstra", "ridageyr"]],
            bmx[[seqn, "bmxbmi"]],
            on=seqn, how="inner",
        )
        # Yetişkin 20+ (db508/NCHS yayınlarıyla aynı evren; çocuklarda BMI≥40
        # kesimi tanı-dışıdır, ham karışıma alınamaz)
        birlesik = birlesik[birlesik["ridageyr"] >= 20].copy()
        birlesik = birlesik[birlesik["bmxbmi"].notna() & (birlesik[wt_col] > 0)].copy()
        birlesik["obez"] = (birlesik["bmxbmi"] >= 30).astype(float)
        birlesik["siddetli"] = (birlesik["bmxbmi"] >= 40).astype(float)
        p_ob, se_ob, n = agirlikli_oran(birlesik, "obez", wt_col, "sdmvstra", "sdmvpsu")
        p_sv, se_sv, _ = agirlikli_oran(birlesik, "siddetli", wt_col, "sdmvstra", "sdmvpsu")
        satirlar.append({
            "dongu": etiket, "n_muayene": n,
            "obezite_pct": round(p_ob * 100, 2), "obezite_se": round(se_ob * 100, 3),
            "siddetli_pct": round(p_sv * 100, 2), "siddetli_se": round(se_sv * 100, 3),
        })
        print(f"{etiket}: n={n} obezite=%{p_ob*100:.2f} (SE {se_ob*100:.3f}) siddetli=%{p_sv*100:.2f} (SE {se_sv*100:.3f}) [{wt_col}]")
    df = pd.DataFrame(satirlar)
    # Birincil test: şiddetli-% lineer trend (döngü-ortası yıla karşı)
    yillar = np.array([float(s.split("-")[0]) + (0.5 if len(s.split("-")) == 2 and len(s.split("-")[1]) == 4 else 1.0) for s in df["dongu"]])
    x = yillar - yillar.mean()
    y = df["siddetli_pct"].to_numpy(float)
    egim, kesim = np.polyfit(x, y, 1)
    yhat = egim * x + kesim
    n = len(x)
    se_egim = float(np.sqrt(np.sum((y - yhat) ** 2) / (n - 2) / np.sum(x ** 2)))
    # Segment: ilk 4 döngü (1999-2006) vs geri kalan
    def seg_eğim(mask):
        xx, yy = x[mask], y[mask]
        e, _ = np.polyfit(xx, yy, 1)
        return float(e)
    erken = seg_eğim(np.arange(n) < 4)
    gec = seg_eğim(np.arange(n) >= 4)
    print(f"BIRINCIL siddetli-egim={egim:.4f} %puan/yil SE={se_egim:.4f} GA95=[{egim-1.96*se_egim:.4f},{egim+1.96*se_egim:.4f}]")
    print(f"SEGMENT erken(99-06)={erken:.4f} gec(07-23)={gec:.4f}")
    ham_yol = CIKTI_DIR / "s01_2_siddetli_trend.csv"
    son_yol = CIKTI_DIR / "s01_2_sonuclar.csv"
    with open(ham_yol, "w", newline="", encoding="utf-8") as f:
        df.to_csv(f, index=False)
        f.flush()
        os.fsync(f.fileno())
    sonuclar = pd.DataFrame({
        "metric": ["n_dongu", "siddetli_egim_ppuan_yil", "egim_se", "egim_ga95_alt",
                   "egim_ga95_ust", "segment_erken_egim", "segment_gec_egim"],
        "value": [n, egim, se_egim, egim - 1.96 * se_egim, egim + 1.96 * se_egim, erken, gec],
    })
    with open(son_yol, "w", newline="", encoding="utf-8") as f:
        sonuclar.to_csv(f, index=False)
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
