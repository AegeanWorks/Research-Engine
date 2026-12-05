"""
VA-17b · NİASİN FORTİFİKASYONU (H34): KENDİ VERİMİZLE Z1 VE Z4 TESTİ
NHANES diyet geri çağırma 1999-2023

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI  (GUIDELINE §8 — sonuç değerlerine
bakılmadan yazıldı; yalnızca değişken ADLARI keşfedildi)  Tarih: 2026-09-23
============================================================================

BAĞLAM ([Tur 17](../../01_SORULAR/tur-17-B-vitamin-fortifikasyon-LCN2-gravitostat.md), H34)
  Zhou SS (WJG 2010): ABD'de zorunlu niasin fortifikasyonu (1941) sonrası kişi
  başı niasin tüketimi İKİYE KATLANDI; çocuk obezitesi niasini 10 yıl gecikmeyle
  izledi. Mekanizma güçlü (NNMT, Nature 2014). AMA Z5 ters: NAD+ öncülü
  meta-analizi BMI'ı -0.19 kg/m2 DÜŞÜRÜYOR.
  H34'ün envanterdeki Z4 hanesi "±", Z1 hanesi ikincil kaynağa dayanıyor.
  INDEX kural 4: hesaplanabiliyorsa alıntılama, HESAPLA.

----------------------------------------------------------------------------
BİRİNCİL SONLANIM (tek)
----------------------------------------------------------------------------
  Enerjiye göre düzeltilmiş niasin yoğunluğunun (mg / 1000 kcal) 2003 -> 2023
  seküler eğilimi. Model:
      ln(niasin yogunluk) ~ YIL10 + yas + cinsiyet + etnik
      WLS, diyet ağırlığı, PSU-kümeli robust SE.

  YORUM KURALI (önceden yazıldı):
    H34, obezitenin artmaya devam ettiği dönemde maruziyetin de yüksek ve
    EN AZINDAN AZALMIYOR olmasını gerektirir.
      • Eğilim >= 0 ve anlamlı        -> Z1 modern pencerede DESTEKLENDİ
      • Eğilim ~ 0 (GA sıfırı kapsar) -> Z1 nötr; hipotez ne güçlenir ne zayıflar
      • Eğilim < 0 ve anlamlı         -> H34, H03'ün (tatlandırıcı) düştüğü
                                         tuzağa düşer: maruziyet azalırken
                                         sonuç artıyor -> Z1/Z5 HASARLI

----------------------------------------------------------------------------
İKİNCİL 1 — Z4 DOZ-YANIT
----------------------------------------------------------------------------
  BMI ~ niasin yoğunluğu (beşlik dilimler + sürekli), enerji/yaş/cinsiyet/
  etnik/yoksulluk düzeltmeli.

  ⚠ ASİMETRİK YORUM KURALI (önceden yazıldı — bu test tek yönlü bilgi verir):
    Obez bireyler enerji alımını SİSTEMATİK OLARAK EKSİK BİLDİRİR. Bu, ölçülen
    alımı obezlerde aşağı çeker. Dolayısıyla NEGATİF ilişki BEKLENEN ARTEFAKT
    YÖNÜDÜR ve H34 ALEYHİNE KANIT SAYILMAZ.
    Yalnızca POZİTİF ve tekdüze bir gradyan destek sayılır.

----------------------------------------------------------------------------
İKİNCİL 2 — ÖZGÜLLÜK (K5 aleyhte testi; bu turun en keskin testi)
----------------------------------------------------------------------------
  Tiamin (VB1), riboflavin (VB2) ve SENTETİK FOLİK ASİT (FA) aynı zenginleştirilmiş
  una SABİT ORANDA katılır. Folik asit özellikle değerlidir: doğal folattan
  (FOLA) ayrı ölçülür ve neredeyse tamamen fortifikasyon+takviye kaynaklıdır,
  yani "zenginleştirilmiş tahıl alımı"nın özgül vekilidir.

  Eğer niasinin hem seküler eğilimi hem BMI ilişkisi tiamin/riboflavin/folik
  asitten AYIRT EDİLEMİYORSA, sinyal niasine özgü değildir; ortak neden
  "zenginleştirilmiş tahıl tüketimi"dir ve Zhou'nun niasin-özgül mekanizması
  bu veriden destek ALMAZ.

  ÖNGÖRÜM (K13, şimdi yazıldı): Dördü birlikte hareket edecek, çünkü aynı una
  aynı anda katılıyorlar. Yani niasin özgüllüğü BULUNAMAYACAK.

----------------------------------------------------------------------------
İKİNCİL 3 — TAKVİYE YÜKÜ
----------------------------------------------------------------------------
  DSQTNIAC (2007+): takviyeden gelen niasin. Toplam = diyet + takviye.
  UL = 35 mg/gün (nikotinik asit). Toplam alımı UL'yi aşanların ağırlıklı oranı.

----------------------------------------------------------------------------
POPÜLASYON
----------------------------------------------------------------------------
  20-74 yaş, gebe hariç, geçerli BMI + geçerli diyet geri çağırma (DR1DRSTZ==1
  veya DRDDRSTZ==1 "güvenilir ve tam"), KCAL > 0.

----------------------------------------------------------------------------
AĞIRLIK VE TASARIM
----------------------------------------------------------------------------
  Diyet 1. gün ağırlığı WTDRD1 (2017-Mar2020 için WTDRD1PP) — MEC ağırlığı DEĞİL.
  2017-Mar2020 ağırlığı 3.2 yıllıktır; 2 yıllık tabana getirmek için /1.6
  ölçeklenir (belgelenmiş karar). Tabaka SDMVSTRA, PSU SDMVPSU.
  KANONIK_SERI filtresi uygulanır (2017-2018, P_ ile çakışır — VA-02f).

----------------------------------------------------------------------------
BİLİNEN SINIRLAMALAR (önceden yazıldı)
----------------------------------------------------------------------------
  1. 24 saatlik geri çağırma = öz-bildirim (D3z). Tek gün; kişi-içi değişkenlik
     yüksek. Grup ortalamaları için kabul edilebilir, birey sıralaması için zayıf.
  2. ⚠ YÖNTEM KIRILMASI: 1999-2002 (DRXTOT) AMPM ÖNCESİ metodolojiyi kullanır;
     USDA Automated Multiple-Pass Method 2002'de devreye girdi. Bu, INDEX §4.4'teki
     "analizör çağları" tuzağının diyet karşılığıdır.
     -> BİRİNCİL ANALİZ 2003-2023 İLE SINIRLI. 1999-2002 AYRI raporlanır, HAVUZLANMAZ.
  3. DR1TNIAC ÖNCEDEN OLUŞMUŞ niasindir (mg); triptofandan dönüşen niasin
     eşdeğerlerini İÇERMEZ.
  4. Kesitsel; nedensellik yok.
  5. Fortifikasyon 1941'de başladı; NHANES 1999'da. Bu veri 1941 kırılmasını
     TEST EDEMEZ — yalnızca modern pencerede maruziyetin yönünü verir.
============================================================================
"""
from __future__ import annotations

