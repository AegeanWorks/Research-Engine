"""
VA-02 · BMI DAĞILIMININ ŞEKLİ: RİJİT KAYMA MI, ŞEKİL DEĞİŞİMİ Mİ?
Obezite Mekanizma Projesi · Çelişki Ç-01'in testi

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI  (GUIDELINE §8 — veri işlenmeden yazıldı)
Tarih: 2026-09-21
============================================================================

SORU (S00.2 / Ç-01)
  Obezite artışı dağılımın rijit sağa kayması mı, yoksa şeklinin (çarpıklık,
  varyans) değişmesi mi? İki desen farklı mekanizma sınıfları ima eder:
    - Rijit kayma  -> herkesi benzer biçimde etkileyen ortak maruziyet
    - Şekil değişimi -> maruziyet ortak ama YANIT HETEROJEN (duyarlılık farkı)

ÇELİŞKİ
  Flegal & Troiano 2000 (ABD 1960-94): artan çarpıklık, üst kısım daha çok kayıyor
  eLife/NCD-RisC 2021 (global 1985-2016): ortalama kayması baskın, şekil ikincil

BİRİNCİL SONLANIM (tek, önceden belirlenmiş)
  R = Δ(95. yüzdelik) / Δ(50. yüzdelik)
  ilk döngü (1999-2000) ile son döngü arasında, cinsiyete göre ayrı.
    R ≈ 1  -> rijit kayma
    R > 1  -> üst kuyruk orantısız kayıyor (şekil değişimi)
    R < 1  -> alt kısım daha çok kayıyor

İKİNCİL SONLANIMLAR
  - Yüzdelikler (5/10/25/50/75/90/95) döngüye göre
  - Ağırlıklı ortalama, SD, çarpıklık, basıklık döngüye göre
  - SD ve çarpıklığın zaman eğilimi (ağırlıklı doğrusal regresyon)

POPÜLASYON
  Yetişkin 20-74 yaş (Tur 01 referansıyla aynı), gebeler hariç (RIDEXPRG==1)

AĞIRLIK VE TASARIM
  Muayene ağırlığı WTMEC2YR (2017-Mar2020 için WTMECPRP), tabaka SDMVSTRA,
  PSU SDMVPSU. Nokta tahminleri ağırlıklı; GA'lar tabakalı bootstrap (yaklaşık).

DURDURMA KURALI
  Tüm mevcut sürekli NHANES döngüleri işlenir. Sonuca göre döngü eklenip
  çıkarılmaz.

BİLİNEN SINIRLAMA — ÖNEMLİ
  Sürekli NHANES 1999'da başlar. Kırılma penceresi (1980-88) BU VERİDE YOK.
  Dolayısıyla bu analiz Ç-01'i yalnızca 1999 SONRASI için çözer; bu dönem
  eLife'ın (1985-2016) kapsamıyla örtüşür, Flegal & Troiano'nun (1960-94)
  dönemiyle örtüşmez. Kırılma dönemi için NHANES III (1988-94) ve öncesi
  ayrıca indirilmelidir -> VA-02b.

  ⚠ 2026-09-25 EKLENDİ (2026-09-25 tam doğrulama turunda bulunan
  yeniden-üretilebilirlik açığı — bkz. INDEX §6h): Bu betik önceden
  "2017-2018" ve "2017-Mar2020" (P_) döngülerinin İKİSİNİ BİRDEN taşıyordu.
  P_ dosyası 2017-2018 katılımcılarını ZATEN İÇERİR (farklı yeniden atanmış
  SEQN'lerle, bkz. VA-02f) — bu yüzden ikisini birlikte kullanmak ~%8 kişiyi
  çift sayıyordu. VA02-RAPOR.md §3'teki "düzeltilmiş" tablo bu çift saymayı
  gideriyordu ama düzeltme yalnızca ayrı bir betikte (va02f_mukerrer_kontrol.py)
  vardı ve CSV'ye kaydedilmiyordu — rapor doğruydu ama BU betik onu
  üretemiyordu. Aşağıdaki KANONIK filtre artık varsayılan: "2017-2018"
  satırları atılır, "2017-Mar2020" (P_, 2017-2018'i zaten içeren, daha uzun
  3.2 yıllık pencere) tutulur. Bu betiği yeniden çalıştırmak artık doğrudan
  raporun §3 tablosunu üretir.
============================================================================
"""

from __future__ import annotations

import numpy as np
import pandas as pd

import nhanes as nh

YUZDELIKLER = [5, 10, 25, 50, 75, 90, 95]
YAS_ALT, YAS_UST = 20, 74


