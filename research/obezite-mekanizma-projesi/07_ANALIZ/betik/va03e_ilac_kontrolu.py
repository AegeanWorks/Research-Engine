"""
VA-03e · HbA1c SEKÜLER YÜKSELİŞİNİN İLAÇ KONTROLÜ
NHANES 2001-2023 · RXQ_RX reçeteli ilaç dosyaları

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI (GUIDELINE §8 — sonuçlara bakılmadan yazıldı)
Tarih: 2026-09-23
============================================================================

BAĞLAM
  Projenin EN SAĞLAM seküler bulgusu: sabit BMI'de HbA1c yükseliyor.
    [VA-03](../VA03-RAPOR.md)  1999-2016: +0.11 %/10 yıl
    [VA-05](../VA03-RAPOR.md)  1988-2016: +0.085 %/10 yıl (13 nokta, tek NGSP yöntemi)
  HbA1c, 2017 analizör kırılmasından MUAF (1988'den beri tek yöntem) — bu yüzden
  projenin en güvenilir serisi.

  AMA en bariz rakip açıklama hiç kontrol edilemedi: DİYABET İLACI KULLANIMI ARTTI.
  RXQ_RX dosyaları o zaman çekilmemişti. Artık [genişletilmiş VT](../GENIS-VT.md)'de var.

YANLILIK YÖNÜ — ÖNCEDEN DÜŞÜNÜLDÜ (bu, testin nasıl okunacağını belirler)
  Tedavi HbA1c'yi DÜŞÜRÜR. Tedavi oranı zamanla ARTTIYSA, ölçülen popülasyon
  HbA1c'sini AŞAĞI çeker. Yani ilaç karıştırıcısı gözlenen ARTIŞA KARŞI çalışır.
  -> Beklenti: ilaç kullananlar dışlanınca eğilim KAYBOLMAZ, hatta BÜYÜYEBİLİR.

  Ama ters yönde çalışabilecek ikinci bir mekanizma var (bu yüzden test gerekli):
  tanı genişledikçe daha hafif hiperglisemikler "diyabetli" havuzuna geçiyor ve
  tedavi görüyor; geriye kalan "tedavisiz" grubun bileşimi değişiyor. Ayrıca
  tedaviyle yaşayan kişiler örneklemde kalıyor. Bu SEÇİLİM etkisi eğilimi
  yapay olarak üretebilir.

BİRİNCİL SONLANIM (tek)
  HbA1c ~ YIL10 + BMI + yaş + cinsiyet + etnik, **HİÇBİR ANTİDİYABETİK İLAÇ
  KULLANMAYANLARDA**, 2001-2023. WLS, MEC ağırlığı, PSU-kümeli robust SE.

  YORUM KURALI (önceden yazıldı):
    katsayı pozitif, anlamlı ve orijinalin >= %50'si  -> bulgu AYAKTA, ilaç artefaktı DEĞİL
    katsayı pozitif ama < %50                          -> kısmen ilaç/seçilim kaynaklı
    katsayı anlamsız veya negatif                      -> bulgu ilaç artefaktıydı, GERİ ÇEKİLİR

İKİNCİL
  1. Aynı model, ek olarak KENDİ BİLDİRDİĞİ DİYABET (DIQ010==1) de dışlanarak.
     En katı tanım: ne ilaç ne tanı.
  2. Karıştırıcının büyüklüğü: antidiyabetik kullanım prevalansının seküler eğilimi.
  3. Açlık glukozu için aynı zincir (ikincil sonlanım, aynı mantık).
  4. Duyarlılık: 2001-2016 (VA-03 penceresiyle karşılaştırılabilir) vs 2001-2023.

POPÜLASYON
  20-74 yaş, gebe hariç, geçerli HbA1c + BMI, KANONIK_SERI (VA-02f).

SINIRLAMALAR (önceden)
  1. RXQ_RX 2001-2002'de başlıyor -> 1999-2000 ve NHANES III dışarıda.
     Bu analiz VA-05'in 1988-2016 zincirini DEĞİL, modern pencereyi test eder.
  2. İlaç eşleşmesi ADA göre yapılıyor; ad listesi eksik olabilir -> eşleşmeyen
     antidiyabetikler "kullanmıyor" sayılır ve testi MUHAFAZAKÂR yapar
     (karıştırıcıyı eksik temizler).
  3. Reçete = kullanım değil (uyum ölçülmüyor).
  4. Tedavisiz grupta kalanların bileşimi zamanla değişiyor olabilir —
     bu analiz o seçilimi ÇÖZMEZ, yalnızca büyüklüğünü sınırlar.
============================================================================
"""
from __future__ import annotations

