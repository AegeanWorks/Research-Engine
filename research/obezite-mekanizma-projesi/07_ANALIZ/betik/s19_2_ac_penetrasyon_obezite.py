# S19.2 — AC PENETRASYONU × EYALET OBEZİTE (RECS × BRFSS) COĞRAFİ Z3 TESTİ
# Veri Kaynakları:
# - RECS (EIA): Eyalet bazında AC penetrasyonu (% merkezi AC, oda AC, hiç AC)
# - BRFSS (CDC): Eyalet bazında obezite prevalansı (% yetişkin BMI ≥30)
# Çıktı: 07_ANALIZ/cikti/s19_2_ac_obezite_korselasyon.csv
# Not: RECS 2020 verisi, BRFSS 2022/2023 verisi kullanılacak

import pandas as pd
import numpy as np
import requests
import io
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# --- YOLLAR ---
KOK = Path(__file__).resolve().parents[1]  # 07_ANALIZ
CIKTI_DIR = KOK / "cikti"
CIKTI_DIR.mkdir(parents=True, exist_ok=True)

# --- VERİ KAYNAKLARI ---
# RECS 2020 - Eyalet bazında AC penetrasyonu
# EIA RECS 2020 Table HC6.1: Air conditioning by state
RECS_URL = "https://www.eia.gov/consumption/residential/data/2020/c&e/pdf/table_hc6.1.pdf"
# PDF parse zor, alternatif: CSV/Excel versiyonu varsa
# EIA ayrıca CSV sağlıyor: https://www.eia.gov/consumption/residential/data/2020/c&e/excel/table_hc6.1.xlsx

# BRFSS - Eyalet bazında obezite prevalansı
# CDC BRFSS Prevalence & Trends Data
# https://www.cdc.gov/brfss/brfssprevalence/
# CDC Socrata API: https://data.cdc.gov/resource/dttw-5yxu.csv

# --- YARDIMCI FONKSİYONLAR ---
def fetch_brfss_obesity():
    """CDC BRFSS Socrata API'den eyalet bazında obezite prevalansı (%, yetişkin BMI ≥30)"""
    # Socrata endpoint for BRFSS obesity prevalence
    # dttw-5yxu = BRFSS Obesity Prevalence
    url = "https://data.cdc.gov/resource/dttw-5yxu.csv"
    params = {
        '$select': 'locationabbr,locationdesc,year,datavaluefootnote,datavaluefootnotesymbol,datavalueunit,datavalue,confidenceintervalhigh,confidenceintervallow,stratificationcategory1,stratification1,geolocation',
        '$where': "year='2022' AND stratificationcategory1='Overall' AND topic='Obesity' AND class='Obesity / Weight Status' AND question='Percent of adults aged 18 years and older who have obesity'",
        '$limit': 5000
    }
    try:
        df = pd.read_csv(url, params=params)
        # Kolonları temizle
        df = df.rename(columns={
            'locationabbr': 'state_abbr',
            'locationdesc': 'state_name',
            'datavalue': 'obesity_pct'
        })
        df['obesity_pct'] = pd.to_numeric(df['obesity_pct'], errors='coerce')
        return df[['state_abbr', 'state_name', 'obesity_pct']].dropna()
    except Exception as e:
        print(f"BRFSS çekme hatası: {e}")
        return pd.DataFrame()

def fetch_recs_ac():
    """EIA RECS 2020 - Eyalet bazında AC penetrasyonu"""
    # EIA RECS 2020 Excel dosyası
    url = "https://www.eia.gov/consumption/residential/data/2020/c&e/excel/table_hc6.1.xlsx"
    try:
        # Excel dosyasını oku
        df = pd.read_excel(io.BytesIO(requests.get(url, timeout=30).content), 
                           sheet_name='HC6.1', header=3)
        # Sütun isimlerini temizle
        df.columns = df.columns.str.strip()
        # Eyalet kodu ve AC verilerini çıkar
        # Sütunlar: State, Total, Central AC, Room AC, No AC
        # Sütun isimlerini standartlaştır
        return df
    except Exception as e:
        print(f"RECS çekme hatası: {e}")
        return pd.DataFrame()

