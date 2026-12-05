"""
VA-41: Substrat Değişimi, Hepatobiliyer Yük, Ürik Asit, Protein Zırhı ve Barkholt Diyet Kalitesi Analizi
NHANES Mikroveri Tabanında (n=53,189 yetişkin, n=19,415 DXA, n=49,391 Ürik Asit/GGT, n=40,177 hs-CRP)
"""

import pathlib
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import stats

def main():
    root = pathlib.Path(__file__).resolve().parent.parent
    birl_path = root / 'veri' / 'birlesik' / 'nhanes_birlesik.parquet'
    diyet_path = root / 'veri' / 'genis' / 'diyet.parquet'
    out_dir = root / 'cikti'
    out_dir.mkdir(parents=True, exist_ok=True)

    print("Veri setleri yükleniyor...")
    df_b = pd.read_parquet(birl_path)
    df_d = pd.read_parquet(diyet_path)

    cols_d = [
        'SEQN', 'DR1TKCAL', 'DR1TPROT', 'DR1TCARB', 'DR1TFIBE',
        'DR1TTFAT', 'DR1TSFAT', 'DR1TSODI', 'DR1TPOTA', 'WTDRD1'
    ]
    df = pd.merge(df_b, df_d[cols_d], on='SEQN', how='inner')

    # Filtreler: 18+ yaş, gebe olmayan, geçerli kalori (500-5000 kcal)
    df = df[
        (df['YAS'] >= 18) &
        (df['GEBE'] != 1) &
        (df['DR1TKCAL'] >= 500) &
        (df['DR1TKCAL'] <= 5000)
    ].copy()

    # Türetilmiş Değişkenler
    df['KARB_PCT'] = (df['DR1TCARB'] * 4.0) / df['DR1TKCAL'] * 100.0
    df['PROT_PCT'] = (df['DR1TPROT'] * 4.0) / df['DR1TKCAL'] * 100.0
    df['FAT_PCT'] = (df['DR1TTFAT'] * 9.0) / df['DR1TKCAL'] * 100.0
    df['SFAT_PCT'] = (df['DR1TSFAT'] * 9.0) / df['DR1TKCAL'] * 100.0
    df['LIF_YOG'] = df['DR1TFIBE'] / df['DR1TKCAL'] * 1000.0
    df['NA_K_ORAN'] = df['DR1TSODI'] / (df['DR1TPOTA'] + 1e-5)
    df['FFMI'] = (df['DXA_YAGSIZ_G'] / 1000.0) / ((df['BOY'] / 100.0) ** 2)
    df['YAG_KAS_ORANI'] = df['DXA_YAG_G'] / (df['DXA_YAGSIZ_G'] + 1e-5)
    df['LOG_CRP'] = np.log(df['CRP_MGL'] + 0.01)

    # Karbonhidrat Dilimleri
    df['KARB_GRUP'] = pd.cut(
        df['KARB_PCT'],
        bins=[0, 20, 45, 60, 100],
        labels=['Keto/VLC (<20%)', 'Low Carb (20-45%)', 'Mod Carb (45-60%)', 'High Carb (>=60%)']
    )
    df['PROT_GRUP'] = pd.cut(
        df['PROT_PCT'],
        bins=[0, 15, 20, 100],
        labels=['Low Prot (<15%)', 'Mod Prot (15-20%)', 'High Prot (>=20%)']
    )

    print(f"Uygun yetişkin örneklem: {len(df)}")

    # -------------------------------------------------------------
    # 1. TEMEL BİYOKİMYASAL VE METABOLİK KATMANLAR (Grup İstatistikleri)
    # -------------------------------------------------------------
    grp_stats = df.groupby('KARB_GRUP', observed=False).agg(
        n=('SEQN', 'count'),
        karb_mean=('KARB_PCT', 'mean'),
        lif_yog_mean=('LIF_YOG', 'mean'),
        na_k_mean=('NA_K_ORAN', 'mean'),
        uric_mean=('URIK_ASIT', 'mean'),
        uric_std=('URIK_ASIT', 'std'),
        uric_med=('URIK_ASIT', 'median'),
        ggt_mean=('GGT', 'mean'),
        ggt_med=('GGT', 'median'),
        alt_mean=('ALT', 'mean'),
        ast_mean=('AST', 'mean'),
        osmo_mean=('OZMOLALITE', 'mean'),
        ldl_mean=('LDL', 'mean'),
        hdl_mean=('HDL', 'mean'),
        tg_hdl_mean=('TG_HDL', 'mean'),
        crp_mean=('CRP_MGL', 'mean'),
        crp_med=('CRP_MGL', 'median')
    ).reset_index()

    grp_stats.to_csv(out_dir / 'va41_karb_katmanlari_biyokimya.csv', index=False)
    print("Grup istatistikleri kaydedildi.")

    # -------------------------------------------------------------
    # 2. HİPOTEZ 1: ÜRİK ASİT RETANSİYONU VE YARIŞMALI BLOKAJ
    # -------------------------------------------------------------
    sub_uric = df.dropna(subset=['URIK_ASIT', 'KARB_PCT', 'PROT_PCT', 'BMI', 'YAS', 'CINSIYET', 'DR1TKCAL']).copy()
    mod_uric = smf.ols(
        'URIK_ASIT ~ KARB_PCT + PROT_PCT + BMI + YAS + C(CINSIYET) + DR1TKCAL',
        data=sub_uric
    ).fit()
    print("\n--- MODEL 1: ÜRİK ASİT ---")
    print(mod_uric.summary().tables[1])

    # -------------------------------------------------------------
    # 3. HİPOTEZ 2: HEPATOBİLİYER STRES VE GLUTATİON DÖNGÜSÜ (GGT)
    # -------------------------------------------------------------
    sub_ggt = df.dropna(subset=['GGT', 'KARB_PCT', 'BMI', 'YAS', 'CINSIYET', 'DR1TKCAL']).copy()
    sub_ggt['LOG_GGT'] = np.log(sub_ggt['GGT'] + 1.0)
    mod_ggt = smf.ols(
        'LOG_GGT ~ KARB_PCT + BMI + YAS + C(CINSIYET) + DR1TKCAL',
        data=sub_ggt
    ).fit()
    print("\n--- MODEL 2: GGT (LOG_GGT) ---")
    print(mod_ggt.summary().tables[1])

    # -------------------------------------------------------------
    # 4. HİPOTEZ 3: BARKHOLT 2019 DİYET MATRİKSİ VS KALORİ (hs-CRP)
    # -------------------------------------------------------------
    sub_crp = df.dropna(subset=['LOG_CRP', 'DR1TKCAL', 'LIF_YOG', 'NA_K_ORAN', 'SFAT_PCT', 'BMI', 'YAS', 'CINSIYET']).copy()
    mod_barkholt = smf.ols(
        'LOG_CRP ~ DR1TKCAL + LIF_YOG + NA_K_ORAN + SFAT_PCT + BMI + YAS + C(CINSIYET)',
        data=sub_crp
    ).fit()
    print("\n--- MODEL 3: BARKHOLT DİYET MATRİKSİ VS KALORİ ---")
    print(mod_barkholt.summary().tables[1])

    # -------------------------------------------------------------
    # 5. HİPOTEZ 4: PROTEİN ZIRHI (PROTEIN SHIELD) VE FFMI KORUNMASI
    # -------------------------------------------------------------
    sub_dxa = df.dropna(subset=['FFMI', 'KARB_PCT', 'PROT_PCT', 'BMI', 'YAS', 'CINSIYET']).copy()
    mod_prot_shield = smf.ols(
        'FFMI ~ KARB_PCT * PROT_PCT + BMI + YAS + C(CINSIYET)',
        data=sub_dxa
    ).fit()
    print("\n--- MODEL 4: PROTEİN ZIRHI VE FFMI ---")
    print(mod_prot_shield.summary().tables[1])

    # 2D Matrix İncelemesi: Karbonhidrat x Protein
    dxa_matrix = sub_dxa.groupby(['KARB_GRUP', 'PROT_GRUP'], observed=False).agg(
        n=('SEQN', 'count'),
        ffmi_mean=('FFMI', 'mean'),
        ffmi_std=('FFMI', 'std'),
        yag_kas_mean=('YAG_KAS_ORANI', 'mean')
    ).reset_index()
    dxa_matrix.to_csv(out_dir / 'va41_karb_protein_dxa_matrisi.csv', index=False)

    # -------------------------------------------------------------
    # 6. HİPOTEZ 5: LEAN MASS HYPER-RESPONDER (LMHR) / LDL x BMI ETKİLEŞİMİ
    # -------------------------------------------------------------
    sub_ldl = df.dropna(subset=['LDL', 'KARB_PCT', 'BMI', 'YAS', 'CINSIYET']).copy()
    mod_lmhr = smf.ols(
        'LDL ~ KARB_PCT * BMI + YAS + C(CINSIYET)',
        data=sub_ldl
    ).fit()
    print("\n--- MODEL 5: LMHR (LDL ~ KARB * BMI) ---")
    print(mod_lmhr.summary().tables[1])

    # Sonuçların Özeti CSV
    results_summary = pd.DataFrame([
        {
            'Hipotez': 'H1: Ürik Asit Retansiyonu',
            'Model': 'URIK_ASIT ~ KARB_PCT + PROT_PCT + BMI + YAS + Cinsiyet + KCAL',
            'Örneklem': len(sub_uric),
            'Katsayı_Karb': mod_uric.params['KARB_PCT'],
            'P_Karb': mod_uric.pvalues['KARB_PCT'],
            'Katsayı_Prot': mod_uric.params['PROT_PCT'],
            'P_Prot': mod_uric.pvalues['PROT_PCT']
        },
        {
            'Hipotez': 'H2: Hepatobiliyer Yük (GGT)',
            'Model': 'LOG_GGT ~ KARB_PCT + BMI + YAS + Cinsiyet + KCAL',
            'Örneklem': len(sub_ggt),
            'Katsayı_Karb': mod_ggt.params['KARB_PCT'],
            'P_Karb': mod_ggt.pvalues['KARB_PCT'],
            'Katsayı_Prot': np.nan,
            'P_Prot': np.nan
        },
        {
            'Hipotez': 'H3: Barkholt Diyet Matriksi (Lif vs Kalori)',
            'Model': 'LOG_CRP ~ KCAL + LIF_YOG + NA_K_ORAN + SFAT_PCT + BMI + YAS + Cinsiyet',
            'Örneklem': len(sub_crp),
            'Katsayı_Karb': mod_barkholt.params['LIF_YOG'],
            'P_Karb': mod_barkholt.pvalues['LIF_YOG'],
            'Katsayı_Prot': mod_barkholt.params['DR1TKCAL'],
            'P_Prot': mod_barkholt.pvalues['DR1TKCAL']
        },
        {
            'Hipotez': 'H4: Protein Zırhı (FFMI Korunması)',
            'Model': 'FFMI ~ KARB_PCT * PROT_PCT + BMI + YAS + Cinsiyet',
            'Örneklem': len(sub_dxa),
            'Katsayı_Karb': mod_prot_shield.params['KARB_PCT'],
            'P_Karb': mod_prot_shield.pvalues['KARB_PCT'],
            'Katsayı_Prot': mod_prot_shield.params['KARB_PCT:PROT_PCT'],
            'P_Prot': mod_prot_shield.pvalues['KARB_PCT:PROT_PCT']
        },
        {
            'Hipotez': 'H5: LMHR Fenotipi (LDL x BMI)',
            'Model': 'LDL ~ KARB_PCT * BMI + YAS + Cinsiyet',
            'Örneklem': len(sub_ldl),
            'Katsayı_Karb': mod_lmhr.params['KARB_PCT:BMI'],
            'P_Karb': mod_lmhr.pvalues['KARB_PCT:BMI'],
            'Katsayı_Prot': mod_lmhr.params['KARB_PCT'],
            'P_Prot': mod_lmhr.pvalues['KARB_PCT']
        }
    ])
    results_summary.to_csv(out_dir / 'va41_hipotez_ozetleri.csv', index=False)
    print("\nVA-41 analizi başarıyla tamamlandı ve çıktılar kaydedildi.")

if __name__ == '__main__':
    main()
