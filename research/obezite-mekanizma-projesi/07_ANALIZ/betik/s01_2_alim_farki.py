# S01.2 — ALIM-FARKLILAŞTIRICI SONDASI (TOPLAM-ŞEKER + TOPLAM-KCAL, NHANES, T323)
#
# KAPSAM NOTU (Stage-1'den sapma, gerekçeli): SSB-gram FNDDS-eşlemesi harici-bağımlılık
# gerektirdiğinden, ön-kayıtlı Ö1/Ö2 "toplam-ŞEKER-gramı" (dr*tsugr, dosya-içi) ile test edilir.
# Falsifikatör yapısı korunur: şeker-farkı yanlılık-tavanını aşamazsa hipotez düşer.
#
# BİRİNCİL SONLANIM (önceden belirlenmiş, veriye dokunulmadan yazıldı):
#   şiddetli-obez (%>=40) vs obez-olmayan grupta ham + MEC-ağırlıklı
#   toplam-şeker-g ve toplam-kcal farkları (yanlılık-tavanı K5/L1'den: ~%10-20).
#
# ÖNCEDEN YAZILMIŞ YORUM KURALI:
#   Şeker-farkı > yanlılık-tavanı (tavan = K5/L1'den, ÖNCEDEN sabitlenemez → duyarlılık-bantlı:
#   %10, %20, %30 eşikleri) VE işaret-pozitifse → farklılaştırıcı-aday AYAKTA;
#   fark NS/sıfır-civarıysa VEYA ters-yönlüyse → hipotez ÖLÜR (falsifikatör).
# DURDURMA KURALI: tek koşum; etki çıkana kadar tekrar YOK.
#
# Çıktılar (Kural 11):
#   07_ANALIZ/cikti/s01_2_alim_farki.csv       (dongu × grup + seker_g + kcal + SE/n)
#   07_ANALIZ/cikti/s01_2_alim_sonuclar.csv    (havuzlanmis fark + duyarlilik-bandi)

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
UA = {"User-Agent": "Mozilla/5.0 (obezite-mekanizma-projesi T323 S01.2)"}

import hashlib