import numpy as np
import pandas as pd
import istatistik as sm   # statsmodels.api engelleniyor — bkz. istatistik.py

import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
GENIS = nh.KOK / "veri" / "genis"
YAS_ALT, YAS_UST = 20, 74

# Antidiyabetik etken madde adları (RXDDRUG metin alanında aranır).
# Liste eksikse test MUHAFAZAKÂR olur (§Sınırlamalar 2).
ANTIDIYABETIK = [
    "METFORMIN", "GLIPIZIDE", "GLYBURIDE", "GLIMEPIRIDE", "GLICLAZIDE",
    "CHLORPROPAMIDE", "TOLBUTAMIDE", "TOLAZAMIDE",
    "INSULIN", "PIOGLITAZONE", "ROSIGLITAZONE", "TROGLITAZONE",
    "ACARBOSE", "MIGLITOL", "NATEGLINIDE", "REPAGLINIDE",
    "SITAGLIPTIN", "SAXAGLIPTIN", "LINAGLIPTIN", "ALOGLIPTIN",
    "EXENATIDE", "LIRAGLUTIDE", "DULAGLUTIDE", "SEMAGLUTIDE", "LIXISENATIDE",
    "TIRZEPATIDE", "PRAMLINTIDE",
    "CANAGLIFLOZIN", "DAPAGLIFLOZIN", "EMPAGLIFLOZIN", "ERTUGLIFLOZIN",
]


def ilac_bayragi() -> pd.DataFrame:
    """SEQN düzeyinde antidiyabetik bayrağı.

    ⚠ ÜÇ TUZAK (hepsi 2026-09-23'te hata yaparak öğrenildi, INDEX §4.3):
      1. İlaç ADI sütunu döngüye göre DEĞİŞİYOR:
             RXD240B  (1999-2006)   ->   RXDDRUG  (2007-Mar2020)
         Yalnız RXDDRUG aranırsa 2001-2006 sessizce "ilaç kullanmıyor" olur.
      2. RXQ_RX_L (2021-2023) YALNIZCA 3 SÜTUN taşıyor (SEQN, RXQ033, RXQ050):
         ilaç adı HİÇ YAYIMLANMAMIŞ. O döngü ilaç bayrağı üretilemez ->
         analiz penceresinden ÇIKARILIR (yoksa en yeni döngü tamamen yanlış
         sınıflanır ve eğilimi bozar).
      3. ilac tablosu REÇETE başına bir satır — SEQN'e indirgenmeli.
    """
    # ⚠ Reçete kayıtları KALEM düzeyi tabloda: ilac_kalem.parquet
    #   (`ilac.parquet` yalnızca 2021-2023'ün kişi düzeyi tarama sorularını taşır)
    kols = ["SEQN", "DONGU", "RXDDRUG", "RXD240B"]
    il = pd.read_parquet(GENIS / "ilac_kalem.parquet")
    il = il[[c for c in kols if c in il.columns]].copy()
    for c in ("RXDDRUG", "RXD240B"):
        if c not in il.columns:
            il[c] = pd.NA
    # ⚠ TUZAK 4: bu sütunlar pandas "string" (pyarrow) tipinde. astype(str),
    #   pd.NA'yı "nan" metnine ÇEVİRMEZ — <NA> olarak bırakır ve .eq("") False döner.
    #   Bu yüzden yedek sütun hiç devreye girmemişti. fillna("") ZORUNLU.
    def _temiz(s: pd.Series) -> pd.Series:
        return (s.astype("string").fillna("").astype(str)
                .str.upper().str.strip()
                .replace({"NAN": "", "99999": "", "<NA>": ""}))

    il["AD_METIN"] = _temiz(il.RXDDRUG)
    eski = il.AD_METIN.eq("")
    il.loc[eski, "AD_METIN"] = _temiz(il.loc[eski, "RXD240B"])

    desen = "|".join(ANTIDIYABETIK)
    il["AD"] = il.AD_METIN.str.contains(desen, na=False, regex=True)

    print(f"  ilac tablosu: {len(il):,} reçete satırı")
    print("  döngü başına ilaç adı taşıyan satır / antidiyabetik satır:")
    for d, g in il.groupby("DONGU", observed=True):
        print(f"    {d:14s} adı olan {int(g.AD_METIN.ne('').sum()):>7,}   "
              f"antidiyabetik {int(g.AD.sum()):>6,}")

    # ⚠ İlaç adı hiç olmayan döngüler KULLANILAMAZ.
    #   İKİ AYRI DURUM — ikisi de dışlanmalı:
    #     (a) döngü tabloda VAR ama ilaç adı sütunu boş
    #     (b) döngü tabloda HİÇ YOK (2021-2023: RXQ_RX_L ilaç adı yayımlamıyor)
    #   (b) gözden kaçarsa o döngüdeki HERKES "ilaç kullanmıyor" sayılır ve
    #   "ilaçsız" grubun eğilimini yapay olarak yukarı çeker. Bir kez oldu.
    dongu_ok = il.groupby("DONGU").AD_METIN.apply(lambda s: s.ne("").sum() > 0)
    bos = set(dongu_ok[~dongu_ok].index)
    yok = set(nh.DONGU_ADI) - set(dongu_ok.index)
    gecersiz = sorted(bos | yok)
    if gecersiz:
        print(f"  ⚠ ilaç verisi kullanılamaz -> çıkarılacak döngüler: {gecersiz}")
        if yok:
            print(f"     (tabloda hiç bulunmayan: {sorted(yok)})")

    ozet = il.groupby("SEQN").agg(ANTIDIYABETIK=("AD", "max"))
    ozet["ANTIDIYABETIK"] = ozet.ANTIDIYABETIK.fillna(False).astype(bool)
    print(f"  -> {len(ozet):,} kişi, antidiyabetik {int(ozet.ANTIDIYABETIK.sum()):,}")
    ozet.attrs["gecersiz_donguler"] = gecersiz
    return ozet.reset_index(), gecersiz


