"""
VA-17e · TRİPTOFANDAN NİASİN EŞDEĞERİ: TOPLAM MARUZİYET (H34)
NHANES diyet geri çağırma 2003-2023

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI (GUIDELINE §8 — sonuç değerlerine
bakılmadan yazıldı)  Tarih: 2026-09-25
============================================================================

BAĞLAM ([VA17-RAPOR §8](../VA17-RAPOR.md), VA-17e maddesi)
  VA-17b'nin sınırlama 4'ü: DR1TNIAC YALNIZCA ÖNCEDEN OLUŞMUŞ (preformed)
  niasindir; vücudun triptofandan endojen olarak ürettiği niasin eşdeğerini
  İÇERMEZ. IOM/FNB standardı: 60 mg triptofan = 1 mg niasin eşdeğeri (NE).
  Açık soru: preformed niasinin seküler eğilimine (+1.57%/10yıl, VA-17b)
  triptofan-kaynaklı NE eklenince sonuç DEĞİŞİYOR MU?

  ⚠ VERİ AÇIĞI — kod yazılmadan ÖNCE keşfedildi (CDC DR1TOT_J.htm kodbook
  incelendi, 2026-09-25): NHANES Toplam Besin Öğesi dosyaları (DR1TOT/DR2TOT,
  "64 besin öğesi/gıda bileşeni") amino asit düzeyinde VERİ TAŞIMAZ.
  DR1TTRP diye bir değişken YOK. Bu, VA-17e'nin özgün tasarımının (doğrudan
  triptofan alımını çekmek) NHANES ile YAPILAMAYACAĞI anlamına gelir.

  DOLAYLI YOL: Toplam protein alımı (DR1TPROT, zaten VA-18/H04'te kullanılan
  bir değişken) zaten ölçülüyor. Karışık (mixed) bir diyette triptofan,
  proteinin kütlece yaklaşık %0.7-1.4'üdür (kaynaklar arası aralık; tek bir
  kesin sayı yok — Friedman 2018 derlemesi ve USDA amino asit verisi
  taranarak bulundu). Bu ORAN'la protein alımından triptofan TAHMİN edilebilir
  ve niacin eşdeğerine çevrilebilir. **Bu bir vekil hesaptır, doğrudan ölçüm
  DEĞİLDİR** — E kodu bu yüzden E2 (dolaylı), D3 (kesitsel/seküler tahmin).

----------------------------------------------------------------------------
BİRİNCİL SONLANIM (tek)
----------------------------------------------------------------------------
  TOPLAM_NE = DR1TNIAC (preformed, mg) + PROTEIN_g * ORAN / 60
  Üç ORAN duyarlılık sınırıyla: 0.007 (alt), 0.010 (orta), 0.014 (üst).
  Enerjiye göre düzeltilmiş TOPLAM_NE yoğunluğunun (mg NE / 1000 kcal)
  2003 -> 2023 seküler eğilimi, VA-17b ile AYNI model:
      ln(NE yogunluk) ~ YIL10 + yas + cinsiyet + etnik
      WLS, diyet ağırlığı, PSU-kümeli robust SE.

  YORUM KURALI (önceden yazıldı):
    VA-17b'nin preformed-niasin eğilimi +1.57%/10yıl [0.00, 3.16] idi (p=0.0499,
    sınırda anlamlı). Triptofan eklenince:
      • Eğilim büyüklüğü ve GA genişliği ÖNEMLİ ÖLÇÜDE DEĞİŞMEZSE
        -> preformed niasin zaten toplam sinyalin baskın kaynağıdır,
           VA-17b'nin sonucu SAĞLAMDIR, triptofan boyutu ihmal edilebilir.
      • Eğilim YÖNÜ TERSİNE DÖNER veya ANLAMLILIK KAYBOLURSA
        -> preformed niasin trendı toplam maruziyeti YANLIŞ TEMSİL EDİYORDU,
           VA-17b'nin Z1 sonucu triptofan katkısıyla NİTELENDİRİLMELİDİR.
    Protein oranının 1999-2023 arası SABİT kaldığı zaten bilindiği için
    (VA-18, H04: %15.2-16.1 arası, p=0.31) -> ÖNGÖRÜM (K13): triptofan-NE
    katkısının seküler eğilimi de KÜÇÜK VE NİASİNİNKİNDEN FARKLI OLACAK,
    çünkü toplam protein GRAMI enerjiyle birlikte hafif düşüyor (VA-18: −1.4
    g/10yıl) — bu, TOPLAM_NE eğilimini preformed-niasin eğiliminden hafifçe
    AŞAĞI çekebilir ama yönü DEĞİŞTİRMEZ.

----------------------------------------------------------------------------
POPÜLASYON / AĞIRLIK / TASARIM
----------------------------------------------------------------------------
  VA-17b ile BİREBİR AYNI: 20-74 yaş, gebe hariç, KCAL>0, W_DIYET (WTDRD1,
  2017-Mar2020 için /1.6), KANONIK_SERI, birincil pencere 2003-2023
  (1999-2002 AMPM-öncesi, havuzlanmaz).

----------------------------------------------------------------------------
BİLİNEN SINIRLAMALAR (önceden yazıldı)
----------------------------------------------------------------------------
  1. Triptofan/protein oranı TEK BİR SABİT SAYI DEĞİL — gıda kaynağına göre
     değişir (hayvansal protein genelde daha yüksek). Popülasyon ortalaması
     için sabit oran kullanmak, diyet kompozisyonu ZAMAN İÇİNDE DEĞİŞTİYSE
     (örn. bitkisel proteine kayış) sistematik hata üretir — bu test
     EDİLMEDİ.
  2. Triptofanın bir kısmı proteine, nörotransmitter sentezine (serotonin)
     ve diğer yollara gider; %100'ü niasin sentezine girmez. 60:1 oranı
     zaten bunu hesaba katan bir DENGE sabitidir (IOM/FNB), ek düzeltme
     yapılmadı.
  3. Bu VEKİL bir hesaptır. Doğrudan ölçülen DR1TTRP olmadığı için sonuç
     VA-17b'nin doğrudan-ölçüm kalitesinde DEĞİLDİR (D3/E1 değil, D3/E2).
  4. Kesitsel; nedensellik yok.
============================================================================
"""
from __future__ import annotations

