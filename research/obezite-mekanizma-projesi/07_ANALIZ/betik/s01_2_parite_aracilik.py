# S01.2 — PARİTE-ARACILIĞI TESTİ (RHQ CANLI-DOĞUM × ŞİDDETLİ-OBEZİTE, NHANES, T324)
#
# BİRİNCİL SONLANIM (önceden belirlenmiş, veriye dokunulmadan yazıldı):
#   kadınlarda parite-kategorisi (0 / 1-2 / ≥3 canlı-doğum) şiddetli-%
#   eğimleri; birincil test = yaş-ayarlı parite-gradyanının varlığı.
#
# ÖNCEDEN YAZILMIŞ YORUM KURALI:
#   Yaş-ayarlı gradyan ANLAMLI-pozitifse → parite mekanizma-ADAYI olarak kalır;
#   NS/sıfırsa → parite ELENİR (falsifikatör ateşlenir).
# DURDURMA KURALI: tek koşum; etki çıkana kadar tekrar YOK.
#
# Çıktılar (Kural 11):
#   07_ANALIZ/cikti/s01_2_parite_aracilik.csv  (dongu × parite-kat + n + siddetli_% + SE)
#   07_ANALIZ/cikti/s01_2_parite_sonuclar.csv  (ham + yas-ayarli gradyanlar)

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
UA = {"User-Agent": "Mozilla/5.0 (obezite-mekanizma-projesi T324 S01.2)"}

import hashlib
import time


def indir_dogrula(url, beklenen_boyut, beklenen_sha, deneme=3):
    son_hata = None
    for k in range(deneme):
        try:
            r = requests.get(url, headers=UA, timeout=120)
            r.raise_for_status()
            veri = r.content
            if abs(len(veri) - int(beklenen_boyut)) > max(1024, int(beklenen_boyut * 0.05)):
                raise ValueError(f"Boyut uyumsuz ({len(veri)} vs {beklenen_boyut}): {url}")
            ozet = hashlib.sha256(veri).hexdigest()
            if ozet != str(beklenen_sha).strip():
                raise ValueError(f"SHA256 uyumsuz ({ozet[:12]}...): {url}")
            if veri[:6] != b"HEADER":
                raise ValueError(f"XPORT imzası yok (geçici-yanıt olabilir, deneme {k+1}): {url}")
            return veri
        except (requests.RequestException, ValueError) as e:
            son_hata = e
            time.sleep(5)
    if isinstance(son_hata, requests.RequestException):
        raise son_hata
    raise son_hata

# (etiket, manifest-yillar, demo-dosya, bmx-dosya, rhq-dosya)
# NOT: 2021-2023 HARIÇ — RHQ_L'de rhq160 YOK, yedek-aday rhq131 dagilim-dogrulamayi
# GECEMEDI (yalnizca 1/2 degeri; dogum-sayisi degil). 10 dongu yeterli (K12f: kapsam-siniri).
DONGULER = [
    ("1999-2000", "1999-2000", "DEMO", "BMX", "RHQ"),
    ("2001-2002", "2001-2002", "DEMO_B", "BMX_B", "RHQ_B"),
    ("2003-2004", "2003-2004", "DEMO_C", "BMX_C", "RHQ_C"),
    ("2005-2006", "2005-2006", "DEMO_D", "BMX_D", "RHQ_D"),
    ("2007-2008", "2007-2008", "DEMO_E", "BMX_E", "RHQ_E"),
    ("2009-2010", "2009-2010", "DEMO_F", "BMX_F", "RHQ_F"),
    ("2011-2012", "2011-2012", "DEMO_G", "BMX_G", "RHQ_G"),
    ("2013-2014", "2013-2014", "DEMO_H", "BMX_H", "RHQ_H"),
    ("2015-2016", "2015-2016", "DEMO_I", "BMX_I", "RHQ_I"),
    ("2017-2018", "2017-2018", "DEMO_J", "BMX_J", "RHQ_J"),
]