# --------------------------------------------------------------------------- #
def veri_hazirla() -> pd.DataFrame:
    """BMX + DEMO birleştir, popülasyonu filtrele, ağırlık sütununu normalize et."""
    kayitlar = []
    for d in nh.DONGULER:
        bmx = nh.yukle("BMX", d)
        demo = nh.yukle("DEMO", d)
        if bmx is None or demo is None:
            print(f"  ! {d.ad}: BMX veya DEMO yok, atlanıyor")
            continue

        # ağırlık sütunu döngüye göre değişiyor
        agirlik_sut = next((c for c in ("WTMEC2YR", "WTMECPRP", "WTMEC4YR")
                            if c in demo.columns), None)
        if agirlik_sut is None:
            print(f"  ! {d.ad}: muayene ağırlığı bulunamadı, atlanıyor")
            continue

        sutunlar = ["SEQN", "RIAGENDR", "RIDAGEYR", agirlik_sut,
                    "SDMVSTRA", "SDMVPSU"]
        if "RIDEXPRG" in demo.columns:
            sutunlar.append("RIDEXPRG")

        m = bmx[["SEQN", "BMXBMI"]].merge(demo[sutunlar], on="SEQN", how="inner")
        m = m.rename(columns={agirlik_sut: "W"})
        m["DONGU"] = d.ad
        m["ORTA_NOKTA"] = d.orta_nokta
        m["AGIRLIK_SUT"] = agirlik_sut
        kayitlar.append(m)

    df = pd.concat(kayitlar, ignore_index=True)

    n0 = len(df)
    df = df[(df.RIDAGEYR >= YAS_ALT) & (df.RIDAGEYR <= YAS_UST)]
    n1 = len(df)
    if "RIDEXPRG" in df.columns:
        df = df[df.RIDEXPRG != 1]
    n2 = len(df)
    df = df[df.BMXBMI.notna() & df.W.notna() & (df.W > 0)]
    n3 = len(df)

    # ⚠ KANONIK dedüplikasyon (bkz. yukarıdaki 2026-09-25 notu / VA-02f):
    # "2017-Mar2020" (P_) dosyası "2017-2018" katılımcılarını zaten içerir,
    # farklı yeniden atanmış SEQN ile. İkisini birlikte tutmak çift sayar.
    n_mukerrer = int((df.DONGU == "2017-2018").sum())
    df = df[df.DONGU != "2017-2018"]
    n4 = len(df)

    print(f"\nFiltreleme: {n0} -> yaş {YAS_ALT}-{YAS_UST}: {n1} "
          f"-> gebe hariç: {n2} -> BMI+ağırlık geçerli: {n3} "
          f"-> KANONIK (2017-2018 çıkarıldı, P_ tutuldu, -{n_mukerrer}): {n4}")
    return df


# --------------------------------------------------------------------------- #
def dongu_ozeti(df: pd.DataFrame) -> pd.DataFrame:
    """Döngü × cinsiyet için ağırlıklı dağılım ölçüleri."""
    satirlar = []
    for (dongu, cins), g in df.groupby(["DONGU", "RIAGENDR"], observed=True):
        x, w = g.BMXBMI.values, g.W.values
        yuzd = nh.agirlikli_yuzdelik(x, w, [p / 100 for p in YUZDELIKLER])
        satir = {
            "dongu": dongu,
            "orta_nokta": g.ORTA_NOKTA.iloc[0],
            "cinsiyet": "Erkek" if cins == 1 else "Kadın",
            "n": len(g),
            "ortalama": nh.agirlikli_ortalama(x, w),
            "sd": np.sqrt(nh.agirlikli_moment(x, w, 2)),
            "carpiklik": nh.agirlikli_moment(x, w, 3),
            "basiklik": nh.agirlikli_moment(x, w, 4),
        }
        satir.update({f"p{p}": v for p, v in zip(YUZDELIKLER, yuzd)})
        satirlar.append(satir)
    out = pd.DataFrame(satirlar).sort_values(["cinsiyet", "orta_nokta"])
    return out.reset_index(drop=True)


def birincil_sonlanim(ozet: pd.DataFrame) -> pd.DataFrame:
    """R = Δp95 / Δp50, ilk ve son döngü arasında."""
    satirlar = []
    for cins, g in ozet.groupby("cinsiyet", observed=True):
        g = g.sort_values("orta_nokta")
        ilk, son = g.iloc[0], g.iloc[-1]
        d50 = son.p50 - ilk.p50
        d95 = son.p95 - ilk.p95
        d5 = son.p5 - ilk.p5
        satirlar.append({
            "cinsiyet": cins,
            "ilk_dongu": ilk.dongu, "son_dongu": son.dongu,
            "p5_ilk": ilk.p5, "p5_son": son.p5, "delta_p5": d5,
            "p50_ilk": ilk.p50, "p50_son": son.p50, "delta_p50": d50,
            "p95_ilk": ilk.p95, "p95_son": son.p95, "delta_p95": d95,
            "R_95_50": d95 / d50 if d50 else np.nan,
            "R_5_50": d5 / d50 if d50 else np.nan,
            "sd_ilk": ilk.sd, "sd_son": son.sd, "delta_sd": son.sd - ilk.sd,
            "carpiklik_ilk": ilk.carpiklik, "carpiklik_son": son.carpiklik,
            "delta_carpiklik": son.carpiklik - ilk.carpiklik,
        })
    return pd.DataFrame(satirlar)


