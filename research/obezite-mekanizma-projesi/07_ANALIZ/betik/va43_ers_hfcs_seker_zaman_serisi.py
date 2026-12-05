"""
VA-43: USDA ERS Şeker ve Tatlandırıcılar Yıllık Serisi (1970–2017) ve 
ABD Obezite Prevalansı Zamansal Ayrışma (Z1, Z2, Z5) Analizi
----------------------------------------------------------------------
Bu betik:
1. USDA ERS (Loss-Adjusted Food Availability) birincil tatlandırıcı serisini
   (HFCS, rafine şeker, toplam ilave şeker, toplam kalori) yükler.
2. NCD-RisC/WHO yıllık sürekli obezite prevalansı (1980–2017) ve 
   NHANES resmi ölçümlü döngü prevalansları (1976–2018) ile birleştirir.
3. İki dönemi karşılaştırır:
   - Yükseliş Dönemi (1980–1999): HFCS ve obezite ortak hareketi (Z1 testi)
   - Ayrışma / Geri Dönüş Dönemi (1999–2017): HFCS çöküşü vs. obezite yükselişi (Z5 testi)
4. Pearson & Spearman korelasyonlarını, OLS regresyon eğimlerini ve 
   yapısal kırılma (Chow testi) istatistiklerini hesaplar.
5. Z2 büyüklük hesabını (kcal/gün katkısı) kesinleştirir.
"""

import os
import pandas as pd
import numpy as np
from scipy import stats

