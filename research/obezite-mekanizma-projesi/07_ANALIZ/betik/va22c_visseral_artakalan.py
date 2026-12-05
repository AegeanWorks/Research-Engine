"""
VA-22c · VİSSERAL YAĞIN BMI'DAN ARTAKALANINI NE YORDAR? (S22.2)
NHANES DXA VAT (2011-2018) × genişletilmiş VT

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI (GUIDELINE §8 — sonuçlara bakılmadan yazıldı)
Tarih: 2026-09-25
============================================================================
BAĞLAM
  [VA-22](../VA22-RAPOR.md): BMI gradyanı boyunca kişiler arası AYRIŞMA
  VİSSERAL depoda (R=1.49), subkutanda değil (R=1.06; CV 0.44→0.17). Yani
  "aynı BMI'da kim daha çok visseral yağa sahip" gerçek ve ölçülebilir bir
  eksen. Bu tur o eksenin NE İLE İLİŞKİLİ olduğunu tarar.

  Bu bir KEŞİF TARAMASIDIR, doğrulayıcı test değildir. Amaç tek bir
  mekanizmayı kanıtlamak değil, hangi adayların İLERİ TAKİP DEĞERİ olduğunu
  sıralamaktır.

BİRİNCİL SONLANIM (tanım)
  VAT_ARTAKALAN = ln(DXXVFATM) modelinin kalıntısı, şu temel modelden:
      ln(DXXVFATM) ~ BMI + BMI² + yaş + yaş² + cinsiyet + etnik
  (BMI² ve yaş² eklendi çünkü VAT-BMI ilişkisi doğrusal olmayabilir — önceki
  turda bu kontrol edilmedi, buradaki artakalan onu düzeltir.)

  Her aday için AYRI, tek-değişkenli model:
      VAT_ARTAKALAN ~ aday + yaş + cinsiyet + etnik (yaş/cinsiyet iki kez
      girer çünkü aday-belirteç ilişkileri kendi demografik yapısını taşıyabilir)

YORUM KURALI (önceden yazıldı, ÇOK ADAYLI TARAMA İÇİN ZORUNLU)
  n=~30 aday test edilecek. Bonferroni eşiği: 0.05/30 ≈ 0.0017.
    p < 0.0017         -> "aday, ileri incelemeye değer" (KEŞİF, kanıt değil)
    0.0017 ≤ p < 0.05  -> "ham anlamlı, çoklu test sonrası güvenilmez"
    p ≥ 0.05           -> ilişki yok
  Hiçbir tekil bulgu "VAT'ın sürücüsü budur" diye okunmaz — bu tarama TEK
  ADIM, doğrulama gerektirir (VA-22d).

ADAYLAR (dört alan, hepsi genişletilmiş VT'den)
  Endokrin : ferritin, D vit, testosteron, SHBG, WBC, idrar albumin/kreatinin
  Çevresel : kurşun, kadmiyum, cıva, kotinin, BPA, MEHP, nitrat, tiyosiyanat
  Anket    : aktivite, uyku, sigara, alkol, kilo döngüsü, depresyon, meslek
  Diyet    : kalori, protein, şeker, lif

KALİTE VE AĞIRLIK
  DXA tarama durumu==1. Her aday kendi uygun ağırlığıyla (W_MEC dışındakiler
  için MEC kullanılır — VAT zaten MEC alt örnekleminde, aday değişkenin
  KENDİ alt örneklem ağırlığı burada ihmal edilir çünkü VAT örneklemi zaten
  daha küçük bir kesişimdir; bu YAKLAŞIK bir çözümdür, sınırlamalarda not
  edilir).

SINIRLAMALAR (önceden)
  1. ⚠ KESİTSEL — nedensellik yok, hiçbiri için.
  2. ⚠ ÇOK KARŞILAŞTIRMA — Bonferroni ile kontrol edildi ama yine de KEŞİF.
  3. Alt örneklem kesişimleri küçülüyor (ör. TSH n=1195) → güç düşük,
     null sonuç güvenilir değil o adaylar için.
  4. Ağırlık yaklaşıklığı (yukarıda).
  5. VAT DXA'dan türetilmiş kestirim (VA-22 sınırlaması aynen geçerli).
============================================================================
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import istatistik as sm
import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
GENIS = nh.KOK / "veri" / "genis"
YAS_ALT, YAS_UST = 20, 74
BONFERRONI_N = 30

ADAYLAR = {
    # ad: (alan, sütun, log_al_mi, açıklama)
    "Ferritin":         ("endokrin", "LBXFER", True, "demir yükü — H35"),
    "D_vitamini":       ("endokrin", "LBXVIDMS", True, ""),
    "Testosteron":      ("endokrin", "LBXTST", True, ""),
    "SHBG":             ("endokrin", "LBXSHBG", True, ""),
    "Beyaz_kure":       ("endokrin", "LBXWBCSI", True, "sistemik inflamasyon"),
    "Idrar_albumin":    ("endokrin", "URXUMA", True, "erken renal hasar"),
    "TSH":              ("endokrin", "LBXTSH1", True, "H32 — küçük örneklem"),
    "Serbest_T4":       ("endokrin", "LBXT4F", False, "H32 — küçük örneklem"),
    "Kurşun":           ("cevresel", "LBXBPB", True, ""),
    "Kadmiyum":         ("cevresel", "LBXBCD", True, ""),
    "Cıva":             ("cevresel", "LBXTHG", True, ""),
    "Kotinin":          ("cevresel", "LBXCOT", True, "sigara/pasif maruziyet vekili"),
    "BPA":              ("cevresel", "URXBPH", True, "H11"),
    "MEHP_ftalat":      ("cevresel", "URXMHP", True, "H10"),
    "Idrar_nitrat":     ("cevresel", "URXNO3", True, "tiroid bloke edici"),
    "Idrar_tiyosiyanat": ("cevresel", "URXSCN", True, "tiroid bloke edici"),
    "Aktivite_MET":     ("anket", "PAQ605", False, "1=düzenli aktivite, 2=değil"),
    "Uyku_saat":        ("anket", "SLD012", False, ""),
    "Sigara_hicmi":     ("anket", "SMQ020", False, "1=100+ sigara içmiş, 2=içmemiş"),
    "Alkol_gun_ay":     ("anket", "ALQ130", True, ""),
    "Kilo_dongusu":     ("anket", "WHQ225", False, "kategori"),
    "Depresyon_maddesi": ("anket", "DPQ020", False, "PHQ-9 madde 2"),
    "Kalori":           ("diyet", "DR1TKCAL", True, ""),
    "Protein_g":        ("diyet", "DR1TPROT", True, "H04 protein leverage"),
    "Seker_g":          ("diyet", "DR1TSUGR", True, ""),
    "Lif_g":            ("diyet", "DR1TFIBE", True, ""),
}


def cekirdek() -> pd.DataFrame:
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet",
                         columns=["SEQN", "DONGU", "ORTA_NOKTA", "W_MEC", "BMI", "YAS",
                                  "CINSIYET", "GEBE", "ETNIK", "TABAKA", "PSU"])
    vu = pd.read_parquet(GENIS / "vucut.parquet", columns=["SEQN", "DXXVFATM", "DXXAGST"])
    df = vt.merge(vu, on="SEQN", how="inner")
    df = df[(df.YAS >= YAS_ALT) & (df.YAS <= YAS_UST) & (df.GEBE != 1)
            & (df.DXXAGST == 1) & df.DXXVFATM.notna() & df.BMI.notna()
            & df.W_MEC.notna() & (df.W_MEC > 0)]
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    return df.reset_index(drop=True)


def artakalan_hesapla(df: pd.DataFrame) -> pd.DataFrame:
    """Temel model: ln(VAT) ~ BMI + BMI² + yaş + yaş² + cinsiyet + etnik. Kalıntı döner."""
    d = df.dropna(subset=["DXXVFATM", "BMI", "YAS", "ETNIK"]).copy()
    d["BMI_M"] = d.BMI - 30
    d["BMI_M2"] = d.BMI_M ** 2
    d["YAS_M"] = d.YAS - 45
    d["YAS_M2"] = d.YAS_M ** 2
    X = d[["BMI_M", "BMI_M2", "YAS_M", "YAS_M2", "KADIN"]].copy()
    X = pd.concat([X, pd.get_dummies(d.ETNIK.astype(int), prefix="E", drop_first=True).astype(float)], axis=1)
    m = sm.WLS(np.log(d.DXXVFATM), sm.add_constant(X), weights=d.W_MEC).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(d.KUME)[0]})
    d["ARTAKALAN"] = m.resid
    print(f"  Temel model: n={len(d):,}  R²={m.rsquared:.3f}")
    print(f"    BMI: {m.params['BMI_M']:+.4f}  BMI²: {m.params['BMI_M2']:+.5f}  "
          f"yaş: {m.params['YAS_M']:+.4f}  yaş²: {m.params['YAS_M2']:+.6f}")
    return d[["SEQN", "ARTAKALAN", "KUME", "ETNIK", "YAS", "KADIN"]]


def tekli_test(art: pd.DataFrame, alan_df: pd.DataFrame, sutun: str, log_al: bool) -> dict | None:
    d = art.merge(alan_df[["SEQN", sutun]], on="SEQN", how="inner").dropna()
    if log_al:
        d = d[d[sutun] > 0]
        d["X"] = np.log(d[sutun])
    else:
        d["X"] = d[sutun]
    if len(d) < 200 or d.X.nunique() < 3:
        return None
    X = d[["X", "YAS", "KADIN"]].copy()
    X = pd.concat([X, pd.get_dummies(d.ETNIK.astype(int), prefix="E", drop_first=True).astype(float)], axis=1)
    try:
        m = sm.WLS(d.ARTAKALAN, sm.add_constant(X)).fit(
            cov_type="cluster", cov_kwds={"groups": pd.factorize(d.KUME)[0]})
    except Exception:
        return None
    b = m.params["X"]; lo, hi = m.conf_int().loc["X"]
    return {"n": len(d), "katsayi": b, "alt": lo, "ust": hi, "p": m.pvalues["X"]}


def main():
    print("=" * 100); print("VA-22c · VİSSERAL YAĞ ARTAKALANI — KEŞİF TARAMASI"); print("=" * 100)
    df = cekirdek()
    print(f"Temel örneklem: {len(df):,}\n")
    art = artakalan_hesapla(df)

    onbellek: dict[str, pd.DataFrame] = {}
    sonuc = []
    print("\n" + "=" * 100)
    print(f"TEKLİ TARAMA — {len(ADAYLAR)} aday, Bonferroni eşiği p<{0.05/BONFERRONI_N:.5f}")
    print("=" * 100)
    print(f"  {'aday':20s} {'n':>7s} {'katsayı':>10s} {'%95 GA':>22s} {'p':>10s}  not")
    for ad, (alan, sutun, log_al, aciklama) in ADAYLAR.items():
        if alan not in onbellek:
            onbellek[alan] = pd.read_parquet(GENIS / f"{alan}.parquet")
        r = tekli_test(art, onbellek[alan], sutun, log_al)
        if r is None:
            print(f"  {ad:20s} — yetersiz"); continue
        bayrak = ("★★★" if r["p"] < 0.05 / BONFERRONI_N
                  else "·" if r["p"] < 0.05 else " ")
        print(f" {bayrak}{ad:19s} {r['n']:>7,} {r['katsayi']:>+10.4f} "
              f"[{r['alt']:>+8.4f}, {r['ust']:>+8.4f}] {r['p']:>10.6f}  {aciklama}")
        sonuc.append({"aday": ad, "alan": alan, "sutun": sutun, "log": log_al,
                      "aciklama": aciklama, **r})

    out = pd.DataFrame(sonuc).sort_values("p")
    out.to_csv(nh.CIKTI / "va22c_artakalan_tarama.csv", index=False, encoding="utf-8")

    print("\n" + "=" * 100); print("ÖNCEDEN YAZILAN KARAR KURALI"); print("=" * 100)
    esik = 0.05 / BONFERRONI_N
    guclu = out[out.p < esik]
    ham = out[(out.p >= esik) & (out.p < 0.05)]
    print(f"  Bonferroni'yi geçen ({len(guclu)}): {list(guclu.aday)}")
    print(f"  Ham anlamlı, çoklu testte kaybolan ({len(ham)}): {list(ham.aday)}")
    print("\n  ⚠ Bu bir KEŞİF TARAMASIDIR. Bonferroni'yi geçen adaylar VA-22d'de")
    print("    kendi başına, önceden yazılmış planla DOĞRULANMALIDIR.")
    print(f"\nÇıktı: {nh.CIKTI / 'va22c_artakalan_tarama.csv'}")


if __name__ == "__main__":
    main()