def veri() -> pd.DataFrame:
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet",
                         columns=["SEQN", "DONGU", "ORTA_NOKTA", "W_MEC", "BMI", "YAS",
                                  "CINSIYET", "GEBE", "ETNIK", "TABAKA", "PSU",
                                  "HBA1C", "GLUKOZ_ACLIK", "W_ACLIK", "KANONIK_SERI"])
    vt = vt[vt.KANONIK_SERI]
    # ⚠ Savunmacı: anket tablosunda kişi başı çok satır olursa birleştirme örneklemi
    #   ŞİŞİRİR ve tüm ağırlıklı tahminleri bozar (bir kez oldu). Anahtar tekilleştirilir.
    an = pd.read_parquet(GENIS / "anket.parquet", columns=["SEQN", "DIQ010"])
    if an.SEQN.duplicated().any():
        print(f"  ⚠ anket tablosunda {int(an.SEQN.duplicated().sum()):,} mükerrer SEQN "
              f"— tekilleştiriliyor")
        an = an.sort_values("DIQ010").drop_duplicates(subset="SEQN", keep="first")
    bayrak, gecersiz = ilac_bayragi()
    df = vt.merge(bayrak, on="SEQN", how="left").merge(an, on="SEQN", how="left")
    df["ANTIDIYABETIK"] = df.ANTIDIYABETIK.fillna(False).astype(bool)

    once = len(df)
    df = df[~df.DONGU.isin(gecersiz)]
    if once != len(df):
        print(f"  ilaç adı olmayan döngüler çıkarıldı: {once - len(df):,} satır")

    df = df[(df.YAS >= YAS_ALT) & (df.YAS <= YAS_UST) & (df.GEBE != 1)
            & df.BMI.notna() & (df.ORTA_NOKTA >= 2001)]
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    df["YIL10"] = (df.ORTA_NOKTA - 2001.5) / 10
    return df


def model(d: pd.DataFrame, y: str, agirlik: str = "W_MEC"):
    X = d[["YIL10", "BMI", "YAS", "KADIN"]].copy()
    X["BMI"] = X.BMI - 30
    X["YAS"] = X.YAS - 50
    X = pd.concat([X, pd.get_dummies(d.ETNIK.astype(int), prefix="E", drop_first=True).astype(float)], axis=1)
    m = sm.WLS(d[y], sm.add_constant(X), weights=d[agirlik]).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(d.KUME)[0]})
    lo, hi = m.conf_int().loc["YIL10"]
    return m.params["YIL10"], lo, hi, m.pvalues["YIL10"], len(d)


