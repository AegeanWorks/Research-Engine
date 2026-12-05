# S01.2 — AĞIRLIK-DUYARSIZLIK TESTİ (HAM vs MEC-AĞIRLIKLI, NHANES, T317)
#
# BİRİNCİL SONLANIM (önceden belirlenmiş, veriye dokunulmadan yazıldı):
#   AYNI mikroveriden ham-oran vs MEC-ağırlıklı-oran şiddetli-% eğimleri;
#   birincil test = işaret-uyumu (ikisi de >0) + fark-oranı (< %30 eşiği).
#
# ÖNCEDEN YAZILMIŞ YORUM KURALI:
#   İkisi de anlamlı-pozitif VE fark <%30 → T305-deseni ağırlık-duyarsız (Ö1/Ö2 tutar);
#   işaret-çapraz VEYA fark ≥%100 → falsifikatör ateşlenir (S01.2 ölçüm-şerhine düşer).
# DURDURMA KURALI: tek koşum; etki çıkana kadar tekrar YOK.
#
# Çıktılar (Kural 11):
#   07_ANALIZ/cikti/s01_2_agirlik_duyarlilik.csv  (dongu × ham + agirlikli + n)
#   07_ANALIZ/cikti/s01_2_agirlik_sonuclar.csv   (birincil + segment metrikleri)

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
UA = {"User-Agent": "Mozilla/5.0 (obezite-mekanizma-projesi T317 S01.2)"}

import hashlib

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
            demo[[seqn, wt_col, "sdmvpsu", "sdmvstra", "ridageyr"]],
            bmx[[seqn, "bmxbmi"]],
            on=seqn, how="inner",
        )
        birlesik = birlesik[(birlesik["ridageyr"] >= 20) & (birlesik[wt_col] > 0)].copy()
        birlesik["siddetli"] = (birlesik["bmxbmi"] >= 40).astype(float)
        p_w, se_w, n = agirlikli_oran(birlesik, "siddetli", wt_col, "sdmvstra", "sdmvpsu")
        p_h = float(birlesik["siddetli"].mean())
        se_h = float(birlesik["siddetli"].std(ddof=1) / np.sqrt(len(birlesik))) if len(birlesik) > 1 else float("nan")
        satirlar.append({"dongu": etiket, "n": int(n),
                         "ham_pct": round(p_h * 100, 2), "ham_se": round(se_h * 100, 3),
                         "agirlikli_pct": round(p_w * 100, 2), "agirlikli_se": round(se_w * 100, 3)})
        print(f"{etiket}: n={n} ham=%{p_h*100:.2f} (SE {se_h*100:.3f}) agirlikli=%{p_w*100:.2f} (SE {se_w*100:.3f})")
    df = pd.DataFrame(satirlar)
    yillar = sorted(df["dongu"].unique().tolist())
    ymap = {e: float(e.split("-")[0]) for e in yillar}
    x = np.array([ymap[e] for e in df["dongu"]], float)
    xc = x - x.mean()
    out = {}
    for kol in ["ham_pct", "agirlikli_pct"]:
        y = df[kol].to_numpy(float)
        egim, _ = np.polyfit(xc, y, 1)
        yh = egim * xc + y.mean()
        n = len(x)
        se = float(np.sqrt(np.sum((y - yh) ** 2) / (n - 2) / np.sum(xc ** 2)))
        out[kol] = (float(egim), se, float(y[-1] - y[0]))
        print(f"BIRINCIL {kol}: egim={egim:.4f} SE={se:.4f} GA95=[{egim-1.96*se:.4f},{egim+1.96*se:.4f}]")
    fark = abs(out["ham_pct"][0] - out["agirlikli_pct"][0]) / abs(out["agirlikli_pct"][0]) * 100
    print(f"FARK-ORANI: %{fark:.1f} (<30? {fark < 30}) | ISARET-AYNI: {np.sign(out['ham_pct'][0]) == np.sign(out['agirlikli_pct'][0])}")
    ham_yol = CIKTI_DIR / "s01_2_agirlik_duyarlilik.csv"
    son_yol = CIKTI_DIR / "s01_2_agirlik_sonuclar.csv"
    with open(ham_yol, "w", newline="", encoding="utf-8") as f:
        df.to_csv(f, index=False)
        f.flush()
        os.fsync(f.fileno())
    import csv as _csv
    with open(son_yol, "w", newline="", encoding="utf-8") as f:
        w = _csv.writer(f)
        w.writerow(["metrik", "deger"])
        for k, (e, s, d) in out.items():
            w.writerow([f"{k}_egim", round(e, 4)])
            w.writerow([f"{k}_se", round(s, 4)])
            w.writerow([f"{k}_delta", round(d, 2)])
        w.writerow(["fark_orani_pct", round(fark, 1)])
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
