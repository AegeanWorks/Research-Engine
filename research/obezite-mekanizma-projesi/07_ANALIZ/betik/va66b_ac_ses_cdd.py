# VA-66b — HİZALAMA-DÜZELTMELİ RECS × BRFSS YENİDEN-HESABI (T293)
#
# BİRİNCİL SONLANIM (önceden belirlenmiş, veriye dokunulmadan yazıldı):
#   Düzeltilmiş EIA RECS 2020 HC6.1 eyalet AC verisi ile CDC BRFSS 2022
#   eyalet obezite prevalansı arasında Pearson r (merkezi-AC % vs obezite %).
#
# ÖNCEDEN YAZILMIŞ YORUM KURALI:
#   r > 0.2 ve %95 GA 0'ı dışlıyorsa → "hizalama-onarımı etkiyi geri getirdi"
#     (ekolojik korelasyon; nedensellik yok; tavan D4/E3; iddia 799'un tasarım-bacağı
#     §3 aynen ayakta kalır).
#   Aksi hâlde → "doğru veriyle de null; T185 çürütmesi onarılmış haliyle ayakta".
#   Her iki dal da VA-66b'yi kapatır (veri-bacağı sorusu cevaplanır).
#
# SINIRLAMALAR:
#   Ekolojik tasarım (eyalet-aggreasyonu bireysel-maruziyeti temsil etmez) → D4.
#   BRFSS öz-bildirim → D3z-tavanı obezite tarafında; seviye değil yön okunur.
#   SES/iklim (CDD) ayarlı model YOK — doğrulanmış CDD URL'si repo-içinde mevcut
#     değil, URL uydurulmaz; ayarlı-analiz ayrı VA-66b-devam işidir.
#   RECS gömülü-değil: EIA xlsx indirilir + parse edilir; inmezse/parse
#     doğrulanamazsa betik VERİ ÜRETMEZ (exit 2), VA-66b açık kalır.
# ERİŞİM-KANITI (2026-11-04, T294 keşif; T293 numarası peer VA-181 turuna ait):
#   EIA xlsx HEAD → 503; GET (UA'lı/%26'lı/ham-&'li) → 54KB text/html
#   (generic Consumption sayfası — hotlink engeli/JS-arası). 07_ANALIZ/veri/dis
#   içinde RECS kopyası YOK (envanter tarandı). T168'deki gömülü RECS_DATA da
#   bu yüzden elle yazılmıştı ve kayıktı (MS %30.5 vs gerçek ~39-40).
#   Sonuç: bu makineden EIA doğrudan-çekme çalışmıyor (iki bağımsız deneme).
# DURDURMA KURALI: tek koşum; etki çıkana kadar tekrar YOK.
#
# Çıktılar (Kural 11: başlık sonucu CSV'ye de yazılır, yalnız print() yetmez):
#   07_ANALIZ/cikti/va66b_ham_veri.csv  (eyalet × merkezi/oda/yok-AC + obezite + satır-toplamı)
#   07_ANALIZ/cikti/va66b_sonuclar.csv  (birincil + doğrulama metrikleri)

import io
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import requests
from scipy import stats

KOK = Path(__file__).resolve().parents[1]
CIKTI_DIR = KOK / "cikti"
CIKTI_DIR.mkdir(parents=True, exist_ok=True)

RECS_XLSX_URL = (
    "https://www.eia.gov/consumption/residential/data/2020/c&e/excel/table_hc6.1.xlsx"
)
BRFSS_URL = "https://data.cdc.gov/resource/dttw-5yxu.csv"

