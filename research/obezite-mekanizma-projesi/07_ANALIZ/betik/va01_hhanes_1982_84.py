"""
VA-01b: HHANES (Hispanic HANES, 1982-1984) — 1980-1988 BOŞLUĞUNA İLK VERİ NOKTASI

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI (GUIDELINE §8 / K13)  Tarih: 2026-09-27
============================================================================

BAĞLAM
  VA-01 (bkz. 02_LITERATUR/veri-aciklari.md), ABD kırılma penceresi
  (1980-1988) için ölçümlü ulusal veri arayışının tüm bilinen yollarının
  (askeri kayıt, sürücü ehliyeti, sigorta aktüerya, BRFSS, bölgesel
  kohortlar) tükendiğini kaydetmişti. HHANES bu listede hiç yoktu —
  bu proje tarafından ilk kez kullanılıyor.

SINIRLAMA (baştan kabul ediliyor, sonuçta tekrarlanacak)
  HHANES ULUSAL TEMSİLİ DEĞİLDİR. Yalnızca üç Hispanik alt grup, üç
  spesifik bölgede: Meksikalı-Amerikalılar (5 güneybatı eyaleti),
  Kübalı-Amerikalılar (Dade County, FL), Porto Rikolular (NYC metro).
  Bu analiz ABD ulusal kırılma sorusunu (S00.1) CEVAPLAYAMAZ. Yalnızca
  dar bir soruyu cevaplayabilir: "1982-84'te bu üç alt grupta obezite
  prevalansı, kırılma-öncesi (NHANES II, 1976-80 düzeyi) mi yoksa
  kırılma-sonrası (NHANES III, 1988-94 düzeyi) mi gösteriyordu?"

BİRİNCİL SONLANIM
  20-74 yaş yetişkinlerde, alt gruba göre ayrı ayrı: ağırlıklı BMI
  ortalaması, BMI>=30 prevalansı, tam BMI persentil dağılımı.

YORUM KURALI (önceden yazıldı)
  - HHANES prevalansı NHANES II (1976-80) düzeyine yakınsa: kırılma
    1982-84'ten SONRA başlamış olabilir (pencereyi 1984-88'e daraltır).
  - HHANES prevalansı NHANES III (1988-94) düzeyine yakınsa: kırılma
    1982-84'ten ÖNCE veya o sırada başlamış olabilir (pencereyi
    1980-84'e daraltır) — ama bu yalnızca Hispanik alt gruplar için,
    ulusal nüfusa genellenemez (K6/ekolojik sınırlama).
  - Ortada bir yerdeyse: kırılma tam bu pencerede sürüyor olabilir,
    pencere daraltılamaz.

VERİ KAYNAĞI
  https://wwwn.cdc.gov/nchs/data/hhanes/DU6501.txt (Body Measurements,
  Tape 6501) — 2026-09-27'de indirildi, sabit genişlikli tape format.
  Kolon konumları DU6501.sas'ın kendi INPUT bloğundan alındı (ikincil
  kaynak değil, birincil SAS kodu — WebFetch ile bir kez okunup sonra
  ham veriden çapraz doğrulandı, bkz. aşağıdaki doğrulama notu).
  Değer etiketleri DU6501_F.sas'ın PROC FORMAT VALUE bloklarından.

DOĞRULAMA (2026-09-27, ham veriden)
  - HHBM0476 (boy, cm) ve HHBM0480 (boy, inç) çapraz kontrol edildi:
    satır 1'de 098.3 cm = 38.7 inç (98.3/2.54=38.7 ✓ tam eşleşme).
  - HHBM0490 (kilo, kg) ve HHBM0495 (kilo, lb) çapraz kontrol edildi:
    satır 1'de 15.65 kg = 34.50 lb (15.65*2.2046=34.50 ✓ tam eşleşme).
  - Ondalık kuralı NHANES II ile AYNI: kg×100 (5 hane), cm×10 (4 hane) —
    örtük, dosyada açıkça yazmıyor, yalnızca çapraz doğrulamayla kesinleşti.
  - HHDM0013 (alt grup) dağılımı: 7462 Meksikalı-Amerikalı (%64.0),
    1357 Kübalı-Amerikalı (%11.6), 2834 Porto Rikolu (%24.3), n=11653
    toplam — HHANES'in bilinen örneklem büyüklükleriyle tutarlı.

BİLİNEN SINIRLAMALAR
  1. Gebelik değişkeni bu dosyada YOK (NHANES II ile aynı sınırlama).
  2. Tek zaman noktası (1982-84 ortalanmış) — kendi içinde bir seküler
     seri değil, yalnızca NHANES II/III'e göre ANLIK bir konum.
  3. Alt gruplar ayrı ayrı raporlanmalı, havuzlanmamalı (üç farklı
     popülasyon, üç farklı bölge, karşılaştırılabilir ama özdeş değil).
  4. HHDM0184 (muayene edilmiş nihai örneklem ağırlığı) kullanılıyor;
     tabaka/PSU kodları (HHDM0214/0216) NHANES ailesindeki gibi cluster
     robust SE için kullanılabilir ama bu turda yalnızca ağırlıklı
     tanımlayıcı istatistik hesaplanıyor (regresyon değil).
============================================================================
"""
from __future__ import annotations
import numpy as np
import pandas as pd
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
ESKI = KOK / "veri" / "ham" / "eski"
DOSYA = ESKI / "hh_DU6501.txt"