import numpy as np
import pandas as pd
import istatistik as sm   # statsmodels.api engelleniyor — bkz. istatistik.py

import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
YAS_ALT, YAS_UST = 20, 74
UL_NIASIN = 35.0          # mg/gün, nikotinik asit üst sınırı

# Besin -> (1999-2002 adı, 2003+ adı)
BESIN = {
    "NIASIN":  ("DRXTNIAC", "DR1TNIAC"),
    "TIAMIN":  ("DRXTVB1",  "DR1TVB1"),
    "RIBOFLV": ("DRXTVB2",  "DR1TVB2"),
    "FOLIKAS": ("DRXTFA",   "DR1TFA"),      # SENTETİK folik asit (fortifikasyon vekili)
    "FOLAT":   ("DRXTFOLA", "DR1TFOLA"),    # toplam folat (doğal dahil) — kontrast
    "KCAL":    ("DRXTKCAL", "DR1TKCAL"),
}


def diyet_yukle() -> pd.DataFrame:
    """Tüm döngüler için diyet 1. gün toplamlarını tek tabloda toplar."""
    parcalar = []
    for d in nh.DONGULER:
        eski = d.ad in ("1999-2000", "2001-2002")
        temel = "DRXTOT" if eski else "DR1TOT"
        df = nh.yukle(temel, d)
        if df is None:
            print(f"  {d.ad:14s} — dosya yok")
            continue
        idx = 0 if eski else 1
        kol = {"SEQN": "SEQN"}
        for yeni, adlar in BESIN.items():
            ham = adlar[idx]
            if ham in df.columns:
                kol[ham] = yeni
        # ağırlık
        for w in ("WTDRD1PP", "WTDRD1"):
            if w in df.columns:
                kol[w] = "W_DIYET"
                break
        # geri çağırma durumu
        for s in ("DR1DRSTZ", "DRDDRSTZ", "DRXDRSTZ"):
            if s in df.columns:
                kol[s] = "DURUM"
                break
        out = df[[c for c in kol if c in df.columns]].rename(columns=kol)
        out["DONGU"] = d.ad
        out["ORTA_NOKTA"] = d.orta_nokta
        out["AMPM"] = not eski
        # 3.2 yıllık ağırlığı 2 yıllık tabana getir
        if d.ad == "2017-Mar2020" and "W_DIYET" in out.columns:
            out["W_DIYET"] = out["W_DIYET"] / 1.6
        eksik = [k for k in BESIN if k not in out.columns]
        print(f"  {d.ad:14s} n={len(out):6d}  eksik: {eksik if eksik else '—'}")
        parcalar.append(out)
    return pd.concat(parcalar, ignore_index=True)


