"""
VA-25c · UZLAŞTIRMA: Bizim VA-25 (osmolalite -> BMI, pozitif) ile başka bir ajanın
VA-01'i (hesaplanmış ozmolarite -> DXA yağ / BMI, null) neden ayrışıyor?

============================================================================
ÖNCEDEN BELİRLENMİŞ PLAN (K13 — sonuç görülmeden yazıldı, 2026-10-03)
============================================================================
BAĞLAM
  Kullanıcının paylaştığı ikinci bir ajan çalışması (github.com/Aegean-E/
  ObesityResearch, analysis/VA01) NHANES 2013-14 + 2017-18, 20-59 yaş, n=5.107'de
  hesaplanmış ozmolaritenin (etkin 2Na+Glu/18 ve üre BUN/2.8 olarak ayrıştırılmış)
  ne DXA yağ %'sini ne BMI'ı yordadığını buldu (yaş, cinsiyet, ETNİSİTE, eGFR,
  HbA1c ayarlı). Bizim VA-25 ise LBXSOSSI -> BMI pozitif buldu (β=0.042, p<0.0001,
  eGFR+HbA1c ayarlı; diyet sodyumu+kalori ile β=0.031, p=0.019).

  Bu oturumda doğrulandı (_lbxsossi_olcum_mu_hesap_mi.py): LBXSOSSI ÖLÇÜLMÜŞ DEĞİL,
  laboratuvar tarafından Na/Glu/BUN'dan HESAPLANMIŞ (8 BIOPRO dosyasının hepsinde
  r=0.985-0.998, artık SD 0.42-0.87, %100 tamsayı). Yani iki çalışma aslında
  AYNI türden bir değişkeni kullanıyor; ayrışma ölçüm türünden gelemez.

  VA-25'in kendi "saf sodyum" testi zaten null (β=-0.044, p=0.123). Dolayısıyla
  pozitif LBXSOSSI sinyali glukoz ve/veya BUN bileşenlerinden geliyor olmalı.

ADAYLAR (ayrışmayı hangisi açıklıyor)
  A. Çift sayım: VA-25 KANONIK_SERI filtresi uygulamıyor; 2017-18 katılımcıları
     hem J hem P_ SEQN'iyle iki kez giriyor (proje iddia 38'in tam deseni).
  B. Bileşen: Sinyal etkin (Na+Glu) değil, üre (BUN) bileşeninde.
  C. Etnisite: VA-25 etnisiteye göre ayarlamıyor, VA-01 ayarlıyor.
  D. Yaş aralığı: VA-25 20-74, VA-01 20-59.
  E. Güç: VA-25 7 döngü havuzlanmış (n~33k), VA-01 iki döngü (n~5k).

ÖNGÖRÜLER (K13)
  P1 (A): Çift sayımı kaldırmak noktasal tahmini az değiştirir, SE'yi biraz büyütür.
  P2 (B): Ayrıştırınca Na null/negatif, BUN pozitif, glukoz pozitif çıkar; yani
          "osmolalite" sinyali osmotik olarak ETKİN olmayan bileşenlerde taşınır.
  P3 (C): Etnisite eklemek katsayıyı küçültür ama sıfırlamaz.
  P4 (D): 20-59'a kısıtlamak katsayıyı küçültür.
  P5 (E,+tümü): VA-01'in tam spesifikasyonu bizim veri hattımızda null çıkar
          (onların sonucunu bağımsız bir hat ile REPLİKE ederiz).
  P6: Büyüklük karşılaştırması: Bizim havuzlanmış etki, standardize edildiğinde
          (BMI-SD / osmolalite-SD) VA-01'in güven sınırının (~+0.02-0.03 SD) civarında
          ya da içinde kalır — yani iki sonuç sayısal olarak çelişmeyebilir; biri
          "küçük ama tespit edilebilir", öbürü "küçük etkiyi dışlayamayan null".

YORUM KURALI
  Etkin bileşen (2Na+Glu/18) eGFR+HbA1c+etnisite ayarlı, çift-sayımsız tam
  örneklemde null ise: VA-25'in "osmolalite -> BMI" pillar'ı vazopressin/osmotik
  vekili olarak SAVUNULAMAZ; makaledeki Eksen-2 dayanağı geri çekilmeli/yeniden
  çerçevelenmeli. Yalnızca BUN pozitifse: sinyal etkisiz bir ozmol (protein alımı/
  yağsız kütle) üzerinden; osmotik yorum yine savunulamaz.
============================================================================
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import istatistik as sm
import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
CIKTI = nh.KOK / "cikti"

DONGULER_BIOPRO = ["2005-2006", "2007-2008", "2009-2010", "2011-2012",
                   "2013-2014", "2015-2016", "2017-2018", "2017-Mar2020"]

satirlar = []


def egfr_ckdepi2021(scr, yas, kadin):
    k = np.where(kadin == 1, 0.7, 0.9)
    a = np.where(kadin == 1, -0.241, -0.302)
    return 142 * np.minimum(scr / k, 1) ** a * np.maximum(scr / k, 1) ** -1.200 \
        * 0.9938 ** yas * np.where(kadin == 1, 1.012, 1.0)


def hazirla(kanonik: bool, yas_ust: int, donguler: list[str]) -> pd.DataFrame:
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    df = vt[vt.DONGU.isin(donguler)].copy()
    if kanonik:
        df = df[df.KANONIK_SERI]
    df = df[(df.YAS >= 20) & (df.YAS <= yas_ust) & (df.GEBE != 1)]
    df = df[df.BMI.notna() & (df.BMI > 0) & df.W_MEC.notna() & (df.W_MEC > 0)]
    df = df[df.SODYUM.notna() & (df.SODYUM > 120) & (df.SODYUM < 160)]
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    df["EGFR"] = egfr_ckdepi2021(df.KREATININ, df.YAS, df.KADIN)
    df["ETKIN"] = 2 * df.SODYUM + df.GLUKOZ_RASTGELE / 18.0
    df["URE"] = df.BUN / 2.8
    for e in sorted(df.ETNIK.dropna().unique())[1:]:
        df[f"E_{int(e)}"] = (df.ETNIK == e).astype(float)
    return df


def fit(df, y, xs, etiket, ayar):
    kol = [y, "W_MEC", "KUME"] + xs + ayar
    d = df[kol].dropna()
    X = sm.add_constant(d[xs + ayar])
    m = sm.WLS(d[y].values, X, weights=d.W_MEC.values).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(d.KUME)[0]})
    ci = m.conf_int()
    w = d.W_MEC.values
    y_sd = np.sqrt(np.average((d[y] - np.average(d[y], weights=w)) ** 2, weights=w))
    for x in xs:
        x_sd = np.sqrt(np.average((d[x] - np.average(d[x], weights=w)) ** 2, weights=w))
        b = m.params[x]
        satirlar.append(dict(model=etiket, sonuc=y, terim=x, beta=b, se=m.bse[x], p=m.pvalues[x],
                             ci_alt=ci.loc[x, 0], ci_ust=ci.loc[x, 1], n=len(d),
                             x_sd=x_sd, y_sd=y_sd, std_beta=b * x_sd / y_sd))
        print(f"  {etiket:46s} {x:16s} β={b:+.4f} [{ci.loc[x,0]:+.4f},{ci.loc[x,1]:+.4f}] "
              f"p={m.pvalues[x]:.3g}  n={len(d):,}  std={b*x_sd/y_sd:+.4f}")


def main():
    temel = ["YAS", "KADIN", "EGFR", "HBA1C"]
    print("=" * 110)
    print("VA-25c · UZLAŞTIRMA (bizim VA-25 vs diğer ajanın VA-01)")
    print("=" * 110)

    # M0a — VA-25'in kendisi (çift sayım DAHİL), tam aralık
    d0 = hazirla(False, 74, DONGULER_BIOPRO)
    fit(d0, "BMI", ["OZMOLALITE"], "M0a VA-25 replikasyon (çift sayım dahil)", temel)

    # M0b — çift sayım kaldırıldı
    d1 = hazirla(True, 74, DONGULER_BIOPRO)
    fit(d1, "BMI", ["OZMOLALITE"], "M0b kanonik (çift sayımsız)", temel)

    # M1 — bileşenlere ayrıştırma
    fit(d1, "BMI", ["SODYUM", "GLUKOZ_RASTGELE", "BUN"], "M1 bileşenler (Na, Glu, BUN)", temel)
    fit(d1, "BMI", ["ETKIN", "URE"], "M1b etkin vs üre (VA-01 ayrıştırması)", temel)

    # M2 — etnisite eklendi
    etn = [c for c in d1.columns if c.startswith("E_")]
    fit(d1, "BMI", ["OZMOLALITE"], "M2 + etnisite", temel + etn)
    fit(d1, "BMI", ["ETKIN", "URE"], "M2b etkin/üre + etnisite", temel + etn)

    # M3 — 20-59
    d2 = hazirla(True, 59, DONGULER_BIOPRO)
    etn2 = [c for c in d2.columns if c.startswith("E_")]
    fit(d2, "BMI", ["OZMOLALITE"], "M3 20-59, + etnisite", temel + etn2)
    fit(d2, "BMI", ["ETKIN", "URE"], "M3b 20-59, etkin/üre + etnisite", temel + etn2)

    # M5/M6 — VA-01'in tam spesifikasyonu, döngü döngü (H ve J), bizim veri hattımızla
    for dng, ad in [("2013-2014", "H"), ("2017-2018", "J")]:
        dd = hazirla(False, 59, [dng])  # J = orijinal 2017-2018 (P_ değil), tek döngü, çift sayım yok
        etnd = [c for c in dd.columns if c.startswith("E_")]
        fit(dd, "BMI", ["ETKIN", "URE"], f"M5 VA-01 spec, BMI, döngü {ad}", temel + etnd)
        fit(dd, "DXA_YAG_PCT", ["ETKIN", "URE"], f"M6 VA-01 spec, DXA yağ%, döngü {ad}", temel + etnd)

    # M7 — DXA yağ% sonuç, tüm DXA'lı döngüler havuzlanmış, 20-59
    fit(d2, "DXA_YAG_PCT", ["OZMOLALITE"], "M7 DXA yağ%, havuz, 20-59", temel + etn2)
    fit(d2, "DXA_YAG_PCT", ["ETKIN", "URE"], "M7b DXA yağ%, etkin/üre, havuz", temel + etn2)

    # M8 — AYNI örneklemde BMI vs DXA yağ% (sonuç mu örneklem mi?)
    #   Ek öngörü (P7, sonuç görülmeden önce M7'yi gördükten sonra eklendi — bu yüzden
    #   K13 açısından "sonradan" işaretli): Aynı DXA'lı satırlarda BMI pozitif kalırsa
    #   ayrışmanın kaynağı SONUÇ (BMI yağsız kütleyi de içerir); BMI de null ise örneklem/güç.
    dx = d2[d2.DXA_YAG_PCT.notna()].copy()
    fit(dx, "BMI", ["OZMOLALITE"], "M8 AYNI DXA örneklemi, BMI", temel + etn2)
    fit(dx, "BMI", ["ETKIN", "URE"], "M8b AYNI DXA örneklemi, BMI, etkin/üre", temel + etn2)
    if "DXA_YAGSIZ_G" in dx.columns:
        dx["YAGSIZ_KG_M2"] = (dx.DXA_YAGSIZ_G / 1000.0) / (dx.BOY / 100.0) ** 2
        dx["YAG_KG_M2"] = (dx.DXA_YAG_G / 1000.0) / (dx.BOY / 100.0) ** 2
        fit(dx, "YAGSIZ_KG_M2", ["ETKIN", "URE"], "M8c yağsız kütle indeksi", temel + etn2)
        fit(dx, "YAG_KG_M2", ["ETKIN", "URE"], "M8d yağ kütle indeksi", temel + etn2)

    # M9 — cinsiyete göre (iddia 67'nin "kadınlarda daha güçlü" öncülünün doğrudan testi)
    #   Öngörü (P8): VA-01'in bulgusu gibi cinsiyet asimetrisi YOK.
    for c, cad in [(1.0, "kadın"), (0.0, "erkek")]:
        dc = d1[d1.KADIN == c]
        fit(dc, "BMI", ["OZMOLALITE"], f"M9 BMI, {cad} (20-74)", ["YAS", "EGFR", "HBA1C"] + etn)
        dxc = dx[dx.KADIN == c]
        fit(dxc, "DXA_YAG_PCT", ["OZMOLALITE"], f"M9b DXA yağ%, {cad} (20-59)", ["YAS", "EGFR", "HBA1C"] + etn2)

    # M10 — VA-25 §2b'nin Bolhuis (diyet sodyumu + kalori) modeli, ÇİFT SAYIMSIZ örneklemde
    #   (önceki §2b sonucu β=0.0312, p=0.019 çift sayımlı örneklemden hesaplanmıştı).
    #   Öngörü (P9): Noktasal tahmin benzer kalır, p büyür; sınırda anlamlılık kaybolabilir.
    from va25_vazopressin_osmolalite import diyet_yukle
    diy = diyet_yukle()
    dd1 = d1.merge(diy, on="SEQN", how="inner")
    dd1 = dd1[dd1.DR1TKCAL.notna() & (dd1.DR1TKCAL > 0) & dd1.DR1TSODI.notna()]
    fit(dd1, "BMI", ["OZMOLALITE", "DR1TSODI", "DR1TKCAL"], "M10 Bolhuis modeli, çift sayımsız (en katı)", temel)
    fit(dd1, "BMI", ["OZMOLALITE", "DR1TSODI", "DR1TKCAL"], "M10b Bolhuis modeli + etnisite", temel + etn)

    res = pd.DataFrame(satirlar)
    res.to_csv(CIKTI / "va25c_uzlastirma.csv", index=False)
    print(f"\nÇıktı: {CIKTI / 'va25c_uzlastirma.csv'}")

    # Çift sayım ölçeği
    print(f"\nÇift sayım ölçeği: M0a n={len(d0):,} vs M0b n={len(d1):,} "
          f"(fark {len(d0)-len(d1):,} = 2017-18 katılımcılarının ikinci kopyası)")


if __name__ == "__main__":
    main()