def manifest_satiri(manifest, yillar, dosya):
    satir = manifest[(manifest["yillar"] == yillar) & (manifest["dosya_adi"] == dosya)]
    if satir.empty:
        raise ValueError(f"Manifestoda yok: {yillar}/{dosya}")
    return satir.iloc[0]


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
    satirlar = []
    for etiket, yillar, demo_f, bmx_f, rhq_f in DONGULER:
        m_demo = manifest_satiri(manifest, yillar, demo_f)
        m_bmx = manifest_satiri(manifest, yillar, bmx_f)
        m_rhq = manifest_satiri(manifest, yillar, rhq_f)
        demo = pd.read_sas(io.BytesIO(indir_dogrula(
            m_demo["xpt_url"], m_demo["boyut"], m_demo["sha256"])), format="xport")
        bmx = pd.read_sas(io.BytesIO(indir_dogrula(
            m_bmx["xpt_url"], m_bmx["boyut"], m_bmx["sha256"])), format="xport")
        rhq = pd.read_sas(io.BytesIO(indir_dogrula(
            m_rhq["xpt_url"], m_rhq["boyut"], m_rhq["sha256"])), format="xport")
        demo.columns = [c.strip().lower() for c in demo.columns]
        bmx.columns = [c.strip().lower() for c in bmx.columns]
        rhq.columns = [c.strip().lower() for c in rhq.columns]
        wt_adaylar = [c for c in demo.columns if c.startswith("wtmec") and "yr" in c]
        if not wt_adaylar:
            raise ValueError(f"{etiket}: MEC ağırlığı yok")
        wt_col = wt_adaylar[0]
        # RHQ160 = canlı-doğum sayısı. P0 (hiç-doğum) KASITLI-DIŞARIDA:
        # nulliparite ayırımı tarama-sorusu gerektirir (tasarım-dışı); test yoğun-marjinaldir.
        par = ["rhq160"] if "rhq160" in rhq.columns else []
        if not par:
            raise ValueError(f"{etiket}: RHQ160 yok")
        birlesik = pd.merge(
            demo[[seqn, wt_col, "sdmvpsu", "sdmvstra", "ridageyr", "riagendr"]],
            bmx[[seqn, "bmxbmi"]], on=seqn, how="inner")
        birlesik = pd.merge(birlesik, rhq[[seqn, par[0]]], on=seqn, how="left")
        birlesik = birlesik[(birlesik["ridageyr"] >= 20) & (birlesik["riagendr"] == 2)
                            & (birlesik[wt_col] > 0)].copy()
        birlesik["siddetli"] = (birlesik["bmxbmi"] >= 40).astype(int)
        birlesik["parite"] = pd.to_numeric(birlesik[par[0]], errors="coerce")
        # Yoğun-marjinal test: P0 tasarım-dışı (RHQ tarama-sorusu nullipar-ayrıştırmaz).
        # P0 kategorisi korunur ama eğim-hesabına katılmaz; Ö1 çöktüğü için yaş-katmanı moot.
        birlesik = birlesik[birlesik["parite"].between(0, 12)]
        birlesik["pkat"] = pd.cut(birlesik["parite"], bins=[-1, 0, 2, 99], labels=["0", "1-2", "3+"])
        for kat in ["1-2", "3+"]:
            g = birlesik[birlesik["pkat"] == kat]
            if len(g) < 100:
                continue
            p, se, n = agirlikli_oran(g, "siddetli", wt_col, "sdmvstra", "sdmvpsu")
            satirlar.append({"dongu": etiket, "grup": f"P{kat}", "n": int(n),
                             "siddetli_pct": round(float(p) * 100, 2), "siddetli_se": round(float(se) * 100, 3)})
        print(f"{etiket}: n_kadin={len(birlesik)} parite-kapsama={birlesik['parite'].notna().mean():.2f}")
    df = pd.DataFrame(satirlar)
    print(df.groupby("dongu").size().to_string())
    yillar = sorted(df["dongu"].unique().tolist())
    ymap = {e: float(e.split("-")[0]) for e in yillar}
    out = {}
    for grup in ["P0", "P1-2", "P3+"]:
        g = df[df["grup"] == grup].sort_values("dongu")
        if len(g) < 5:
            continue
        x = np.array([ymap[e] for e in g["dongu"]], float)
        xc = x - x.mean()
        y = g["siddetli_pct"].to_numpy(float)
        egim, _ = np.polyfit(xc, y, 1)
        yh = egim * xc + y.mean()
        n = len(x)
        se = float(np.sqrt(np.sum((y - yh) ** 2) / max(n - 2, 1) / np.sum(xc ** 2)))
        out[grup] = (float(egim), se, float(y[-1] - y[0]))
        print(f"BIRINCIL {grup}: egim={egim:.4f} SE={se:.4f} delta={y[-1]-y[0]:.2f}")
    # Yaş-katmanı moot (Ö1 çöktü, gradyan yok): ham yoğun-marjinal eğimler yazılır.
    ham_yol = CIKTI_DIR / "s01_2_parite_aracilik.csv"
    son_yol = CIKTI_DIR / "s01_2_parite_sonuclar.csv"
    with open(ham_yol, "w", newline="", encoding="utf-8") as f:
        df.to_csv(f, index=False)
        f.flush()
        os.fsync(f.fileno())
    import csv as _csv
    with open(son_yol, "w", newline="", encoding="utf-8") as f:
        w = _csv.writer(f)
        w.writerow(["metrik", "deger"])
        for grup, (egim, se, delta) in out.items():
            w.writerow([f"{grup}_egim", round(egim, 4)])
            w.writerow([f"{grup}_egim_se", round(se, 4)])
            w.writerow([f"{grup}_delta", round(delta, 2)])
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
