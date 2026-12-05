"""
VA-02d: NHANES BMI Dağılımı ve Genişlemesinin (Dilation) Yaşa Standardize Edilmiş Analizi
----------------------------------------------------------------------------------------
Önceden Belirlenmiş Analiz Planı (GUIDELINE §8)
Soru (VA-02d / S00.2):
  1999–2023 yılları arasında ABD nüfusu yaşlanmıştır (Baby Boomers yaşlanması).
  Acaba sağ kuyruk genişlemesi (R = Δp95 / Δp50 = 2.15–3.40) nüfusun yaş yapısındaki
  değişimden (demografik yaşlanma karıştırıcısı) mi kaynaklanmaktadır?
  
Yöntem:
  1. NHANES birleşik veri seti (nhanes_birlesik.parquet) yüklenir.
  2. Yetişkinler (20–74 yaş), gebe olmayanlar (GEBE != 1), geçerli BMI ve muayene ağırlığı.
  3. CDC/NCHS standart doğrudan yaş standardizasyonu (Direct Age Standardization):
     - Yaş grupları: 20–39 yaş, 40–59 yaş, 60–74 yaş.
     - 2000 ABD Nüfus Sayımı standart ağırlıkları:
       * 20–39 yaş: 0.43108
       * 40–59 yaş: 0.40513
       * 60–74 yaş: 0.16379
     - Her döngüde örneklem ağırlıkları (W_MEC), yaş grubu içi toplam ağırlık
       2000 standart nüfus oranına eşitlenecek şekilde yeniden ölçeklenir (post-stratification reweighting).
  4. Ham (ham ağırlıklı) ve Yaşa Standardize Edilmiş yüzdelikler (p5, p10, p25, p50, p75, p90, p95) hesaplanır.
  5. Birincil Karşılaştırma:
     - Ham R = Δp95 / Δp50
     - Standardize R = Δp95_adj / Δp50_adj
"""

import os
import pandas as pd
import numpy as np

def weighted_quantile(values, weights, quantiles):
    """Ağırlıklı yüzdelik hesaplama (Hmisc wtd.quantile mantığı)."""
    values = np.array(values)
    weights = np.array(weights)
    
    sorter = np.argsort(values)
    values = values[sorter]
    weights = weights[sorter]
    
    cum_weights = np.cumsum(weights) - 0.5 * weights
    cum_weights /= np.sum(weights)
    
    return np.interp(quantiles, cum_weights, values)