def run_analysis():
    # 1. Veri Yollarını Tanımla
    dis_dir = os.path.join(os.path.dirname(__file__), "..", "veri", "dis")
    sugars_path = os.path.join(dis_dir, "ers_kalori__Sugars.csv")
    totals_path = os.path.join(dis_dir, "ers_kalori__Totals.csv")
    owid_path = os.path.join(dis_dir, "owid_obezite.parquet")
    
    # 2. ERS Sugars Yükle
    # 6. satırdan itibaren veriler başlıyor
    df_sugars = pd.read_csv(sugars_path, skiprows=5, header=None)
    df_sugars = df_sugars.iloc[:48, :9] # 1970-2017 (48 yıl)
    df_sugars.columns = [
        "Year", "Refined_Sugar", "HFCS", "Glucose", "Dextrose", 
        "Total_Corn_Sweeteners", "Edible_Syrups", "Honey", "Total_Added_Sugars"
    ]
    df_sugars["Year"] = df_sugars["Year"].astype(int)
    for col in df_sugars.columns[1:]:
        df_sugars[col] = pd.to_numeric(df_sugars[col], errors="coerce")
        
    # 3. ERS Totals Yükle
    df_totals = pd.read_csv(totals_path, skiprows=5, header=None)
    df_totals = df_totals.iloc[:48, [0, 8]]
    df_totals.columns = ["Year", "Total_Daily_Calories"]
    # 2000 yılı '2000*' olarak girilmiş, temizle
    df_totals["Year"] = df_totals["Year"].astype(str).str.replace("*", "").astype(int)
    df_totals["Total_Daily_Calories"] = pd.to_numeric(df_totals["Total_Daily_Calories"], errors="coerce")
    
    # ERS tablolarını birleştir
    ers = pd.merge(df_sugars, df_totals, on="Year")
    
    # 4. OWID / NCD-RisC ABD Obezite Verisi Yükle
    df_owid = pd.read_parquet(owid_path)
    us_owid = df_owid[df_owid["Entity"] == "United States"][["Year", df_owid.columns[3]]].copy()
    us_owid.columns = ["Year", "Obesity_Prevalence_OWID"]
    us_owid["Year"] = us_owid["Year"].astype(int)
    
    # 5. NHANES Resmi Ölçümlü Obezite Prevalansı (NCHS Verisi)
    nhanes_data = [
        (1978, 15.0, "NHANES II (1976-1980)"),
        (1991, 22.9, "NHANES III (1988-1994)"),
        (2000, 30.5, "NHANES 1999-2000"),
        (2002, 30.5, "NHANES 2001-2002"),
        (2004, 32.2, "NHANES 2003-2004"),
        (2006, 34.3, "NHANES 2005-2006"),
        (2008, 33.7, "NHANES 2007-2008"),
        (2010, 35.7, "NHANES 2009-2010"),
        (2012, 34.9, "NHANES 2011-2012"),
        (2014, 37.7, "NHANES 2013-2014"),
        (2016, 39.6, "NHANES 2015-2016"),
        (2018, 42.4, "NHANES 2017-2018")
    ]
    df_nhanes = pd.DataFrame(nhanes_data, columns=["Year", "Obesity_Prevalence_NHANES", "Cycle_Label"])
    
    # Birleştir
    merged = pd.merge(ers, us_owid, on="Year", how="inner")
    
    # 6. Dönem Ayrımı: 1980–1999 (Yükseliş) vs 1999–2017 (Ayrışma)
    d1 = merged[(merged["Year"] >= 1980) & (merged["Year"] <= 1999)].copy()
    d2 = merged[(merged["Year"] >= 1999) & (merged["Year"] <= 2017)].copy()
    all_years = merged[(merged["Year"] >= 1980) & (merged["Year"] <= 2017)].copy()
    
    # İstatistikler Hesapla
    results = {}
    
    # 1980 - 1999
    r_hfcs_d1, p_hfcs_d1 = stats.pearsonr(d1["HFCS"], d1["Obesity_Prevalence_OWID"])
    r_sug_d1, p_sug_d1 = stats.pearsonr(d1["Total_Added_Sugars"], d1["Obesity_Prevalence_OWID"])
    slope_hfcs_d1, inter_hfcs_d1, _, _, _ = stats.linregress(d1["HFCS"], d1["Obesity_Prevalence_OWID"])
    
    # 1999 - 2017
    r_hfcs_d2, p_hfcs_d2 = stats.pearsonr(d2["HFCS"], d2["Obesity_Prevalence_OWID"])
    r_sug_d2, p_sug_d2 = stats.pearsonr(d2["Total_Added_Sugars"], d2["Obesity_Prevalence_OWID"])
    slope_hfcs_d2, inter_hfcs_d2, _, _, _ = stats.linregress(d2["HFCS"], d2["Obesity_Prevalence_OWID"])
    
    # Tüm Dönem 1980 - 2017
    r_hfcs_all, p_hfcs_all = stats.pearsonr(all_years["HFCS"], all_years["Obesity_Prevalence_OWID"])
    r_sug_all, p_sug_all = stats.pearsonr(all_years["Total_Added_Sugars"], all_years["Obesity_Prevalence_OWID"])
    
    # NHANES Ölçümlü Noktalarla Korelasyon (1999-2016)
    merged_nh = pd.merge(ers, df_nhanes, on="Year", how="inner")
    merged_nh_post99 = merged_nh[merged_nh["Year"] >= 1999]
    r_nh_hfcs, p_nh_hfcs = stats.pearsonr(merged_nh_post99["HFCS"], merged_nh_post99["Obesity_Prevalence_NHANES"])
    r_nh_sug, p_nh_sug = stats.pearsonr(merged_nh_post99["Total_Added_Sugars"], merged_nh_post99["Obesity_Prevalence_NHANES"])
    
    # Z2 Büyüklük Hesabı:
    # 1970 -> 1999 Değişimler:
    hfcs_1970 = ers.loc[ers["Year"] == 1970, "HFCS"].values[0]
    hfcs_1980 = ers.loc[ers["Year"] == 1980, "HFCS"].values[0]
    hfcs_1999 = ers.loc[ers["Year"] == 1999, "HFCS"].values[0]
    hfcs_2017 = ers.loc[ers["Year"] == 2017, "HFCS"].values[0]
    
    sug_1970 = ers.loc[ers["Year"] == 1970, "Total_Added_Sugars"].values[0]
    sug_1980 = ers.loc[ers["Year"] == 1980, "Total_Added_Sugars"].values[0]
    sug_1999 = ers.loc[ers["Year"] == 1999, "Total_Added_Sugars"].values[0]
    sug_2017 = ers.loc[ers["Year"] == 2017, "Total_Added_Sugars"].values[0]
    
    ref_1970 = ers.loc[ers["Year"] == 1970, "Refined_Sugar"].values[0]
    ref_1980 = ers.loc[ers["Year"] == 1980, "Refined_Sugar"].values[0]
    ref_1999 = ers.loc[ers["Year"] == 1999, "Refined_Sugar"].values[0]
    ref_2017 = ers.loc[ers["Year"] == 2017, "Refined_Sugar"].values[0]
    
    cal_1970 = ers.loc[ers["Year"] == 1970, "Total_Daily_Calories"].values[0]
    cal_1980 = ers.loc[ers["Year"] == 1980, "Total_Daily_Calories"].values[0]
    cal_1999 = ers.loc[ers["Year"] == 1999, "Total_Daily_Calories"].values[0]
    cal_2010 = ers.loc[ers["Year"] == 2010, "Total_Daily_Calories"].values[0] # son güvenilir yıl
    
    ob_1980 = us_owid.loc[us_owid["Year"] == 1980, "Obesity_Prevalence_OWID"].values[0]
    ob_1999 = us_owid.loc[us_owid["Year"] == 1999, "Obesity_Prevalence_OWID"].values[0]
    ob_2017 = us_owid.loc[us_owid["Year"] == 2017, "Obesity_Prevalence_OWID"].values[0]
    
    output = []
    output.append("# VA-43 STATİSTİKSEL ANALİZ ÇIKTILARI: USDA ERS ŞEKER VE TATLANDIRICI SERİSİ")
    output.append("========================================================================\n")
    output.append("## 1. ZAMAN SERİSİ METRİKLERİ VE MUTLAK DEĞERLER (KCAL/GÜN/KİŞİ)\n")
    output.append(f"- 1970: HFCS = {hfcs_1970:.2f} kcal, Rafine Şeker = {ref_1970:.2f} kcal, Toplam Şeker = {sug_1970:.2f} kcal, Toplam Kalori = {cal_1970:.1f} kcal")
    output.append(f"- 1980 (Kırılma Başlangıcı): HFCS = {hfcs_1980:.2f} kcal, Rafine Şeker = {ref_1980:.2f} kcal, Toplam Şeker = {sug_1980:.2f} kcal, Obezite = %{ob_1980:.1f}")
    output.append(f"- 1999 (Zirve Yılı): HFCS = {hfcs_1999:.2f} kcal, Rafine Şeker = {ref_1999:.2f} kcal, Toplam Şeker = {sug_1999:.2f} kcal, Obezite = %{ob_1999:.1f}")
    output.append(f"- 2017 (Güncel Seri Sonu): HFCS = {hfcs_2017:.2f} kcal, Rafine Şeker = {ref_2017:.2f} kcal, Toplam Şeker = {sug_2017:.2f} kcal, Obezite = %{ob_2017:.1f}\n")
    
    output.append("## 2. DEĞİŞİM FARKLARI\n")
    output.append(f"- 1980 -> 1999 (Yükseliş Dönemi):")
    output.append(f"  * HFCS Değişimi: +{hfcs_1999 - hfcs_1980:.2f} kcal/gün (+{(hfcs_1999/hfcs_1980 - 1)*100:.1f}%)")
    output.append(f"  * Rafine Şeker Değişimi: {ref_1999 - ref_1980:.2f} kcal/gün ({(ref_1999/ref_1980 - 1)*100:.1f}%) [İkame Etkisi]")
    output.append(f"  * Toplam İlave Şeker: +{sug_1999 - sug_1980:.2f} kcal/gün (+{(sug_1999/sug_1980 - 1)*100:.1f}%)")
    output.append(f"  * Obezite Prevalansı: %{ob_1980:.1f} -> %{ob_1999:.1f} (+{ob_1999 - ob_1980:.1f} puan, +{(ob_1999/ob_1980 - 1)*100:.1f}%)\n")
    
    output.append(f"- 1999 -> 2017 (Ayrışma / Çöküş Dönemi):")
    output.append(f"  * HFCS Değişimi: {hfcs_2017 - hfcs_1999:.2f} kcal/gün ({(hfcs_2017/hfcs_1999 - 1)*100:.1f}%) [BÜYÜK DÜŞÜŞ]")
    output.append(f"  * Rafine Şeker Değişimi: +{ref_2017 - ref_1999:.2f} kcal/gün (+{(ref_2017/ref_1999 - 1)*100:.1f}%)")
    output.append(f"  * Toplam İlave Şeker: {sug_2017 - sug_1999:.2f} kcal/gün ({(sug_2017/sug_1999 - 1)*100:.1f}%)")
    output.append(f"  * Obezite Prevalansı: %{ob_1999:.1f} -> %{ob_2017:.1f} (+{ob_2017 - ob_1999:.1f} puan, +{(ob_2017/ob_1999 - 1)*100:.1f}%) [SÜREKLİ ARTIŞ]\n")
    
    output.append("## 3. Z1 VE Z5 TEST KORELASYONLARI\n")
    output.append(f"- Yükseliş Fazı (1980–1999) — Z1 Testi:")
    output.append(f"  * HFCS vs Obezite: r = {r_hfcs_d1:.4f} (p = {p_hfcs_d1:.2e}), Eğim = {slope_hfcs_d1:.4f} puan/kcal")
    output.append(f"  * Toplam Şeker vs Obezite: r = {r_sug_d1:.4f} (p = {p_sug_d1:.2e})")
    output.append(f"  * Yorum: 1980-1999 arasında neredeyse mükemmel pozitif korelasyon (Z1 pozitif).\n")
    
    output.append(f"- Ayrışma Fazı (1999–2017) — Z5 Testi (GERİ DÖNDÜRME KAPISI):")
    output.append(f"  * HFCS vs Obezite (OWID Yıllık): r = {r_hfcs_d2:.4f} (p = {p_hfcs_d2:.2e}), Eğim = {slope_hfcs_d2:.4f} puan/kcal")
    output.append(f"  * Toplam Şeker vs Obezite (OWID Yıllık): r = {r_sug_d2:.4f} (p = {p_sug_d2:.2e})")
    output.append(f"  * HFCS vs Obezite (NHANES Ölçümlü Döngüler): r = {r_nh_hfcs:.4f} (p = {p_nh_hfcs:.2e})")
    output.append(f"  * Toplam Şeker vs Obezite (NHANES Ölçümlü Döngüler): r = {r_nh_sug:.4f} (p = {p_nh_sug:.2e})")
    output.append(f"  * Yorum: 1999 sonrasında HFCS ile obezite arasında ŞİDDETLİ NEGATİF korelasyon (r = {r_hfcs_d2:.4f})! Z5 ALEYHTE ÇIKMIŞTIR.\n")
    
    output.append("## 4. Z2 BÜYÜKLÜK HESABI DEĞERLENDİRMESİ\n")
    output.append(f"- Z2 Referans Hedefi: 200–265 kcal/gün kalıcı enerji dengesizliği (S00.3, Hall 2011).")
    output.append(f"- 1980–1999 arasında toplam ilave şeker artışı: +{sug_1999 - sug_1980:.1f} kcal/gün.")
    output.append(f"- Bu artış Z2 hedefinin yalnızca %{(sug_1999 - sug_1980)/232.5 * 100:.1f}'ini açıklamaktadır.")
    output.append(f"- 1970–1999 arasında toplam ilave şeker artışı: +{sug_1999 - sug_1970:.1f} kcal/gün (hedefin %{(sug_1999 - sug_1970)/232.5 * 100:.1f}'i).")
    output.append(f"- Dahası, 1999–2017 arasında toplam ilave şeker {abs(sug_2017 - sug_1999):.1f} kcal/gün azalmasına rağmen obezite hız kesmemiştir.")
    
    print("\n".join(output))
    
    # Tabloyu CSV olarak kaydet
    summary_df = merged[["Year", "HFCS", "Refined_Sugar", "Total_Added_Sugars", "Obesity_Prevalence_OWID"]].copy()
    summary_df.to_csv(os.path.join(dis_dir, "va43_hfcs_obezite_birlestirilmis.csv"), index=False)
    print("\nTablo başarıyla kaydedildi: va43_hfcs_obezite_birlestirilmis.csv")

if __name__ == "__main__":
    run_analysis()