import numpy as np
import pandas as pd
import istatistik as sm   # statsmodels.api engelleniyor — bkz. istatistik.py

import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
YAS_ALT, YAS_UST = 20, 74
TRP_NIASIN_ORAN = 60.0   # mg triptofan -> 1 mg niasin eşdeğeri (IOM/FNB)
ORANLAR = {"alt": 0.007, "orta": 0.010, "ust": 0.014}   # g triptofan / g protein

BESIN = {
    "NIASIN":  ("DRXTNIAC", "DR1TNIAC"),
    "PROTEIN": ("DRXTPROT", "DR1TPROT"),
    "KCAL":    ("DRXTKCAL", "DR1TKCAL"),
}


def diyet_yukle() -> pd.DataFrame:
    parcalar = []
    for d in nh.DONGULER:
        eski = d.ad in ("1999-2000", "2001-2002")
        temel = "DRXTOT" if eski else "DR1TOT"
        df = nh.yukle(temel, d)
        if df is None:
            continue
        idx = 0 if eski else 1
        kol = {"SEQN": "SEQN"}
        for yeni, adlar in BESIN.items():
            ham = adlar[idx]
            if ham in df.columns:
                kol[ham] = yeni
        for w in ("WTDRD1PP", "WTDRD1"):
            if w in df.columns:
                kol[w] = "W_DIYET"
                break
        out = df[[c for c in kol if c in df.columns]].rename(columns=kol)
        out["DONGU"] = d.ad
        out["ORTA_NOKTA"] = d.orta_nokta
        if d.ad == "2017-Mar2020" and "W_DIYET" in out.columns:
            out["W_DIYET"] = out["W_DIYET"] / 1.6
        parcalar.append(out)
    return pd.concat(parcalar, ignore_index=True)


def model(d: pd.DataFrame, y: str, kolonlar: list[str]):
    X = d[kolonlar].copy()
    X = pd.concat([X, pd.get_dummies(d.ETNIK.astype(int), prefix="E", drop_first=True).astype(float)], axis=1)
    return sm.WLS(np.log(d[y]), sm.add_constant(X), weights=d.W_DIYET).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(d.KUME)[0]})