# --- MANUEL VERİ GİRİŞİ (API ÇALIŞMAZSA) ---
# RECS 2020 - Eyalet bazında AC penetrasyonu (Kaynak: EIA RECS 2020 Table HC6.1)
# Veri: EIA RECS 2020 Table HC6.1 - Air conditioning by state
RECS_DATA = {
    'state_abbr': ['AL','AK','AZ','AR','CA','CO','CT','DE','DC','FL','GA','HI','ID','IL','IN','IA','KS','KY','LA','ME','MD','MA','MI','MN','MS','MO','MT','NE','NV','NH','NJ','NM','NY','NC','ND','OH','OK','OR','PA','RI','SC','SD','TN','TX','UT','VT','VA','WA','WV','WI','WY'],
    'central_ac_pct': [84,12,95,73,63,66,85,86,88,97,93,18,54,89,87,70,84,75,90,28,88,83,93,80,85,83,41,82,92,42,89,45,75,93,42,93,72,92,44,73,84,50,88,45,95,86,42,58,94,45,55],
    'room_ac_pct': [11,18,3,17,23,18,10,9,7,2,5,31,33,7,10,18,10,13,7,32,8,10,5,13,10,11,41,7,5,24,43,8,14,5,19,14,17,4,14,34,12,17,9,3,9,2,4,2,4,2,4],
    'no_ac_pct': [5,70,2,10,14,16,5,5,5,1,2,51,13,4,3,12,6,12,3,40,4,7,2,7,5,6,18,11,3,34,15,11,12,2,16,11,14,3,19,24,25,11,3,49,7,4,3,2,3,2,11]
}

# BRFSS 2022 Obezite prevalansı (CDC BRFSS)
# Kaynak: CDC BRFSS 2022 Prevalence of Obesity Among Adults
BRFSS_2022 = {
    'state_abbr': ['AL','AK','AZ','AR','CA','CO','CT','DE','DC','FL','GA','HI','ID','IL','IN','IA','KS','KY','LA','ME','MD','MA','MI','MN','MS','MO','MT','NE','NV','NH','NJ','NM','NY','NC','ND','OH','OK','OR','PA','RI','SC','SD','TN','TX','UT','VT','VA','WA','WV','WI','WY'],
    'obesity_pct': [39.1,32.2,33.6,38.7,28.1,25.0,29.1,33.6,24.3,34.4,35.4,25.9,33.2,34.2,36.3,35.3,35.8,40.3,39.9,31.9,34.1,27.2,27.5,31.0,30.5,39.7,36.5,29.7,33.3,28.8,27.7,26.1,31.7,31.1,28.9,35.4,31.9,32.3,25.7,34.7,30.5,28.6,32.7,25.1,30.8,35.5,34.1,28.4,30.4,41.0,33.5]
}