EYALETLER = [
    "Alabama", "Alaska", "Arizona", "Arkansas", "California", "Colorado",
    "Connecticut", "Delaware", "District of Columbia", "Florida", "Georgia",
    "Hawaii", "Idaho", "Illinois", "Indiana", "Iowa", "Kansas", "Kentucky",
    "Louisiana", "Maine", "Maryland", "Massachusetts", "Michigan", "Minnesota",
    "Mississippi", "Missouri", "Montana", "Nebraska", "Nevada", "New Hampshire",
    "New Jersey", "New Mexico", "New York", "North Carolina", "North Dakota",
    "Ohio", "Oklahoma", "Oregon", "Pennsylvania", "Rhode Island",
    "South Carolina", "South Dakota", "Tennessee", "Texas", "Utah", "Vermont",
    "Virginia", "Washington", "West Virginia", "Wisconsin", "Wyoming",
]
KISALTMA = {
    "Alabama": "AL", "Alaska": "AK", "Arizona": "AZ", "Arkansas": "AR",
    "California": "CA", "Colorado": "CO", "Connecticut": "CT", "Delaware": "DE",
    "District of Columbia": "DC", "Florida": "FL", "Georgia": "GA",
    "Hawaii": "HI", "Idaho": "ID", "Illinois": "IL", "Indiana": "IN",
    "Iowa": "IA", "Kansas": "KS", "Kentucky": "KY", "Louisiana": "LA",
    "Maine": "ME", "Maryland": "MD", "Massachusetts": "MA", "Michigan": "MI",
    "Minnesota": "MN", "Mississippi": "MS", "Missouri": "MO", "Montana": "MT",
    "Nebraska": "NE", "Nevada": "NV", "New Hampshire": "NH", "New Jersey": "NJ",
    "New Mexico": "NM", "New York": "NY", "North Carolina": "NC",
    "North Dakota": "ND", "Ohio": "OH", "Oklahoma": "OK", "Oregon": "OR",
    "Pennsylvania": "PA", "Rhode Island": "RI", "South Carolina": "SC",
    "South Dakota": "SD", "Tennessee": "TN", "Texas": "TX", "Utah": "UT",
    "Vermont": "VT", "Virginia": "VA", "Washington": "WA",
    "West Virginia": "WV", "Wisconsin": "WI", "Wyoming": "WY",
}

UA = {"User-Agent": "Mozilla/5.0 (obezite-mekanizma-projesi VA-66b)"}


def recs_indir_parse_et():
    r = requests.get(RECS_XLSX_URL, headers=UA, timeout=60)
    r.raise_for_status()
    if len(r.content) < 50_000:
        raise ValueError(f"EIA yanıtı çok küçük ({len(r.content)} bayt) — hata sayfası olabilir")
    if not r.content[:4] == b"PK\x03\x04":
        raise ValueError(
            f"EIA xlsx yerine {r.headers.get('Content-Type')} döndü "
            f"({len(r.content)} bayt HTML) — doğrudan-çekme engelli"
        )
    xls = pd.read_excel(io.BytesIO(r.content), sheet_name="HC6.1", header=None)
    # Eyalet bloğunu bul: ardışık 51 eyalet adı içeren satır aralığı
    ilk = xls.iloc[:, 0].astype(str).str.strip()
    baslangic = None
    for i in range(len(xls) - 51):
        blok = [s for s in ilk.iloc[i:i + 51].tolist()]
        if blok == EYALETLER:
            baslangic = i
            break
    if baslangic is None:
        raise ValueError("HC6.1 içinde 51-eyalet bloğu bulunamadı")
    # Başlık satırlarında merkezi/oda/AC-siz sütunları bul (blok üstündeki 10 satır)
    ust = xls.iloc[max(0, baslangic - 10):baslangic].astype(str)
    merkezi = oda = yok = None
    for _, satir in ust.iterrows():
        for j, hucre in enumerate(satir.tolist()):
            h = hucre.lower()
            if "central" in h and ("air" in h or "conditioning" in h or "a/c" in h):
                merkezi = j
            elif "room" in h or "window" in h or "wall unit" in h:
                oda = j
            elif ("no " in h or "without" in h or "none" in h) and ("air" in h or "conditioning" in h or "a/c" in h or "cooling" in h):
                yok = j
    if None in (merkezi, oda, yok):
        # Alternatif: yüzde-sütun kalıbı — bloktaki 0-100 aralıklı 3 sayısal sütun
        adaylar = []
        blok = xls.iloc[baslangic:baslangic + 51]
        for j in range(blok.shape[1]):
            sut = pd.to_numeric(blok.iloc[:, j], errors="coerce")
            if sut.notna().sum() >= 45 and ((sut.dropna() >= 0) & (sut.dropna() <= 100)).all():
                adaylar.append(j)
        # Son üç yüzde-sütunu al (RECS HC6.1 düzeni: merkezi, oda, yok)
        if len(adaylar) >= 3:
            merkezi, oda, yok = adaylar[-3], adaylar[-2], adaylar[-1]
        else:
            raise ValueError("AC sütunları başlıkla da kalıpla da bulunamadı")
    df = pd.DataFrame({
        "state_name": EYALETLER,
        "state_abbr": [KISALTMA[e] for e in EYALETLER],
        "central_ac_pct": pd.to_numeric(xls.iloc[baslangic:baslangic + 51, merkezi], errors="coerce").values,
        "room_ac_pct": pd.to_numeric(xls.iloc[baslangic:baslangic + 51, oda], errors="coerce").values,
        "no_ac_pct": pd.to_numeric(xls.iloc[baslangic:baslangic + 51, yok], errors="coerce").values,
    })
    return df