def takviye_yukle() -> pd.DataFrame:
    parcalar = []
    for d in nh.DONGULER:
        df = nh.yukle("DSQTOT", d)
        if df is None or "DSQTNIAC" not in df.columns:
            continue
        parcalar.append(df[["SEQN", "DSQTNIAC"]].rename(columns={"DSQTNIAC": "NIASIN_TAK"}))
    return pd.concat(parcalar, ignore_index=True) if parcalar else pd.DataFrame(columns=["SEQN", "NIASIN_TAK"])


def model(d: pd.DataFrame, y: str, kolonlar: list[str], log: bool = True):
    X = d[kolonlar].copy()
    X = pd.concat([X, pd.get_dummies(d.ETNIK.astype(int), prefix="E", drop_first=True).astype(float)], axis=1)
    if "KADIN" in X.columns and X.KADIN.nunique() < 2:
        X = X.drop(columns=["KADIN"])
    yv = np.log(d[y]) if log else d[y]
    return sm.WLS(yv, sm.add_constant(X), weights=d.W_DIYET).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(d.KUME)[0]})


def main():
    print("=" * 78); print("VA-17b · NİASİN (H34) — Z1 VE Z4"); print("=" * 78)

    print("\nDiyet dosyaları:")
    diy = diyet_yukle()
    tak = takviye_yukle()

    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet",
                         columns=["SEQN", "DONGU", "BMI", "YAS", "CINSIYET", "GEBE",
                                  "ETNIK", "YOKSULLUK_ORANI", "TABAKA", "PSU", "KANONIK_SERI"])
    df = vt.merge(diy.drop(columns=["DONGU"]), on="SEQN", how="inner")

    n0 = len(df)
    df = df[df.KANONIK_SERI]
    df = df[(df.YAS >= YAS_ALT) & (df.YAS <= YAS_UST) & (df.GEBE != 1)
            & df.BMI.notna() & df.KCAL.notna() & (df.KCAL > 0)
            & df.NIASIN.notna() & df.W_DIYET.notna() & (df.W_DIYET > 0)]
    # ⚠ Geri çağırma durum değişkeni döngüye göre değişiyor VE 1999-2000'de HİÇ YOK:
    #      1999-2000 : (yok)        2001-2002 : DRDDRSTZ        2003+ : DR1DRSTZ
    #   `DURUM == 1` doğrudan uygulanırsa 1999-2000 SESSİZCE tamamen silinir.
    #   Durumu olmayan döngüler elenmez, bayraklanır.
    if "DURUM" in df.columns:
        df["DURUM_VAR"] = df.DURUM.notna()
        df = df[(df.DURUM == 1) | (~df.DURUM_VAR)]  # güvenilir+tam, VEYA durum değişkeni yok
        atlanan = df.loc[~df.DURUM_VAR, "DONGU"].unique()
        if len(atlanan):
            print(f"  ⚠ Geri çağırma durum değişkeni olmayan döngü(ler): {list(atlanan)} "
                  f"— elenmedi, taranmadı olarak işaretlendi")
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    df["YIL10"] = (df.ORTA_NOKTA - 2003.5) / 10

    # yoğunluklar: mg (veya µg) / 1000 kcal
    for b in ("NIASIN", "TIAMIN", "RIBOFLV", "FOLIKAS", "FOLAT"):
        if b in df.columns:
            df[f"{b}_YOG"] = df[b] / df.KCAL * 1000.0
    df = df[df.NIASIN_YOG > 0]
    print(f"\nAnalitik n: {len(df)}  (ham eşleşme {n0})")

    # ---------------- döngü serisi (göz denetimi) ---------------- #
    print("\n" + "=" * 78)
    print("DÖNGÜ SERİSİ — ağırlıklı ortalama (⚠ 1999-2002 AMPM ÖNCESİ, havuzlanmaz)")
    print("=" * 78)
    print(f"  {'döngü':14s} {'n':>6s} {'kcal':>7s} {'niasin':>8s} {'niasin/1000':>12s} "
          f"{'tiamin/1k':>10s} {'ribo/1k':>9s} {'folikasit/1k':>13s}")
    for (d, mid), g in df.groupby(["DONGU", "ORTA_NOKTA"], observed=True):
        f = nh.agirlikli_ortalama(g.FOLIKAS_YOG.dropna(), g.loc[g.FOLIKAS_YOG.notna(), "W_DIYET"]) \
            if "FOLIKAS_YOG" in g and g.FOLIKAS_YOG.notna().any() else float("nan")
        bayrak = "" if g.AMPM.iloc[0] else "  ⚠pre-AMPM"
        print(f"  {d:14s} {len(g):6d} {nh.agirlikli_ortalama(g.KCAL, g.W_DIYET):7.0f} "
              f"{nh.agirlikli_ortalama(g.NIASIN, g.W_DIYET):8.2f} "
              f"{nh.agirlikli_ortalama(g.NIASIN_YOG, g.W_DIYET):12.2f} "
              f"{nh.agirlikli_ortalama(g.TIAMIN_YOG, g.W_DIYET):10.3f} "
              f"{nh.agirlikli_ortalama(g.RIBOFLV_YOG, g.W_DIYET):9.3f} "
              f"{f:13.1f}{bayrak}")

    ana = df[df.ORTA_NOKTA >= 2003].copy()       # BİRİNCİL pencere
    print(f"\nBirincil pencere (2003-2023): n={len(ana)}")

    # ---------------- BİRİNCİL ---------------- #
    print("\n" + "=" * 78); print("BİRİNCİL — niasin yoğunluğunun seküler eğilimi (2003-2023)"); print("=" * 78)
    d = ana[["NIASIN_YOG", "W_DIYET", "KUME", "ETNIK", "YIL10", "YAS", "KADIN"]].dropna()
    m = model(d, "NIASIN_YOG", ["YIL10", "YAS", "KADIN"])
    b = m.params["YIL10"]; lo, hi = m.conf_int().loc["YIL10"]
    print(f"  n={len(d)}   eğilim = {(np.exp(b) - 1) * 100:+.2f} % / 10 yıl   "
          f"[{(np.exp(lo) - 1) * 100:+.2f}, {(np.exp(hi) - 1) * 100:+.2f}]   p={m.pvalues['YIL10']:.4f}")

    # ---------------- İKİNCİL 2 — özgüllük ---------------- #
    print("\n" + "=" * 78); print("İKİNCİL 2 — ÖZGÜLLÜK: aynı una katılan diğer vitaminler"); print("=" * 78)
    print(f"  {'besin':12s} {'seküler %/10yıl':>16s} {'p':>9s} {'BMI katsayısı':>15s} {'p':>9s}")
    sonuc = []
    for b_ad in ("NIASIN", "TIAMIN", "RIBOFLV", "FOLIKAS", "FOLAT"):
        k = f"{b_ad}_YOG"
        if k not in ana.columns or ana[k].notna().sum() < 500:
            continue
        d1 = ana[[k, "W_DIYET", "KUME", "ETNIK", "YIL10", "YAS", "KADIN"]].dropna()
        d1 = d1[d1[k] > 0]
        m1 = model(d1, k, ["YIL10", "YAS", "KADIN"])
        d2 = ana[["BMI", k, "W_DIYET", "KUME", "ETNIK", "KCAL", "YAS", "KADIN", "YOKSULLUK_ORANI"]].dropna()
        d2 = d2[d2[k] > 0]
        d2["LOG_BESIN"] = np.log(d2[k]); d2["LOG_KCAL"] = np.log(d2.KCAL)
        m2 = model(d2, "BMI", ["LOG_BESIN", "LOG_KCAL", "YAS", "KADIN", "YOKSULLUK_ORANI"], log=False)
        print(f"  {b_ad:12s} {(np.exp(m1.params['YIL10']) - 1) * 100:+16.2f} {m1.pvalues['YIL10']:9.4f} "
              f"{m2.params['LOG_BESIN']:+15.3f} {m2.pvalues['LOG_BESIN']:9.4f}")
        sonuc.append({"besin": b_ad, "sekuler_pct_10yil": (np.exp(m1.params["YIL10"]) - 1) * 100,
                      "sekuler_p": m1.pvalues["YIL10"], "bmi_katsayi": m2.params["LOG_BESIN"],
                      "bmi_p": m2.pvalues["LOG_BESIN"], "n": len(d2)})
    print("\n  Yorum: katsayılar birbirine yakınsa sinyal niasine ÖZGÜ DEĞİLDİR")
    print("  (ortak neden = zenginleştirilmiş tahıl alımı). Bkz. plan İkincil 2.")

    # ---------------- İKİNCİL 1 — doz-yanıt ---------------- #
    print("\n" + "=" * 78); print("İKİNCİL 1 — Z4 doz-yanıt: BMI × niasin yoğunluğu beşlikleri"); print("=" * 78)
    q = nh.agirlikli_yuzdelik
    kes = [float(q(ana.NIASIN_YOG.values, ana.W_DIYET.values, p)) for p in (.2, .4, .6, .8)]
    ana["DILIM"] = np.digitize(ana.NIASIN_YOG, kes) + 1
    print(f"  {'dilim':>6s} {'n':>6s} {'niasin/1000kcal':>16s} {'ağ. BMI':>9s} {'ağ. kcal':>9s}")
    for dl, g in ana.groupby("DILIM"):
        print(f"  {dl:6d} {len(g):6d} {nh.agirlikli_ortalama(g.NIASIN_YOG, g.W_DIYET):16.2f} "
              f"{nh.agirlikli_ortalama(g.BMI, g.W_DIYET):9.2f} "
              f"{nh.agirlikli_ortalama(g.KCAL, g.W_DIYET):9.0f}")
    print("\n  ⚠ Asimetrik yorum kuralı geçerli: negatif ilişki BEKLENEN artefakt yönüdür")
    print("     (obezlerde eksik bildirim) ve H34 aleyhine kanıt SAYILMAZ.")

    # ---------------- İKİNCİL 3 — takviye ---------------- #
    if len(tak):
        print("\n" + "=" * 78); print(f"İKİNCİL 3 — takviye yükü ve UL ({UL_NIASIN:.0f} mg/gün) aşımı"); print("=" * 78)
        t = ana.merge(tak, on="SEQN", how="left")
        t["NIASIN_TAK"] = t.NIASIN_TAK.fillna(0.0)
        t["NIASIN_TOP"] = t.NIASIN + t.NIASIN_TAK
        v = t[t.ORTA_NOKTA >= 2007]
        if len(v):
            wt = v.W_DIYET
            print(f"  n={len(v)} (2007+)")
            print(f"  yalnız diyet        ağ. ort = {nh.agirlikli_ortalama(v.NIASIN, wt):6.2f} mg/gün")
            print(f"  diyet + takviye     ağ. ort = {nh.agirlikli_ortalama(v.NIASIN_TOP, wt):6.2f} mg/gün")
            print(f"  takviye alan oranı          = %{100 * wt[v.NIASIN_TAK > 0].sum() / wt.sum():.1f}")
            print(f"  TOPLAM > UL ({UL_NIASIN:.0f} mg) oranı   = %{100 * wt[v.NIASIN_TOP > UL_NIASIN].sum() / wt.sum():.1f}")
            print(f"  DİYETLE > UL oranı          = %{100 * wt[v.NIASIN > UL_NIASIN].sum() / wt.sum():.1f}")

    pd.DataFrame(sonuc).to_csv(nh.CIKTI / "va17b_ozgulluk.csv", index=False, encoding="utf-8")
    print(f"\nÇıktı: {nh.CIKTI / 'va17b_ozgulluk.csv'}")


if __name__ == "__main__":
    main()