def calistir(df: pd.DataFrame, y: str, agirlik: str, baslik: str, ust_yil: float) -> list[dict]:
    print("\n" + "=" * 78); print(baslik); print("=" * 78)
    temel = df[df[y].notna() & df[agirlik].notna() & (df[agirlik] > 0)
               & (df.ORTA_NOKTA <= ust_yil)].copy()
    tanimlar = {
        "A · tüm katılımcılar (VA-03 ile aynı)": temel,
        "B · antidiyabetik KULLANMAYANLAR": temel[~temel.ANTIDIYABETIK],
        "C · ilaç YOK ve TANI YOK (en katı)": temel[(~temel.ANTIDIYABETIK) & (temel.DIQ010 != 1)],
        "D · yalnızca antidiyabetik kullananlar": temel[temel.ANTIDIYABETIK],
    }
    sonuc = []
    print(f"  {'tanım':40s} {'n':>7s} {'/10 yıl':>9s} {'%95 GA':>18s} {'p':>8s}")
    for ad, d in tanimlar.items():
        if len(d) < 500:
            print(f"  {ad:40s} {len(d):>7} — yetersiz"); continue
        b, lo, hi, p, n = model(d, y, agirlik)
        print(f"  {ad:40s} {n:>7,} {b:+9.4f}  [{lo:+.4f}, {hi:+.4f}] {p:8.4f}")
        sonuc.append({"sonlanim": y, "pencere": f"2001-{int(ust_yil)}", "tanim": ad,
                      "n": n, "katsayi_10yil": b, "alt": lo, "ust": hi, "p": p})
    return sonuc


def main():
    print("=" * 78); print("VA-03e · HbA1c SEKÜLER YÜKSELİŞİNİN İLAÇ KONTROLÜ"); print("=" * 78)
    df = veri()
    print(f"\nAnalitik havuz (20-74, gebe hariç, 2001+, kanonik): {len(df):,}")

    # ---- İKİNCİL 2: karıştırıcının büyüklüğü ---- #
    print("\n" + "=" * 78); print("İKİNCİL 2 — antidiyabetik kullanım prevalansı (ağırlıklı)"); print("=" * 78)
    g = df[df.W_MEC.notna() & (df.W_MEC > 0)]
    print(f"  {'döngü':14s} {'n':>7s} {'antidiyabetik %':>16s} {'kendi bildirdiği diyabet %':>28s}")
    for (d, mid), s in g.groupby(["DONGU", "ORTA_NOKTA"], observed=True):
        w = s.W_MEC
        pay = 100 * w[s.ANTIDIYABETIK].sum() / w.sum()
        tani = s.DIQ010.eq(1)
        pay2 = 100 * w[tani].sum() / w.sum()
        print(f"  {d:14s} {len(s):>7,} {pay:>16.2f} {pay2:>28.2f}")

    sonuc = []
    sonuc += calistir(df, "HBA1C", "W_MEC", "BİRİNCİL — HbA1c, 2001-2023", 2023)
    sonuc += calistir(df, "HBA1C", "W_MEC", "DUYARLILIK — HbA1c, 2001-2016 (VA-03 penceresi)", 2016)
    sonuc += calistir(df, "GLUKOZ_ACLIK", "W_ACLIK", "İKİNCİL 3 — açlık glukozu, 2001-2023", 2023)

    out = pd.DataFrame(sonuc)
    out.to_csv(nh.CIKTI / "va03e_ilac_kontrolu.csv", index=False, encoding="utf-8")
    print(f"\nÇıktı: {nh.CIKTI / 'va03e_ilac_kontrolu.csv'}")

    # ---- Önceden yazılan karar kuralı ---- #
    a = out[(out.sonlanim == "HBA1C") & (out.pencere == "2001-2023") & out.tanim.str.startswith("A")]
    b = out[(out.sonlanim == "HBA1C") & (out.pencere == "2001-2023") & out.tanim.str.startswith("B")]
    if len(a) and len(b):
        ka, kb = float(a.katsayi_10yil.iloc[0]), float(b.katsayi_10yil.iloc[0])
        pb = float(b.p.iloc[0])
        print("\n" + "=" * 78); print("ÖNCEDEN YAZILAN KARAR KURALI"); print("=" * 78)
        print(f"  A (tümü)            : {ka:+.4f} %/10 yıl")
        print(f"  B (ilaç kullanmayan): {kb:+.4f} %/10 yıl   (A'nın %{100 * kb / ka:.0f}'i)")
        karar = ("bulgu AYAKTA — ilaç artefaktı DEĞİL" if kb > 0 and pb < 0.05 and kb >= 0.5 * ka
                 else "kısmen ilaç/seçilim kaynaklı" if kb > 0 and pb < 0.05
                 else "bulgu ilaç artefaktıydı — GERİ ÇEKİLMELİ")
        print(f"  -> {karar}")


if __name__ == "__main__":
    main()