KOLONLAR = {
    "SEQN": (1, 5),
    "ALTGRUP": (13, 13),      # 1=Meksikalı-Amerikalı, 2=Kübalı-Amerikalı, 3=Porto Rikolu
    "MUAYENE": (16, 16),      # 1=muayene edildi, 2=edilmedi
    "YAS": (33, 34),          # muayenedeki yaş, tam yıl, 0-75
    "CINSIYET": (46, 46),     # 1=erkek, 2=kadın
    "W_MUAYENE": (184, 189),  # muayene edilmiş nihai örneklem ağırlığı
    "TABAKA": (214, 215),
    "PSU": (216, 217),
    "BOY_CM10": (476, 479),   # cm x10
    "KILO_KG100": (490, 494),  # kg x100
}


def sabit_genislik_oku(yol: Path, kolonlar: dict) -> pd.DataFrame:
    colspecs = [(b - 1, e) for (b, e) in kolonlar.values()]
    df = pd.read_fwf(yol, colspecs=colspecs, names=list(kolonlar.keys()),
                      dtype=str, encoding="latin1")
    for c in df.columns:
        s = df[c].str.strip().replace({"": None})
        df[c] = pd.to_numeric(s, errors="coerce")
    return df


def agirlikli_yuzdelik(x, w, p):
    idx = np.argsort(x)
    x, w = np.asarray(x)[idx], np.asarray(w)[idx]
    cw = np.cumsum(w) - 0.5 * w
    cw /= np.sum(w)
    return np.interp(p, cw, x)