# (etiket, manifest-yillar, demo-dosya, bmx-dosya, dr1tot-dosya)
DONGULER = [
    ("2003-2004", "2003-2004", "DEMO_C", "BMX_C", "DR1TOT_C"),
    ("2005-2006", "2005-2006", "DEMO_D", "BMX_D", "DR1TOT_D"),
    ("2007-2008", "2007-2008", "DEMO_E", "BMX_E", "DR1TOT_E"),
    ("2009-2010", "2009-2010", "DEMO_F", "BMX_F", "DR1TOT_F"),
    ("2011-2012", "2011-2012", "DEMO_G", "BMX_G", "DR1TOT_G"),
    ("2013-2014", "2013-2014", "DEMO_H", "BMX_H", "DR1TOT_H"),
    ("2015-2016", "2015-2016", "DEMO_I", "BMX_I", "DR1TOT_I"),
    ("2017-2018", "2017-2018", "DEMO_J", "BMX_J", "DR1TOT_J"),
    ("2021-2023", "2021-2023", "DEMO_L", "BMX_L", "DR1TOT_L"),
]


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
    seqn = "seqn"
    satirlar = []
    for etiket, yillar, demo_f, bmx_f, dr_f in DONGULER:
        m_demo = manifest_satiri(manifest, yillar, demo_f)
        m_bmx = manifest_satiri(manifest, yillar, bmx_f)
        m_dr = manifest_satiri(manifest, yillar, dr_f)
        demo = pd.read_sas(io.BytesIO(indir_dogrula(
            m_demo["xpt_url"], m_demo["boyut"], m_demo["sha256"])), format="xport")
        bmx = pd.read_sas(io.BytesIO(indir_dogrula(
            m_bmx["xpt_url"], m_bmx["boyut"], m_bmx["sha256"])), format="xport")
        dr = pd.read_sas(io.BytesIO(indir_dogrula(
            m_dr["xpt_url"], m_dr["boyut"], m_dr["sha256"])), format="xport")
        demo.columns = [c.strip().lower() for c in demo.columns]
        bmx.columns = [c.strip().lower() for c in bmx.columns]
        dr.columns = [c.strip().lower() for c in dr.columns]
        wt_adaylar = [c for c in demo.columns if c.startswith("wtmec") and "yr" in c]
        if not wt_adaylar:
            raise ValueError(f"{etiket}: MEC ağırlığı yok")
        wt_col = wt_adaylar[0]
        # Diyet-güvenilirlik bayrağı: dr1drstz == 1 (güvenilir) alt-kümesi duyarlılık için
        drk = [c for c in dr.columns if "tsugr" in c]
        kck = [c for c in dr.columns if "tkcal" in c]
        rel = [c for c in dr.columns if "drstz" in c or "exmer" in c]
        if not (drk and kck):
            raise ValueError(f"{etiket}: seker/kcal sutunu yok: {[c for c in dr.columns if 'tsug' in c or 'tkcal' in c]}")
        birlesik = pd.merge(
            demo[[seqn, wt_col, "sdmvpsu", "sdmvstra", "ridageyr"]],
            bmx[[seqn, "bmxbmi"]], on=seqn, how="inner")
        birlesik = pd.merge(birlesik, dr[[seqn, drk[0], kck[0]] + rel[:2]], on=seqn, how="inner")
        birlesik = birlesik[(birlesik["ridageyr"] >= 20) & (birlesik[wt_col] > 0)].copy()
        birlesik["siddetli"] = (birlesik["bmxbmi"] >= 40).astype(int)
        for kod, ad in [(1, "siddetli"), (0, "obez-degil")]:
            g = birlesik[birlesik["siddetli"] == kod]
            if len(g) < 100:
                continue
            s, se_s, n = agirlikli_ortalama(g, drk[0], wt_col, "sdmvstra", "sdmvpsu")
            k, se_k, _ = agirlikli_ortalama(g, kck[0], wt_col, "sdmvstra", "sdmvpsu")
            satirlar.append({"dongu": etiket, "grup": ad, "n": int(n),
                             "seker_g": round(float(s), 2), "seker_se": round(float(se_s), 3),
                             "kcal": round(float(k), 1), "kcal_se": round(float(se_k), 2)})
        print(f"{etiket}: n={len(birlesik)} degiskenler={drk[0]},{kck[0]}")
    df = pd.DataFrame(satirlar)
    # Havuzlanmis fark: tum-dongu agirlikli-ort farki (dongu-agirlikli)
    out = {}
    for kol, birim in [("seker_g", "g"), ("kcal", "kcal")]:
        sv = df[df["grup"] == "siddetli"].sort_values("dongu")
        ns = df[df["grup"] == "obez-degil"].sort_values("dongu")
        svv = sv[kol].to_numpy(float)
        nsv = ns[kol].to_numpy(float)
        d = svv - nsv
        print(kol, "donem-farklari:", np.round(d, 1).tolist())
        out[kol] = (float(np.mean(d)), float(np.std(d, ddof=1) / np.sqrt(len(d))))
    for kol, (fark, se) in out.items():
        print(f"BIRINCIL {kol} ortalama-fark={fark:.2f} SE={se:.2f}")
    ham_yol = CIKTI_DIR / "s01_2_alim_farki.csv"
    son_yol = CIKTI_DIR / "s01_2_alim_sonuclar.csv"
    with open(ham_yol, "w", newline="", encoding="utf-8") as f:
        df.to_csv(f, index=False)
        f.flush()
        os.fsync(f.fileno())
    import csv as _csv
    with open(son_yol, "w", newline="", encoding="utf-8") as f:
        w = _csv.writer(f)
        w.writerow(["metrik", "deger"])
        for kol, (fark, se) in out.items():
            w.writerow([f"{kol}_fark", round(fark, 2)])
            w.writerow([f"{kol}_fark_se", round(se, 2)])
        w.writerow(["yanlilik_tavani_oranlari", "%10;%20;%30"])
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
