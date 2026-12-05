"""
VA-17d · NİASİN ARTIŞININ GİZLİ KAYNAĞI
NHANES 2005-2018 Bireysel Besin Kalemi (DR1IFF) Verisi ile

GÜNCEL SINIR: Kod tüketicileri arasındaki ağırlıksız ortalamalar nüfus katkısı
değildir. Aşağıdaki plan tarihseldir; güncel karşılaştırma yalnız iki dönemde
gözlenen kodları kullanır ve tüketici sayılarını gösterir.

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI  (GUIDELINE §8)
============================================================================

SORU
  Daha önceki analizlerde Niasin tüketiminin zamanla düzenli olarak arttığını, 
  ancak aynı yasal zenginleştirme (fortifikasyon) paketine dahil olan Folik Asit,
  Tiamin ve Riboflavin'in DÜŞTÜĞÜNÜ bulduk. İnsanlar zenginleştirilmiş tahıl (ekmek/un) 
  yemeyi bırakıyor olmalarına rağmen Niasin nereden artıyor? Enerji içecekleri mi? 
  Tavuk/Et mi? Yoksa başka bir katkı mı?

MANTIK
  NHANES "DR1IFF" veritabanı, her katılımcının o gün yediği HER BİR BESİN KALEMİNİ
  ayrı bir satırda tutar (Yaklaşık 7 milyon satır). USDA besin kodlarının (DR1IFDCD)
  ilk veya ilk iki hanesi, besinin ana kategorisini verir (Ör: 1=Süt, 2=Et, 5=Tahıl, 9=İçecek).
  Her kalemin Niasin (DR1INIAC) katkısını gruplayıp yıllara göre (2005-2018) trendine bakarsak,
  "artışı sürükleyen ana kaynağı" bulabiliriz.

BİRİNCİL SONLANIM
  - Niasin kaynaklarının (Et, Tahıl, İçecek vb.) yıllara göre toplam nüfustaki 
    kişi başı günlük ortalama Niasin (mg) yüküne katkısının değişimi.
============================================================================
"""
from __future__ import annotations
import pandas as pd
import nhanes as nh
import pyreadstat
import numpy as np

HAM = nh.KOK / "veri" / "ham"

def dr1iff_yukle() -> pd.DataFrame:
    harfler = ["D", "E", "F", "G", "H", "I", "J"]
    parcalar = []
    
    for harf in harfler:
        d_adi = f"DR1IFF_{harf}"
        hedef = HAM / f"{d_adi}.xpt"
        
        yil1 = 2005 + (ord(harf) - 68) * 2
        yil2 = yil1 + 1
        
        if not hedef.exists():
            url = f"https://wwwn.cdc.gov/Nchs/Nhanes/{yil1}-{yil2}/{d_adi}.XPT"
            try:
                print(f"İndiriliyor: {d_adi}...")
                nh._indir_buyuk(url, hedef)
            except Exception as e:
                print(f"İndirme hatası {d_adi}: {e}")
                continue
                
        if hedef.exists():
            print(f"Okunuyor: {d_adi}...")
            for enc in (None, "latin1", "cp1252"):
                try:
                    df, _ = pyreadstat.read_xport(str(hedef), encoding=enc)
                    df.columns = [c.upper() for c in df.columns]
                    
                    # Gereken Sütunlar: SEQN, DR1IFDCD (Besin Kodu), DR1INIAC (Niasin mg), WTDRD1 (Ağırlık)
                    # DR1IFDCD bazı eski yıllarda sayısal olabilir.
                    cols = ["SEQN", "DR1IFDCD", "DR1INIAC"]
                    
                    # Sadece olan sütunları seç
                    mevcut_cols = [c for c in cols if c in df.columns]
                    df = df[mevcut_cols].copy()
                    
                    # Yıl bilgisini ekle
                    df["YIL"] = yil1
                    
                    parcalar.append(df)
                    break
                except Exception as e:
                    print(e)
                    continue
                    
    if not parcalar:
        return pd.DataFrame()
        
    return pd.concat(parcalar, ignore_index=True)

def besin_grubu(kodu):
    # USDA Besin Kodları (İlk 1 veya 2 hane)
    # 1: Süt ve Süt Ürünleri
    # 2: Et, Kümes Hayvanları, Balık (24=Tavuk/Hindi)
    # 3: Yumurta
    # 4: Kuru Baklagiller, Kabuklu Yemişler, Tohumlar
    # 5: Tahıllar ve Fırıncılık Ürünleri
    # 6: Meyveler
    # 7: Sebzeler
    # 8: Katı ve Sıvı Yağlar
    # 9: Şeker, Tatlı, İçecek (92=Enerji/Spor içecekleri vb.)
    
    k = str(kodu).zfill(8)  # Normalde 8 hanelidir.
    ilk_hane = k[0]
    ilk_iki = k[:2]
    
    if ilk_hane == '1': return "1-Süt"
    elif ilk_hane == '2': 
        if ilk_iki == '24': return "2-Tavuk/Hindi"
        else: return "2-Kırmızı/Diğer Et"
    elif ilk_hane == '3': return "3-Yumurta"
    elif ilk_hane == '4': return "4-Baklagil/Kuruyemiş"
    elif ilk_hane == '5': return "5-Tahıl/Ekmek"
    elif ilk_hane == '6': return "6-Meyve"
    elif ilk_hane == '7': return "7-Sebze"
    elif ilk_hane == '8': return "8-Yağ"
    elif ilk_hane == '9': 
        if ilk_iki == '92': return "9-Tatlandırılmış İçecek/Enerji"
        else: return "9-Diğer (Şeker/Tatlı/Su)"
    else: return "Bilinmeyen"

def ortak_kod_karsilastir(df: pd.DataFrame) -> pd.DataFrame:
    """Compare consumer means only for codes observed in both selected cycles."""
    rows = df.dropna(subset=["YIL", "SEQN", "DR1IFDCD", "DR1INIAC"])
    people = rows.groupby(["YIL", "SEQN", "DR1IFDCD"])["DR1INIAC"].sum().reset_index()
    grouped = people.groupby(["YIL", "DR1IFDCD"])["DR1INIAC"]
    means = grouped.mean().unstack("YIL")
    counts = grouped.count().unstack("YIL")
    if 2005 not in means.columns or 2017 not in means.columns:
        raise ValueError("Why: missing comparison period 2005 or 2017. Fix: restore both dietary files.")
    common = means[[2005, 2017]].dropna()
    return pd.DataFrame({"fark_mg": common[2017] - common[2005],
                         "n_2005": counts.loc[common.index, 2005].astype(int),
                         "n_2017": counts.loc[common.index, 2017].astype(int)}).sort_values(
                             "fark_mg", ascending=False)


def main():
    print("=" * 78)
    print("VA-17d: NİASİN ARTIŞININ KAYNAĞI (Bireysel Besin Analizi)")
    print("=" * 78)
    
    df = dr1iff_yukle()
    if df.empty:
        print("Veri bulunamadı.")
        return
        
    print(f"\nToplam besin satırı: {len(df):,}")
    
    print("\n2005 ve 2017'de gözlenen kodlar: bildirenler arasındaki ağırlıksız ortalama farkı")
    print("Uyarı: nüfus katkısı değildir; kod sürekliliği, eksik veriler ve güvenilirlik ayrıca incelenmelidir.")
    print(ortak_kod_karsilastir(df).head(15))

if __name__ == "__main__":
    main()