def main():
    print("=" * 78)
    print("VA-01b: HHANES 1982-1984 — 1980-1988 BOŞLUĞUNA İLK VERİ NOKTASI")
    print("=" * 78)

    df = sabit_genislik_oku(DOSYA, KOLONLAR)
    print(f"\nHam kayıt sayısı: {len(df):,}")

    df["BOY_M"] = df.BOY_CM10 / 10.0 / 100.0
    df["KILO_KG"] = df.KILO_KG100 / 100.0
    df["BMI"] = df.KILO_KG / (df.BOY_M ** 2)

    df = df[(df.MUAYENE == 1) & (df.YAS >= 20) & (df.YAS <= 74)]
    df = df[df.BMI.notna() & (df.BMI > 10) & (df.BMI < 80)]
    df = df[df.W_MUAYENE > 0]
    print(f"Yetişkin (20-74), muayene edilmiş, geçerli BMI: {len(df):,}")

    ALTGRUP_AD = {1: "Meksikalı-Amerikalı", 2: "Kübalı-Amerikalı", 3: "Porto Rikolu"}
    df["ALTGRUP_AD"] = df.ALTGRUP.map(ALTGRUP_AD)

    print("\n" + "=" * 78)
    print("ALT GRUBA GÖRE AĞIRLIKLI BMI DAĞILIMI (yetişkin, 20-74)")
    print("=" * 78)
    satirlar = []
    for kod, ad in ALTGRUP_AD.items():
        g = df[df.ALTGRUP == kod]
        if len(g) == 0:
            continue
        w = g.W_MUAYENE.values
        x = g.BMI.values
        ort = np.average(x, weights=w)
        obez_orani = np.average((x >= 30).astype(float), weights=w) * 100
        p5, p50, p95 = agirlikli_yuzdelik(x, w, [0.05, 0.50, 0.95])
        satirlar.append({
            "altgrup": ad, "n": len(g),
            "bmi_ort": ort, "obez_pct": obez_orani,
            "p5": p5, "p50": p50, "p95": p95,
        })
        print(f"  {ad:22s} n={len(g):5,d}  ort.BMI={ort:5.2f}  "
              f"obez(>=30)=%{obez_orani:5.2f}  p5={p5:5.1f} p50={p50:5.1f} p95={p95:5.1f}")

    # Cinsiyete göre de kır (literatürdeki NHANES II/III karşılaştırmaları genelde cinsiyete göre)
    print("\n" + "=" * 78)
    print("ALT GRUP x CİNSİYET (karşılaştırma için NHANES II/III genelde ayrı raporlar)")
    print("=" * 78)
    for kod, ad in ALTGRUP_AD.items():
        for cins, cad in {1: "Erkek", 2: "Kadın"}.items():
            g = df[(df.ALTGRUP == kod) & (df.CINSIYET == cins)]
            if len(g) < 30:
                continue
            w = g.W_MUAYENE.values
            x = g.BMI.values
            ort = np.average(x, weights=w)
            obez_orani = np.average((x >= 30).astype(float), weights=w) * 100
            print(f"  {ad:22s} {cad:6s} n={len(g):5,d}  ort.BMI={ort:5.2f}  obez(>=30)=%{obez_orani:5.2f}")

    pd.DataFrame(satirlar).to_csv(KOK / "cikti" / "va01b_hhanes_bmi.csv", index=False)
    print(f"\nÇıktı: {KOK / 'cikti' / 'va01b_hhanes_bmi.csv'}")

    # ------------------------------------------------------------------ #
    # DOĞRULAMA (2026-09-27): CDC'nin kendi 1986 MMWR raporunu (Prevalence
    # of Overweight for Hispanics -- United States, 1982-1984) kendi
    # kolon çıkarımımızla yeniden üretebiliyor muyuz? CDC "ağır kilolu"yu
    # NHANES II'deki 20-29 yaş grubunun 95. persentiline karşılık gelen
    # SABİT kesim noktalarıyla tanımlamıştı (erkek >=31.1, kadın >=32.2),
    # modern evrensel BMI>=30 değil, ve yaş aralığı 18-74'tü (20-74 değil).
    # ------------------------------------------------------------------ #
    print(f"\n{'=' * 78}\nDOĞRULAMA — CDC 1986 MMWR'nin kendi tanımıyla yeniden üretim\n{'=' * 78}")
    df18 = sabit_genislik_oku(DOSYA, KOLONLAR)
    df18["BOY_M"] = df18.BOY_CM10 / 10.0 / 100.0
    df18["KILO_KG"] = df18.KILO_KG100 / 100.0
    df18["BMI"] = df18.KILO_KG / (df18.BOY_M ** 2)
    df18 = df18[(df18.MUAYENE == 1) & (df18.YAS >= 18) & (df18.YAS <= 74)
                & df18.BMI.notna() & (df18.BMI > 10) & (df18.BMI < 80) & (df18.W_MUAYENE > 0)]
    cdc_kesim = {1: 31.1, 2: 32.2}  # erkek, kadın — CDC 1986 "severe overweight"
    cdc_yayimlanmis = {  # MMWR 00001513'ten (WebFetch, 2026-09-27)
        (1, 1): 10, (1, 2): 16, (2, 1): 11, (2, 2): 8, (3, 1): 8, (3, 2): 14,
    }
    print(f"  {'altgrup':22s} {'cins':6s} {'kendi_hesap':>12s} {'CDC_1986':>10s}")
    for kod, ad in ALTGRUP_AD.items():
        for cins, cad in {1: "Erkek", 2: "Kadın"}.items():
            g = df18[(df18.ALTGRUP == kod) & (df18.CINSIYET == cins)]
            if len(g) < 10:
                continue
            pct = np.average((g.BMI.values >= cdc_kesim[cins]).astype(float), weights=g.W_MUAYENE.values) * 100
            print(f"  {ad:22s} {cad:6s} {pct:11.2f}%  {cdc_yayimlanmis[(kod, cins)]:9d}%")


if __name__ == "__main__":
    main()