def zaman_egilimi(ozet: pd.DataFrame) -> pd.DataFrame:
    """SD, çarpıklık ve yüzdeliklerin yıla göre doğrusal eğilimi.

    ⚠ 2026-09-26: döngü örneklem büyüklüğüyle (n) AĞIRLIKLI EKK — düzeltmeden
    önce burada düz OLS vardı ve va02f_mukerrer_kontrol.py'nin (raporun §3
    tablosunun gerçek kaynağı) n-ağırlıklı sonucundan küçük ama gerçek farklarla
    ayrılıyordu (ör. erkek p95: 2.067 düz-OLS vs 2.090 n-ağırlıklı). Rapor
    n-ağırlıklı sonucu kullanıyor; bu düzeltme iki betiği aynı yönteme getirir.
    """
    import istatistik as sm   # statsmodels.api engelleniyor — bkz. istatistik.py
    satirlar = []
    hedefler = ["ortalama", "sd", "carpiklik", "basiklik"] + [f"p{p}" for p in YUZDELIKLER]
    for cins, g in ozet.groupby("cinsiyet", observed=True):
        X = sm.add_constant(g.orta_nokta.values.astype(float))
        w = g.n.values.astype(float)
        for h in hedefler:
            y = g[h].values.astype(float)
            mdl = sm.WLS(y, X, weights=w).fit()
            satirlar.append({
                "cinsiyet": cins, "olcu": h,
                "egim_yil": mdl.params[1],
                "egim_10yil": mdl.params[1] * 10,
                "p": mdl.pvalues[1],
                "r2": mdl.rsquared,
            })
    return pd.DataFrame(satirlar)


# --------------------------------------------------------------------------- #
def main() -> None:
    print("=" * 78)
    print("VA-02 · BMI DAĞILIM ŞEKLİ ANALİZİ")
    print("=" * 78)

    df = veri_hazirla()

    print("\nDöngü başına örneklem (20-74 yaş, gebe hariç):")
    print(df.groupby("DONGU", observed=True).size().to_string())

    ozet = dongu_ozeti(df)
    ozet.to_csv(nh.CIKTI / "va02_dongu_ozeti.csv", index=False, encoding="utf-8")

    print("\n" + "=" * 78)
    print("YÜZDELİKLER (ağırlıklı, BMI)")
    print("=" * 78)
    gost = ozet[["cinsiyet", "dongu", "n"] + [f"p{p}" for p in YUZDELIKLER]]
    print(gost.to_string(index=False, float_format=lambda v: f"{v:7.2f}"))

    print("\n" + "=" * 78)
    print("DAĞILIM ÖLÇÜLERİ")
    print("=" * 78)
    gost2 = ozet[["cinsiyet", "dongu", "ortalama", "sd", "carpiklik", "basiklik"]]
    print(gost2.to_string(index=False, float_format=lambda v: f"{v:8.3f}"))

    bir = birincil_sonlanim(ozet)
    bir.to_csv(nh.CIKTI / "va02_birincil_sonlanim.csv", index=False, encoding="utf-8")

    print("\n" + "=" * 78)
    print("BİRİNCİL SONLANIM:  R = Δp95 / Δp50")
    print("=" * 78)
    for _, r in bir.iterrows():
        print(f"\n{r.cinsiyet}  ({r.ilk_dongu} -> {r.son_dongu})")
        print(f"  p5 : {r.p5_ilk:6.2f} -> {r.p5_son:6.2f}   Δ = {r.delta_p5:+6.2f}")
        print(f"  p50: {r.p50_ilk:6.2f} -> {r.p50_son:6.2f}   Δ = {r.delta_p50:+6.2f}")
        print(f"  p95: {r.p95_ilk:6.2f} -> {r.p95_son:6.2f}   Δ = {r.delta_p95:+6.2f}")
        print(f"  --> R(95/50) = {r.R_95_50:5.2f}    R(5/50) = {r.R_5_50:5.2f}")
        print(f"      SD  {r.sd_ilk:5.2f} -> {r.sd_son:5.2f}  (Δ {r.delta_sd:+5.2f})")
        print(f"      Çarpıklık {r.carpiklik_ilk:5.3f} -> {r.carpiklik_son:5.3f} "
              f"(Δ {r.delta_carpiklik:+5.3f})")

    egilim = zaman_egilimi(ozet)
    egilim.to_csv(nh.CIKTI / "va02_zaman_egilimi.csv", index=False, encoding="utf-8")

    print("\n" + "=" * 78)
    print("ZAMAN EĞİLİMİ (10 yıl başına değişim, döngü n ile ağırlıklı EKK)")
    print("=" * 78)
    print(egilim.to_string(index=False, float_format=lambda v: f"{v:9.4f}"))

    print(f"\nÇıktılar: {nh.CIKTI}")


if __name__ == "__main__":
    main()