def main():
    print("=" * 90); print("VA-17e · TRİPTOFAN-NE VEKİL HESABI (H34)"); print("=" * 90)
    print("\n⚠ DR1TTRP NHANES'te YOK (CDC kodbook doğrulandı) — protein üzerinden VEKİL hesap.\n")

    diy = diyet_yukle()
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet",
                         columns=["SEQN", "BMI", "YAS", "CINSIYET", "GEBE",
                                  "ETNIK", "TABAKA", "PSU", "KANONIK_SERI"])
    df = vt.merge(diy.drop(columns=["DONGU"]), on="SEQN", how="inner")
    df = df[df.KANONIK_SERI]
    df = df[(df.YAS >= YAS_ALT) & (df.YAS <= YAS_UST) & (df.GEBE != 1)
            & df.BMI.notna() & df.KCAL.notna() & (df.KCAL > 0)
            & df.NIASIN.notna() & df.PROTEIN.notna()
            & df.W_DIYET.notna() & (df.W_DIYET > 0)]
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    df["YIL10"] = (df.ORTA_NOKTA - 2003.5) / 10

    ana = df[df.ORTA_NOKTA >= 2003].copy()
    print(f"Birincil pencere (2003-2023): n={len(ana)}")

    print("\n" + "=" * 90)
    print("Referans: yalnız preformed niasin (VA-17b tekrarı, karşılaştırma için)")
    print("=" * 90)
    ana["NIASIN_YOG"] = ana.NIASIN / ana.KCAL * 1000.0
    d0 = ana[["NIASIN_YOG", "W_DIYET", "KUME", "ETNIK", "YIL10", "YAS", "KADIN"]].dropna()
    d0 = d0[d0.NIASIN_YOG > 0]
    m0 = model(d0, "NIASIN_YOG", ["YIL10", "YAS", "KADIN"])
    b0 = m0.params["YIL10"]; lo0, hi0 = m0.conf_int().loc["YIL10"]
    print(f"  n={len(d0)}  preformed niasin  eğilim = {(np.exp(b0)-1)*100:+.2f} %/10yıl "
          f"[{(np.exp(lo0)-1)*100:+.2f}, {(np.exp(hi0)-1)*100:+.2f}]  p={m0.pvalues['YIL10']:.4f}")

    print("\n" + "=" * 90)
    print("BİRİNCİL — TOPLAM niasin eşdeğeri (preformed + triptofan-vekil), üç oran")
    print("=" * 90)
    sonuc = []
    for ad, oran in ORANLAR.items():
        ana[f"NE_TOPLAM_{ad}"] = ana.NIASIN + (ana.PROTEIN * oran / TRP_NIASIN_ORAN * 1000.0)
        ana[f"NEYOG_{ad}"] = ana[f"NE_TOPLAM_{ad}"] / ana.KCAL * 1000.0
        d1 = ana[[f"NEYOG_{ad}", "W_DIYET", "KUME", "ETNIK", "YIL10", "YAS", "KADIN"]].dropna()
        d1 = d1[d1[f"NEYOG_{ad}"] > 0]
        m1 = model(d1, f"NEYOG_{ad}", ["YIL10", "YAS", "KADIN"])
        b1 = m1.params["YIL10"]; lo1, hi1 = m1.conf_int().loc["YIL10"]
        pct = (np.exp(b1) - 1) * 100; loP = (np.exp(lo1) - 1) * 100; hiP = (np.exp(hi1) - 1) * 100
        print(f"  oran={oran:.3f}  n={len(d1)}  eğilim = {pct:+.2f} %/10yıl [{loP:+.2f}, {hiP:+.2f}]  "
              f"p={m1.pvalues['YIL10']:.4f}")
        sonuc.append({"oran_ad": ad, "trp_protein_oran": oran, "n": len(d1),
                      "eğilim_pct_10yil": pct, "alt": loP, "ust": hiP, "p": m1.pvalues['YIL10']})

    print("\n" + "=" * 90)
    print("Triptofan-vekil katkısının payı (ortalama, orta oran)")
    print("=" * 90)
    ort_niasin = nh.agirlikli_ortalama(ana.NIASIN, ana.W_DIYET)
    ort_trp_ne = nh.agirlikli_ortalama(ana.PROTEIN * ORANLAR["orta"] / TRP_NIASIN_ORAN * 1000.0, ana.W_DIYET)
    print(f"  Ortalama preformed niasin      = {ort_niasin:.2f} mg/gün")
    print(f"  Ortalama triptofan-vekil NE    = {ort_trp_ne:.2f} mg NE/gün (orta oran)")
    print(f"  Triptofanın toplam içindeki payı = %{100*ort_trp_ne/(ort_niasin+ort_trp_ne):.1f}")

    pd.DataFrame(sonuc).to_csv(nh.CIKTI / "va17e_triptofan_ne.csv", index=False, encoding="utf-8")
    print(f"\nÇıktı: {nh.CIKTI / 'va17e_triptofan_ne.csv'}")


if __name__ == "__main__":
    main()