def run_analysis():
    data_path = os.path.join(os.path.dirname(__file__), "..", "veri", "birlesik", "nhanes_birlesik.parquet")
    df = pd.read_parquet(data_path)
    
    # Filtre: 20-74 yaş, gebe olmayan, geçerli BMI ve W_MEC > 0
    # Kanonik döngü filtresi: 2017-2018 atılır, 2017-Mart2020 tutulur (çift sayım önleme)
    mask = (
        (df["YAS"] >= 20) & (df["YAS"] <= 74) &
        (df["GEBE"] != 1) &
        df["BMI"].notna() &
        (df["W_MEC"] > 0) &
        (df["DONGU"] != "2017-2018")
    )
    dff = df[mask].copy()
    
    # Yaş grupları oluştur
    conditions = [
        (dff["YAS"] >= 20) & (dff["YAS"] <= 39),
        (dff["YAS"] >= 40) & (dff["YAS"] <= 59),
        (dff["YAS"] >= 60) & (dff["YAS"] <= 74)
    ]
    choices = ["20-39", "40-59", "60-74"]
    dff["YAS_GRUBU"] = np.select(conditions, choices, default="Other")
    
    # 2000 Standart Nüfus Oranları (20-74 yaş arası normalize)
    # NCHS: 20-39 (79,252k), 40-59 (74,484k), 60-74 (30,117k), Toplam: 183,853k
    std_weights = {
        "20-39": 79252.0 / 183853.0,
        "40-59": 74484.0 / 183853.0,
        "60-74": 30117.0 / 183853.0
    }
    
    # Her döngü ve cinsiyet için yaş standardizasyonu ağırlığı hesapla
    # w_adj = w_orig * (std_weight[age_group] / cycle_age_weight_share)
    dff["W_ADJ"] = 0.0
    
    for (dongu, cinsi), sub in dff.groupby(["DONGU", "CINSIYET"]):
        total_w = sub["W_MEC"].sum()
        for grp, std_w in std_weights.items():
            grp_mask = (sub["YAS_GRUBU"] == grp)
            grp_w = sub.loc[grp_mask, "W_MEC"].sum()
            if grp_w > 0:
                scale_factor = (std_w * total_w) / grp_w
                dff.loc[sub.index[grp_mask], "W_ADJ"] = sub.loc[grp_mask, "W_MEC"] * scale_factor
                
    # Her döngü ve cinsiyet için yüzdelikleri hesapla
    quantiles_to_calc = [0.05, 0.10, 0.25, 0.50, 0.75, 0.90, 0.95]
    records = []
    
    for (dongu, cinsi), sub in dff.groupby(["DONGU", "CINSIYET"]):
        orta_nokta = sub["ORTA_NOKTA"].iloc[0]
        n_count = len(sub)
        
        # Ham Ağırlıklı
        raw_qs = weighted_quantile(sub["BMI"], sub["W_MEC"], quantiles_to_calc)
        raw_mean = np.average(sub["BMI"], weights=sub["W_MEC"])
        
        # Yaşa Standardize Edilmiş
        adj_qs = weighted_quantile(sub["BMI"], sub["W_ADJ"], quantiles_to_calc)
        adj_mean = np.average(sub["BMI"], weights=sub["W_ADJ"])
        
        rec = {
            "DONGU": dongu,
            "CINSIYET": "Erkek" if cinsi == 1 else "Kadın",
            "ORTA_NOKTA": orta_nokta,
            "N": n_count,
            "RAW_MEAN": raw_mean,
            "ADJ_MEAN": adj_mean,
            "RAW_P05": raw_qs[0], "ADJ_P05": adj_qs[0],
            "RAW_P50": raw_qs[3], "ADJ_P50": adj_qs[3],
            "RAW_P95": raw_qs[6], "ADJ_P95": adj_qs[6],
            "RAW_P95_P50": raw_qs[6] - raw_qs[3],
            "ADJ_P95_P50": adj_qs[6] - adj_qs[3]
        }
        records.append(rec)
        
    # Toplam (Cinsiyet Birleşik)
    for dongu, sub in dff.groupby("DONGU"):
        orta_nokta = sub["ORTA_NOKTA"].iloc[0]
        n_count = len(sub)
        
        # Cinsiyet birleşik için W_ADJ hesabı:
        total_w = sub["W_MEC"].sum()
        w_adj_comb = sub["W_MEC"].copy()
        for grp, std_w in std_weights.items():
            grp_mask = (sub["YAS_GRUBU"] == grp)
            grp_w = sub.loc[grp_mask, "W_MEC"].sum()
            if grp_w > 0:
                scale_factor = (std_w * total_w) / grp_w
                w_adj_comb.loc[grp_mask] = sub.loc[grp_mask, "W_MEC"] * scale_factor
                
        raw_qs = weighted_quantile(sub["BMI"], sub["W_MEC"], quantiles_to_calc)
        raw_mean = np.average(sub["BMI"], weights=sub["W_MEC"])
        
        adj_qs = weighted_quantile(sub["BMI"], w_adj_comb, quantiles_to_calc)
        adj_mean = np.average(sub["BMI"], weights=w_adj_comb)
        
        rec = {
            "DONGU": dongu,
            "CINSIYET": "Toplam",
            "ORTA_NOKTA": orta_nokta,
            "N": n_count,
            "RAW_MEAN": raw_mean,
            "ADJ_MEAN": adj_mean,
            "RAW_P05": raw_qs[0], "ADJ_P05": adj_qs[0],
            "RAW_P50": raw_qs[3], "ADJ_P50": adj_qs[3],
            "RAW_P95": raw_qs[6], "ADJ_P95": adj_qs[6],
            "RAW_P95_P50": raw_qs[6] - raw_qs[3],
            "ADJ_P95_P50": adj_qs[6] - adj_qs[3]
        }
        records.append(rec)
        
    res_df = pd.DataFrame(records)
    res_df = res_df.sort_values(["CINSIYET", "ORTA_NOKTA"]).reset_index(drop=True)
    
    # İlk döngü (1999-2000) ve Son döngü (2017-Mart2020 / 2021-2023) Karşılaştırması
    print("\n# VA-02d YAŞA STANDARDIZE EDİLMİŞ BMI GENİŞLEME (DILATION) SONUÇLARI")
    print("========================================================================\n")
    
    for cinsi in ["Erkek", "Kadın", "Toplam"]:
        sub_c = res_df[res_df["CINSIYET"] == cinsi]
        first_row = sub_c.iloc[0]
        # 2017-Mart2020 (P_) satırını son satır olarak alalım (pandemi öncesi en sağlam döngü)
        last_row = sub_c[sub_c["DONGU"] == "2017-Mart2020"].iloc[0] if "2017-Mart2020" in sub_c["DONGU"].values else sub_c.iloc[-1]
        
        delta_p50_raw = last_row["RAW_P50"] - first_row["RAW_P50"]
        delta_p95_raw = last_row["RAW_P95"] - first_row["RAW_P95"]
        r_raw = delta_p95_raw / delta_p50_raw
        
        delta_p50_adj = last_row["ADJ_P50"] - first_row["ADJ_P50"]
        delta_p95_adj = last_row["ADJ_P95"] - first_row["ADJ_P95"]
        r_adj = delta_p95_adj / delta_p50_adj
        
        print(f"### {cinsi.upper()} (1999-2000 -> {last_row['DONGU']}):")
        print(f"  * HAM (Unadjusted):")
        print(f"    - Medyan (p50): {first_row['RAW_P50']:.2f} -> {last_row['RAW_P50']:.2f} (Delta = +{delta_p50_raw:.2f})")
        print(f"    - 95. Yuzdelik (p95): {first_row['RAW_P95']:.2f} -> {last_row['RAW_P95']:.2f} (Delta = +{delta_p95_raw:.2f})")
        print(f"    - R (Delta_p95 / Delta_p50) = {r_raw:.2f}")
        print(f"  * YASA STANDARDIZE EDILMIS (2000 U.S. Census Age-Adjusted):")
        print(f"    - Medyan (p50_adj): {first_row['ADJ_P50']:.2f} -> {last_row['ADJ_P50']:.2f} (Delta = +{delta_p50_adj:.2f})")
        print(f"    - 95. Yuzdelik (p95_adj): {first_row['ADJ_P95']:.2f} -> {last_row['ADJ_P95']:.2f} (Delta = +{delta_p95_adj:.2f})")
        print(f"    - R_adj (Delta_p95_adj / Delta_p50_adj) = {r_adj:.2f}")
        print(f"    - Genisleme Farki: p95-p50 farki {first_row['ADJ_P95_P50']:.2f} -> {last_row['ADJ_P95_P50']:.2f} (+{last_row['ADJ_P95_P50'] - first_row['ADJ_P95_P50']:.2f} BMI puani)\n")
        
    out_csv = os.path.join(os.path.dirname(__file__), "..", "cikti", "va02d_yas_standardize_sonuclar.csv")
    res_df.to_csv(out_csv, index=False)
    print(f"Detaylı sonuç tablosu kaydedildi: {out_csv}")

if __name__ == "__main__":
    run_analysis()