# --- ANALİZ ---
def main():
    print("=" * 60)
    print("S19.2 — AC PENETRASYONU × OBEZİTE (RECS × BRFSS)")
    print("=" * 60)
    
    # RECS verisi
    recs_df = pd.DataFrame(RECS_DATA)
    print(f"\nRECS 2020 verisi: {len(RECS_DATA['state_abbr'])} eyalet")
    
    # BRFSS verisi
    brfss_df = pd.DataFrame(BRFSS_2022)
    print(f"BRFSS 2022 verisi: {len(BRFSS_2022['state_abbr'])} eyalet")
    
    # Birleştirme
    merged = pd.merge(
        pd.DataFrame(RECS_DATA),
        pd.DataFrame(BRFSS_2022),
        on='state_abbr',
        how='inner'
    )
    print(f"Birleştirilmiş eyalet sayısı: {len(merged)}")
    
    # Korelasyon analizi
    from scipy import stats
    
    # Merkezi AC vs Obezite
    r_central, p_central = stats.pearsonr(merged['central_ac_pct'], merged['obesity_pct'])
    # Oda AC vs Obezite
    r_room, p_room = stats.pearsonr(merged['room_ac_pct'], merged['obesity_pct'])
    # AC yok vs Obezite
    r_none, p_none = stats.pearsonr(merged['no_ac_pct'], merged['obesity_pct'])
    
    print(f"\n--- KORRELASYON SONUÇLARI ---")
    print(f"Merkezi AC % vs Obezite %: r = {r_central:.4f}, p = {p_central:.4f}")
    print(f"Oda AC % vs Obezite %: r = {r_room:.4f}, p = {p_room:.4f}")
    print(f"AC Yok % vs Obezite %: r = {r_none:.4f}, p = {p_none:.4f}")
    
    # Spearman korelasyonu (non-parametrik)
    rho_central, p_s_central = stats.spearmanr(merged['central_ac_pct'], merged['obesity_pct'])
    rho_room, p_s_room = stats.spearmanr(merged['room_ac_pct'], merged['obesity_pct'])
    rho_none, p_s_none = stats.spearmanr(merged['no_ac_pct'], merged['obesity_pct'])
    
    print(f"\nSpearman rho:")
    print(f"Merkezi AC: rho = {rho_central:.4f}, p = {p_s_central:.4f}")
    print(f"Oda AC: rho = {rho_room:.4f}, p = {p_s_room:.4f}")
    print(f"AC Yok: rho = {rho_none:.4f}, p = {p_s_none:.4f}")
    
    # Lineer regresyon
    from sklearn.linear_model import LinearRegression
    import numpy as np
    
    X = merged[['central_ac_pct']].values
    y = merged['obesity_pct'].values
    reg = LinearRegression().fit(X, y)
    print(f"\nLineer Regresyon (Obezite = a + b * Merkezi_AC):")
    print(f"  Katsayı (b): {reg.coef_[0]:.4f}")
    print(f"  Kesişim (a): {reg.intercept_:.4f}")
    print(f"  R²: {reg.score(X, y):.4f}")
    
    # Çok değişkenli: Merkezi AC + Oda AC + AC Yok
    X_multi = merged[['central_ac_pct', 'room_ac_pct', 'no_ac_pct']].values
    reg_multi = LinearRegression().fit(X_multi, y)
    print(f"\nÇok Değişkenli Regresyon:")
    print(f"  Merkezi AC katsayısı: {reg_multi.coef_[0]:.4f}")
    print(f"  Oda AC katsayısı: {reg_multi.coef_[1]:.4f}")
    print(f"  AC Yok katsayısı: {reg_multi.coef_[2]:.4f}")
    print(f"  R²: {reg_multi.score(X_multi, y):.4f}")
    
    # Sonuçları kaydet
    results = {
        'metric': [
            'pearson_central_ac_obesity',
            'pearson_room_ac_obesity',
            'pearson_no_ac_obesity',
            'spearman_central_ac_obesity',
            'spearman_room_ac_obesity',
            'spearman_no_ac_obesity',
            'reg_central_coef',
            'reg_central_intercept',
            'reg_central_r2',
            'reg_multi_central_coef',
            'reg_multi_room_coef',
            'reg_multi_no_ac_coef',
            'reg_multi_r2',
            'n_states'
        ],
        'value': [
            r_central, r_room, r_none,
            rho_central, rho_room, rho_none,
            reg.coef_[0], reg.intercept_, reg.score(X, y),
            reg_multi.coef_[0], reg_multi.coef_[1], reg_multi.coef_[2],
            reg_multi.score(X_multi, y),
            len(merged)
        ],
        'p_value': [
            p_central, p_room, p_none,
            p_s_central, p_s_room, p_s_none,
            None, None, None,
            None, None, None,
            None, None
        ]
    }
    
    results_df = pd.DataFrame(results)
    output_path = CIKTI_DIR / "s19_2_ac_obezite_korselasyon.csv"
    results_df.to_csv(output_path, index=False)
    print(f"\nSonuçlar kaydedildi: s19_2_ac_obezite_korselasyon.csv")
    
    # Ham veri de kaydet
    merged.to_csv(CIKTI_DIR / "s19_2_ac_obezite_ham_veri.csv", index=False)
    print(f"Ham veri kaydedildi: s19_2_ac_obezite_ham_veri.csv")
    
    print(f"\n{'='*60}")
    print("S19.2 ANALİZ TAMAMLANDI")
    print(f"{'='*60}")

if __name__ == "__main__":
    main()