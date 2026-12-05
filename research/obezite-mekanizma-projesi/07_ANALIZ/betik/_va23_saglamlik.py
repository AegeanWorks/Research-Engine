"""
VA-23 SAĞLAMLIK TESTİ — projenin AYAKTA KALAN pillar'ına, osmolalite pillar'ını düşüren
testlerin aynısı uygulanıyor.

Gerekçe (DUZELTME-2026-10-03 §E.4 ve defalarca işaretlenen açık): VA-25'in osmolalite
pillar'ı "karıştırıcı kontrolünden geçti ama sağlamlık testinden geçmedi" diye çöktü.
VA-23/VA-16b (seküler femur KMY düşüşü) **aynı testlerden hiç geçmedi.** Üstelik projenin
kendi emsali var: **VA-22'nin seküler kolu "DXA ÇAĞ ARTEFAKTI" olduğu için geri çekildi**
ve VA-20a'da **assay-çağı** aynı hatayı üretmişti. Aynı risk burada denetlenmedi.

ÖNCEDEN BELİRLENMİŞ TESTLER (sonuçlara bakılmadan yazıldı, K13)
  T1 DÖNGÜ DÖNGÜ ayarlı ortalama: seküler düşüş DÜZGÜN bir eğilim mi, yoksa döngü
     sınırlarında BASAMAK mı? Kalibrasyon değişimi basamak üretir, biyoloji düzgün drift.
  T2 ALT DÖNEM eğimleri: tek bir homojen pencerede de düşüş var mı?
  T3 BÖLGE TUTARLILIĞI: femur boynu, total femur ve OMURGA (L1-L4) aynı tarayıcıda aynı
     vizitte ölçülüyor. Kalibrasyon artefaktıysa ÜÇÜ birlikte kayar. Yalnızca femurda
     varsa yük-taşıyan-kemiğe özgü (gravitostat lehine).
  T4 BMI TABAKASI: DXA masası en ağırları dışlıyor (VA-22) — eğim BMI tabakalarında
     farklı mı? (kesilme/truncation kontrolü)

ÖNGÖRÜLERİM (K13, veri görülmeden):
  P1 Eğilim DÜZGÜN olmayacak; en az bir döngü sınırında gözle görülür basamak olacak.
  P2 Alt dönem eğimlerinden en az biri anlamsız çıkacak (tek pencere düşüşü taşımıyor).
  P3 ⚠ OMURGA da düşecek — yani bölge özgüllüğü OLMAYACAK ve bu, kalibrasyon/çağ
     artefaktı lehine güçlü kanıt olur. (Eğer yalnızca femur düşerse pillar güçlenir.)
  P4 Eğim BMI tabakalarında benzer olacak (truncation tek başına açıklama değil).

İKİ YÖNLÜ YORUM: P3 doğru çıkarsa (omurga da düşüyorsa) VA-23'ün seküler bulgusu
"DXA çağ artefaktı olabilir" statüsüne iner ve makalenin ayakta kalan ekseni zayıflar.
P3 yanlış çıkarsa (yalnızca femur) pillar belirgin biçimde GÜÇLENİR.

Çıktı: cikti/va23_saglamlik.csv
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import istatistik as sm
import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
GENIS = nh.KOK / "veri" / "genis"
SITELER = ["DXXNKBMD", "DXXOFBMD"]
OMURGA = ["DXXL1BMD", "DXXL2BMD", "DXXL3BMD", "DXXL4BMD"]
TEMEL = ["KILO", "YAS", "KADIN"]


def hazirla() -> pd.DataFrame:
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    vt = vt[vt.KANONIK_SERI]                      # çift sayım giderilmiş
    kol = ["SEQN"] + SITELER + OMURGA
    vu = pd.read_parquet(GENIS / "vucut.parquet")[kol]
    df = vt.merge(vu, on="SEQN", how="inner")
    df = df[(df.YAS >= 20) & (df.YAS <= 74) & (df.GEBE != 1)]
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    df["YIL10"] = (df.ORTA_NOKTA - 1999.5) / 10.0
    df["OMURGA_BMD"] = df[OMURGA].mean(axis=1)    # L1-L4 ortalaması
    return df


def uydur(df: pd.DataFrame, y: str, xs: list[str]):
    sub = df[[y, "W_MEC", "KUME"] + xs].dropna()
    sub = sub[sub.W_MEC > 0]
    if len(sub) < 200:
        return None, len(sub)
    m = sm.WLS(sub[y].values, sm.add_constant(sub[xs]),
               weights=sub.W_MEC.values).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(sub.KUME)[0]})
    return m, len(sub)


def bildir(etiket: str, y: str, m, n: int, satir: list) -> None:
    if m is None:
        print(f"  {etiket:46s} n={n:6,}  — yetersiz örneklem")
        return
    b, p = m.params["YIL10"], m.pvalues["YIL10"]
    lo, hi = m.conf_int()[0]["YIL10"], m.conf_int()[1]["YIL10"]
    print(f"  {etiket:46s} n={n:6,}  β={b:+.5f} [{lo:+.5f},{hi:+.5f}] p={p:.3g}")
    satir.append({"test": etiket, "sonlanim": y, "beta_yil10": b, "p": p,
                  "ga_alt": lo, "ga_ust": hi, "n": n})


def main() -> None:
    df = hazirla()
    satir: list = []
    print("=" * 108)
    print("VA-23 SAĞLAMLIK TESTİ (çift sayımsız) — osmolalite pillar'ını düşüren testlerin aynısı")
    print("=" * 108)

    # ---------- T1: döngü döngü kapsama ve ayarlı ortalama ----------
    print("\nT1 — DÖNGÜ DÖNGÜ kapsama ve ağırlıklı ortalama femur boynu KMY")
    g = df[df.DXXNKBMD.notna() & (df.W_MEC > 0)]
    for d, gg in g.groupby("DONGU", observed=True):
        ort = np.average(gg.DXXNKBMD, weights=gg.W_MEC)
        print(f"    {str(d):14s} n={len(gg):6,}  ağırlıklı ort. KMY={ort:.4f}")
    print("\n    OMURGA (L1-L4) kapsaması:")
    go = df[df.OMURGA_BMD.notna() & (df.W_MEC > 0)]
    for d, gg in go.groupby("DONGU", observed=True):
        ort = np.average(gg.OMURGA_BMD, weights=gg.W_MEC)
        print(f"    {str(d):14s} n={len(gg):6,}  ağırlıklı ort. KMY={ort:.4f}")

    # ---------- T3: bölge tutarlılığı (AYNI tarayıcı, AYNI vizit) ----------
    print("\nT3 — BÖLGE TUTARLILIĞI: kalibrasyon artefaktıysa üçü birlikte kayar")
    for y, ad in ((("DXXNKBMD"), "femur boynu"), ("DXXOFBMD", "total femur"),
                  ("OMURGA_BMD", "OMURGA L1-L4")):
        m, n = uydur(df, y, TEMEL + ["YIL10"])
        bildir(f"T3 {ad}", y, m, n, satir)

    # ---------- T3b: omurga ile AYNI örneklemde femur ----------
    print("\nT3b — aynı örneklemde (omurga+femur ikisi de dolu) karşılaştırma")
    ikisi = df[df.DXXNKBMD.notna() & df.OMURGA_BMD.notna()]
    for y, ad in (("DXXNKBMD", "femur boynu (eşlenik örneklem)"),
                  ("OMURGA_BMD", "omurga (eşlenik örneklem)")):
        m, n = uydur(ikisi, y, TEMEL + ["YIL10"])
        bildir(f"T3b {ad}", y, m, n, satir)

    # ---------- T2: alt dönem eğimleri ----------
    print("\nT2 — ALT DÖNEM eğimleri (femur boynu)")
    for ad, alt in (("2005-2010", df[df.ORTA_NOKTA < 2012]),
                    ("2013-2020", df[df.ORTA_NOKTA >= 2012])):
        m, n = uydur(alt, "DXXNKBMD", TEMEL + ["YIL10"])
        bildir(f"T2 {ad}", "DXXNKBMD", m, n, satir)

    # ---------- T4: BMI tabakası ----------
    print("\nT4 — BMI TABAKASI (truncation kontrolü, femur boynu)")
    for ad, alt in (("BMI<30", df[df.BMI < 30]), ("BMI>=30", df[df.BMI >= 30])):
        m, n = uydur(alt, "DXXNKBMD", TEMEL + ["YIL10"])
        bildir(f"T4 {ad}", "DXXNKBMD", m, n, satir)

    pd.DataFrame(satir).to_csv(nh.CIKTI / "va23_saglamlik.csv", index=False, encoding="utf-8")
    print(f"\nÇıktı: {nh.CIKTI / 'va23_saglamlik.csv'}")
    print("\nYORUM KURALI (önceden): omurga da aynı yönde ve benzer oranda düşüyorsa")
    print("DXA çağ/kalibrasyon artefaktı güçlü aday olur (VA-22 emsali). Yalnızca femur")
    print("düşüyorsa yük-taşıyan-kemiğe özgüllük → pillar güçlenir.")


if __name__ == "__main__":
    main()