def brfss_indir():
    params = {
        "$select": "locationabbr,locationdesc,datavalue",
        "$where": "year='2022' AND stratificationcategory1='Overall' AND topic='Obesity'",
        "$limit": 5000,
    }
    r = requests.get(BRFSS_URL, params=params, headers=UA, timeout=60)
    r.raise_for_status()
    df = pd.read_csv(io.StringIO(r.text))
    df = df.rename(columns={
        "locationabbr": "state_abbr",
        "locationdesc": "state_name",
        "datavalue": "obesity_pct",
    })
    df["obesity_pct"] = pd.to_numeric(df["obesity_pct"], errors="coerce")
    return df[["state_abbr", "obesity_pct"]].dropna()


def main():
    recs = recs_indir_parse_et()
    # Doğrulama 1: satır toplamları ~100 (hizalama-kanıtı)
    toplam = recs[["central_ac_pct", "room_ac_pct", "no_ac_pct"]].sum(axis=1)
    if recs.isna().any().any():
        raise ValueError("RECS parse sonucu eksik değer içeriyor")
    if not (((toplam >= 95) & (toplam <= 105)).all()):
        raise ValueError(f"RECS satır toplamları 100'den sapıyor: min={toplam.min():.1f} max={toplam.max():.1f}")
    brfss = brfss_indir()
    birlesik = pd.merge(recs, brfss, on="state_abbr", how="inner")
    if len(birlesik) != 51:
        raise ValueError(f"Birleşim 51 eyalet değil: {len(birlesik)}")
    # Doğrulama 2: hizalama-kanıtı — Mississippi obezitesi ~39-40 bandında olmalı
    ms = float(birlesik.loc[birlesik["state_abbr"] == "MS", "obesity_pct"].iloc[0])
    if not (37.0 <= ms <= 42.0):
        raise ValueError(f"MS obezite %{ms:.1f} — hizalama hâlâ bozuk olabilir (beklenen 37-42)")
    birlesik["rowsum"] = toplam.values

    # BİRİNCİL SONLANIM
    r, p = stats.pearsonr(birlesik["central_ac_pct"], birlesik["obesity_pct"])
    # Fisher z ile %95 GA
    z = np.arctanh(r)
    se = 1.0 / np.sqrt(len(birlesik) - 3)
    alt, ust = np.tanh(z - 1.96 * se), np.tanh(z + 1.96 * se)
    rho, p_s = stats.spearmanr(birlesik["central_ac_pct"], birlesik["obesity_pct"])
    r_oda, p_oda = stats.pearsonr(birlesik["room_ac_pct"], birlesik["obesity_pct"])
    r_yok, p_yok = stats.pearsonr(birlesik["no_ac_pct"], birlesik["obesity_pct"])

    print(f"n_eyalet={len(birlesik)} rowsum_min={toplam.min():.1f} rowsum_max={toplam.max():.1f} MS_obezite={ms:.1f}")
    print(f"BIRINCIL pearson_central_ac_obezite r={r:.4f} p={p:.4g} GA95=[{alt:.4f},{ust:.4f}]")
    print(f"spearman_rho={rho:.4f} p={p_s:.4g} | oda r={r_oda:.4f} p={p_oda:.4g} | yok r={r_yok:.4f} p={p_yok:.4g}")

    ham_yol = CIKTI_DIR / "va66b_ham_veri.csv"
    son_yol = CIKTI_DIR / "va66b_sonuclar.csv"
    with open(ham_yol, "w", newline="", encoding="utf-8") as f:
        birlesik.to_csv(f, index=False)
        f.flush()
        os.fsync(f.fileno())
    sonuclar = pd.DataFrame({
        "metric": [
            "n_states", "rowsum_min", "rowsum_max", "ms_obezite_kontrol",
            "pearson_central_ac_obezite", "pearson_p", "pearson_ga95_alt",
            "pearson_ga95_ust", "spearman_central_ac_obezite", "spearman_p",
            "pearson_room_ac_obezite", "pearson_room_p",
            "pearson_no_ac_obezite", "pearson_no_ac_p",
        ],
        "value": [
            len(birlesik), toplam.min(), toplam.max(), ms,
            r, p, alt, ust, rho, p_s, r_oda, p_oda, r_yok, p_yok,
        ],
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
        print(f"VERİ-ERİŞİM-HATASI (VA-66b açık kalır, iddia yazılmaz): {e}")
        sys.exit(2)
    except ValueError as e:
        print(f"DOĞRULAMA-HATASI (VA-66b açık kalır, iddia yazılmaz): {e}")
        sys.exit(2)
