"""
VA-42: Egzersiz Yoğunluğu (HIIT/Vigorous vs Moderate), Yağsız Kütle (FFMI),
Karaciğer Yağlanması İndeksi (Bedogni FLI), İnsülin Duyarlılığı ve Şeker/Lif Oranı Analizi
NHANES Mikroveri Tabanında (n=48,240 FLI, n=39,159 GPAQ Egzersiz, n=10,895 DXA, n=36,708 Kan Basıncı)
"""

import pathlib
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

def main():
    root = pathlib.Path(__file__).resolve().parent.parent
    birl_path = root / 'veri' / 'birlesik' / 'nhanes_birlesik.parquet'
    diyet_path = root / 'veri' / 'genis' / 'diyet.parquet'
    anket_path = root / 'veri' / 'genis' / 'anket.parquet'
    vucut_path = root / 'veri' / 'genis' / 'vucut.parquet'
    out_dir = root / 'cikti'
    out_dir.mkdir(parents=True, exist_ok=True)

    print("Veri setleri yükleniyor...")
    df_b = pd.read_parquet(birl_path)
    df_d = pd.read_parquet(diyet_path)
    df_a = pd.read_parquet(anket_path)
    df_v = pd.read_parquet(vucut_path)

    # Birleştirme
    cols_d = ['SEQN', 'DR1TKCAL', 'DR1TCARB', 'DR1TSUGR', 'DR1TFIBE', 'DR1TSODI', 'DR1TPOTA', 'DR1TPROT', 'WTDRD1']
    cols_a = ['SEQN', 'PAQ650', 'PAQ665']
    cols_v = ['SEQN', 'BPXSY1', 'BPXDI1']

    m = pd.merge(df_b, df_d[cols_d], on='SEQN', how='inner')
    m = pd.merge(m, df_a[cols_a], on='SEQN', how='inner')
    m = pd.merge(m, df_v[cols_v], on='SEQN', how='inner')

    # Filtreler: Yetişkinler (>=18), gebe olmayan, geçerli kalori (500-5000 kcal)
    m = m[
        (m['YAS'] >= 18) &
        (m['GEBE'] != 1) &
        (m['DR1TKCAL'] >= 500) &
        (m['DR1TKCAL'] <= 5000)
    ].copy()

    # Değişken Türetmeleri
    m['VIGOROUS'] = (m['PAQ650'] == 1).astype(int)
    m['MODERATE'] = (m['PAQ665'] == 1).astype(int)
    m['KARB_PCT'] = (m['DR1TCARB'] * 4.0) / m['DR1TKCAL'] * 100.0
    m['SEKER_PCT'] = (m['DR1TSUGR'] * 4.0) / m['DR1TKCAL'] * 100.0
    m['NISASTA_PCT'] = ((m['DR1TCARB'] - m['DR1TSUGR']) * 4.0) / m['DR1TKCAL'] * 100.0
    m['LIF_YOG'] = m['DR1TFIBE'] / m['DR1TKCAL'] * 1000.0
    m['NA_K_ORAN'] = m['DR1TSODI'] / (m['DR1TPOTA'] + 1e-5)
    m['SEKER_LIF_ORAN'] = m['DR1TSUGR'] / (m['DR1TFIBE'] + 0.1)

    m['FFMI'] = (m['DXA_YAGSIZ_G'] / 1000.0) / ((m['BOY'] / 100.0) ** 2)
    m['YAG_KAS_ORANI'] = m['DXA_YAG_G'] / (m['DXA_YAGSIZ_G'] + 1e-5)
    m['LOG_HOMA'] = np.log(m['HOMA_IR'] + 0.01)
    m['LOG_GGT'] = np.log(m['GGT'] + 1.0)
    m['LOG_CRP'] = np.log(m['CRP_MGL'] + 0.01)
    m['LOG_TG_HDL'] = np.log(m['TG_HDL'] + 0.01)

    # Fatty Liver Index (Bedogni FLI)
    # y = 0.953*ln(TG) + 0.139*BMI + 0.718*ln(GGT) + 0.053*Waist - 15.745
    mask_fli = (m['TG_RASTGELE'] > 0) & (m['GGT'] > 0) & (m['BEL'] > 0) & (m['BMI'] > 0)
    m['FLI'] = np.nan
    y = (0.953 * np.log(m.loc[mask_fli, 'TG_RASTGELE']) +
         0.139 * m.loc[mask_fli, 'BMI'] +
         0.718 * np.log(m.loc[mask_fli, 'GGT']) +
         0.053 * m.loc[mask_fli, 'BEL'] - 15.745)
    m.loc[mask_fli, 'FLI'] = (np.exp(y) / (1.0 + np.exp(y))) * 100.0

    print(f"Toplam uygun örneklem: {len(m)}")

    # -------------------------------------------------------------
    # 1. HİPOTEZ 1: EGZERSİZ YOĞUNLUĞU VE DXA VÜCUT KOMPOZİSYONU (G13-G14)
    # -------------------------------------------------------------
    sub_dxa = m[(m['PAQ650'].isin([1, 2])) & (m['PAQ665'].isin([1, 2]))].dropna(
        subset=['DXA_YAG_PCT', 'FFMI', 'BMI', 'YAS', 'CINSIYET', 'DR1TKCAL']
    ).copy()
    print(f"\nDXA Örneklem: {len(sub_dxa)}")

    mod_yag = smf.ols(
        'DXA_YAG_PCT ~ VIGOROUS + MODERATE + KARB_PCT + BMI + YAS + C(CINSIYET) + DR1TKCAL',
        data=sub_dxa
    ).fit()
    print("--- MODEL 1A: DXA YAĞ YÜZDESİ (VIGOROUS vs MODERATE) ---")
    print(mod_yag.summary().tables[1])

    mod_ffmi = smf.ols(
        'FFMI ~ VIGOROUS + MODERATE + KARB_PCT + BMI + YAS + C(CINSIYET) + DR1TKCAL',
        data=sub_dxa
    ).fit()
    print("\n--- MODEL 1B: DXA FFMI (KAS KÜTLESİ İNDEKSİ) ---")
    print(mod_ffmi.summary().tables[1])

    # -------------------------------------------------------------
    # 2. HİPOTEZ 2: EGZERSİZ YOĞUNLUĞU VE BEL ÇEVRESİ / SANTRAL YAĞ (G13)
    # -------------------------------------------------------------
    sub_bel = m[(m['PAQ650'].isin([1, 2])) & (m['PAQ665'].isin([1, 2]))].dropna(
        subset=['BEL', 'BMI', 'YAS', 'CINSIYET', 'DR1TKCAL']
    ).copy()
    mod_bel = smf.ols(
        'BEL ~ VIGOROUS + MODERATE + KARB_PCT + BMI + YAS + C(CINSIYET) + DR1TKCAL',
        data=sub_bel
    ).fit()
    print("\n--- MODEL 2: BEL ÇEVRESİ (VIGOROUS vs MODERATE) ---")
    print(mod_bel.summary().tables[1])

    # -------------------------------------------------------------
    # 3. HİPOTEZ 3: EGZERSİZ YOĞUNLUĞU VE FATTY LIVER INDEX (FLI)
    # -------------------------------------------------------------
    sub_fli = m[(m['PAQ650'].isin([1, 2])) & (m['PAQ665'].isin([1, 2]))].dropna(
        subset=['FLI', 'LIF_YOG', 'KARB_PCT', 'YAS', 'CINSIYET', 'DR1TKCAL']
    ).copy()
    print(f"\nFLI Örneklem: {len(sub_fli)}")

    mod_fli = smf.ols(
        'FLI ~ VIGOROUS + MODERATE + KARB_PCT + LIF_YOG + YAS + C(CINSIYET) + DR1TKCAL',
        data=sub_fli
    ).fit()
    print("--- MODEL 3: FATTY LIVER INDEX (FLI) ---")
    print(mod_fli.summary().tables[1])

    # -------------------------------------------------------------
    # 4. HİPOTEZ 4: HOMA-IR VE GGT (SİTOZOLİK REDÜKTİF STRES BOŞALTIMI)
    # -------------------------------------------------------------
    sub_homa = m[(m['PAQ650'].isin([1, 2])) & (m['PAQ665'].isin([1, 2]))].dropna(
        subset=['LOG_HOMA', 'BMI', 'YAS', 'CINSIYET', 'DR1TKCAL']
    ).copy()
    mod_homa = smf.ols(
        'LOG_HOMA ~ VIGOROUS + MODERATE + KARB_PCT + BMI + YAS + C(CINSIYET) + DR1TKCAL',
        data=sub_homa
    ).fit()
    print("\n--- MODEL 4: HOMA-IR ---")
    print(mod_homa.summary().tables[1])

    # -------------------------------------------------------------
    # 5. HİPOTEZ 5: ŞEKER / LİF ORANI VE İNFLAMASYON / DİSLİPİDEMİ (G03-G06)
    # -------------------------------------------------------------
    sub_ratio = m.dropna(subset=['LOG_CRP', 'LOG_TG_HDL', 'SEKER_LIF_ORAN', 'BMI', 'YAS', 'CINSIYET', 'DR1TKCAL']).copy()
    mod_crp = smf.ols(
        'LOG_CRP ~ SEKER_LIF_ORAN + BMI + YAS + C(CINSIYET) + DR1TKCAL',
        data=sub_ratio
    ).fit()
    print("\n--- MODEL 5A: hs-CRP ~ ŞEKER/LİF ORANI ---")
    print(mod_crp.summary().tables[1])

    mod_tghdl = smf.ols(
        'LOG_TG_HDL ~ SEKER_LIF_ORAN + BMI + YAS + C(CINSIYET) + DR1TKCAL',
        data=sub_ratio
    ).fit()
    print("\n--- MODEL 5B: TG/HDL ~ ŞEKER/LİF ORANI ---")
    print(mod_tghdl.summary().tables[1])

    # -------------------------------------------------------------
    # 6. HİPOTEZ 6: DİYET SODYUM/POTASYUM ORANI VE SİSTOLİK KAN BASINCI (G09)
    # -------------------------------------------------------------
    sub_bp = m.dropna(subset=['BPXSY1', 'NA_K_ORAN', 'LIF_YOG', 'BMI', 'YAS', 'CINSIYET', 'DR1TKCAL']).copy()
    mod_sbp = smf.ols(
        'BPXSY1 ~ NA_K_ORAN + LIF_YOG + VIGOROUS + MODERATE + BMI + YAS + C(CINSIYET) + DR1TKCAL',
        data=sub_bp
    ).fit()
    print("\n--- MODEL 6: SİSTOLİK KAN BASINCI ~ NA/K ORANI VE LİF ---")
    print(mod_sbp.summary().tables[1])

    # Sonuçların Özeti CSV Kaydı
    summary_data = [
        {
            'Sonlanim': 'DXA Yağ %',
            'Orneklem': len(sub_dxa),
            'Vigorous_Katsayi': mod_yag.params['VIGOROUS'],
            'Vigorous_P': mod_yag.pvalues['VIGOROUS'],
            'Moderate_Katsayi': mod_yag.params['MODERATE'],
            'Moderate_P': mod_yag.pvalues['MODERATE'],
            'Oran_Vig_vs_Mod': abs(mod_yag.params['VIGOROUS']) / (abs(mod_yag.params['MODERATE']) + 1e-5)
        },
        {
            'Sonlanim': 'DXA FFMI (Kas)',
            'Orneklem': len(sub_dxa),
            'Vigorous_Katsayi': mod_ffmi.params['VIGOROUS'],
            'Vigorous_P': mod_ffmi.pvalues['VIGOROUS'],
            'Moderate_Katsayi': mod_ffmi.params['MODERATE'],
            'Moderate_P': mod_ffmi.pvalues['MODERATE'],
            'Oran_Vig_vs_Mod': abs(mod_ffmi.params['VIGOROUS']) / (abs(mod_ffmi.params['MODERATE']) + 1e-5)
        },
        {
            'Sonlanim': 'Bel Çevresi (cm)',
            'Orneklem': len(sub_bel),
            'Vigorous_Katsayi': mod_bel.params['VIGOROUS'],
            'Vigorous_P': mod_bel.pvalues['VIGOROUS'],
            'Moderate_Katsayi': mod_bel.params['MODERATE'],
            'Moderate_P': mod_bel.pvalues['MODERATE'],
            'Oran_Vig_vs_Mod': abs(mod_bel.params['VIGOROUS']) / (abs(mod_bel.params['MODERATE']) + 1e-5)
        },
        {
            'Sonlanim': 'Fatty Liver Index (FLI)',
            'Orneklem': len(sub_fli),
            'Vigorous_Katsayi': mod_fli.params['VIGOROUS'],
            'Vigorous_P': mod_fli.pvalues['VIGOROUS'],
            'Moderate_Katsayi': mod_fli.params['MODERATE'],
            'Moderate_P': mod_fli.pvalues['MODERATE'],
            'Oran_Vig_vs_Mod': abs(mod_fli.params['VIGOROUS']) / (abs(mod_fli.params['MODERATE']) + 1e-5)
        },
        {
            'Sonlanim': 'HOMA-IR (log)',
            'Orneklem': len(sub_homa),
            'Vigorous_Katsayi': mod_homa.params['VIGOROUS'],
            'Vigorous_P': mod_homa.pvalues['VIGOROUS'],
            'Moderate_Katsayi': mod_homa.params['MODERATE'],
            'Moderate_P': mod_homa.pvalues['MODERATE'],
            'Oran_Vig_vs_Mod': abs(mod_homa.params['VIGOROUS']) / (abs(mod_homa.params['MODERATE']) + 1e-5)
        }
    ]

    df_summary = pd.DataFrame(summary_data)
    df_summary.to_csv(out_dir / 'va42_egzersiz_yogunlugu_ozet.csv', index=False)

    df_biomarkers = pd.DataFrame([
        {
            'Model': 'LOG_CRP ~ SEKER_LIF_ORAN',
            'Orneklem': len(sub_ratio),
            'Katsayi': mod_crp.params['SEKER_LIF_ORAN'],
            'P_Degeri': mod_crp.pvalues['SEKER_LIF_ORAN']
        },
        {
            'Model': 'LOG_TG_HDL ~ SEKER_LIF_ORAN',
            'Orneklem': len(sub_ratio),
            'Katsayi': mod_tghdl.params['SEKER_LIF_ORAN'],
            'P_Degeri': mod_tghdl.pvalues['SEKER_LIF_ORAN']
        },
        {
            'Model': 'BPXSY1 ~ NA_K_ORAN',
            'Orneklem': len(sub_bp),
            'Katsayi': mod_sbp.params['NA_K_ORAN'],
            'P_Degeri': mod_sbp.pvalues['NA_K_ORAN']
        },
        {
            'Model': 'BPXSY1 ~ LIF_YOG',
            'Orneklem': len(sub_bp),
            'Katsayi': mod_sbp.params['LIF_YOG'],
            'P_Degeri': mod_sbp.pvalues['LIF_YOG']
        }
    ])
    df_biomarkers.to_csv(out_dir / 'va42_biyobelirtec_ozet.csv', index=False)

    print("\nVA-42 analizi başarıyla tamamlandı ve çıktılar cikti/ dizinine kaydedildi.")

if __name__ == '__main__':
    main()
