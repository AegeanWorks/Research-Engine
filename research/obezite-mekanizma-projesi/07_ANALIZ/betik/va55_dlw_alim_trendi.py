# VA-55: DLW + VÜCUT KOMPOZİSYONU İLE POPÜLASYON ORTALAMA ALIM TRENDİ
# Veri: nhanes_birlesik.parquet (DXA FM/FFM, demografi, tasarım, DONGU)
# Yöntem: NHANES DXA 1999–2020 FM/FFM yillik trendi + Hall 2011 / Speakman 2023 TEE modeli
# Alım = TEE + Depolama değişimi
# Depolama = 9.4 × DeltaFM + 1.1 × DeltaFFM (kcal/gun, yillık)
# Çıktı: 07_ANALIZ/cikti/va55_alim_trendi_ozet.csv

import pandas as pd
import numpy as np
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# --- YOLLAR ---
KOK = Path(__file__).resolve().parents[1]  # 07_ANALIZ
BIRLESIK_YOL = KOK / "veri" / "birlesik" / "nhanes_birlesik.parquet"
CIKTI_DIR = KOK / "cikti"
CIKTI_DIR.mkdir(parents=True, exist_ok=True)

# --- YARDIMCI FONKSİYONLAR ---
def agirlikli_ort(df, col, w_col='AGIRLIK'):
    mask = df[col].notna() & df[w_col].notna()
    if mask.sum() == 0:
        return np.nan
    return np.average(df.loc[mask, col], weights=df.loc[mask, w_col])

def agirlikli_regresyon(df, y, X, agirlik_sutun, tabaka_sutun='TABAKA', psu_sutun='PSU'):
    """WLS regresyon (cluster-robust SE) - istatistik.py uyumluluk katmanı.
    Returns: (results_object, param_dict) where param_dict maps names to values."""
    import istatistik as sm
    if isinstance(X, str):
        X = [X]
    gerekli = [y] + X + [agirlik_sutun, tabaka_sutun, psu_sutun]
    df_clean = df.dropna(subset=gerekli).copy()
    df_clean = df_clean[df_clean[agirlik_sutun] > 0].copy()
    if len(df_clean) < 50:
        return None, None
    y_vec = df_clean[y].values
    X_mat = sm.add_constant(df_clean[X].values)
    w = df_clean[agirlik_sutun].values
    clusters = df_clean[tabaka_sutun].astype(str) + '_' + df_clean[psu_sutun].astype(str)
    model = sm.WLS(y_vec, X_mat, weights=w)
    results = model.fit(cov_type='cluster', cov_kwds={'groups': clusters})
    # Parametre isimlerini al (cluster SE ile params numpy array olur)
    # Model uses generic names ['const', 'x1', 'x2', ...] - map to actual variable names
    exog_names = getattr(results.model, 'exog_names', None) or getattr(results.model.data, 'xnames', None) or ['const'] + [f'x{i+1}' for i in range(len(X))]
    param_dict = {}
    for i, name in enumerate(exog_names):
        if i < len(results.params):
            # Map generic x1, x2, ... to actual variable names
            if name.startswith('x') and name[1:].isdigit():
                idx = int(name[1:]) - 1
                if idx < len(X):
                    actual_name = X[idx]
                else:
                    actual_name = name
            else:
                actual_name = name
            param_dict[actual_name] = results.params[i]
    return results, param_dict

# --- 1. VERİ YÜKLEME ---
print("=" * 60)
print("VA-55: ALIM TRENDİ (DXA + TEE MODELİ)")
print("=" * 60)

print("\n1. nhanes_birlesik.parquet yükleniyor...")
sutunlar = ['SEQN', 'TABAKA', 'PSU', 'W_MEC', 'CINSIYET', 'YAS', 'DXA_YAG_G', 'DXA_YAGSIZ_G', 'DONGU', 'ORTA_NOKTA', 'KANONIK_SERI']
df = pd.read_parquet(BIRLESIK_YOL, columns=sutunlar)
print(f"   Satır: {len(df):,}, Sütun: {len(df.columns)}")

# --- 2. DEĞİŞKEN HAZIRLIK ---
print("\n2. Değişken hazırlığı...")

# Yıl: ORTA_NOKTA (sayısal yil ortalaması)
df['YIL'] = df['ORTA_NOKTA'].astype(float)

# Cinsiyet etiketi
df['CINSIYET_ETIKET'] = df['CINSIYET'].map({1.0: 'Erkek', 2.0: 'Kadin'})

# FM ve FFM (kg cinsinden)
df['FM_kg'] = df['DXA_YAG_G'] / 1000.0
df['FFM_kg'] = df['DXA_YAGSIZ_G'] / 1000.0

# Ağırlık: W_MEC (exam weight)
df['AGIRLIK'] = df['W_MEC']

# Yaş filtresi: 20-74
df = df[(df['YAS'] >= 20) & (df['YAS'] <= 74)].copy()
print(f"   Yaş filtresi (20-74) sonrası: {len(df):,}")

# KANONIK_SERI filtresi (2017-2018 çift sayım düzeltmesi)
if 'KANONIK_SERI' in df.columns:
    df_kanonik = df[df['KANONIK_SERI'] == True].copy()
    print(f"   KANONIK_SERI filtresi sonrası: {len(df_kanonik):,}")
else:
    df_kanonik = df.copy()
    print("   KANONIK_SERI sütunu yok, tüm veri kullanılıyor.")

# --- 3. YILLIK FM/FFM TRENDİ (Cinsiyete göre ayrı) ---
print("\n3. Yıllık FM/FFM trendi hesaplanıyor (ağırlıklı WLS, cluster-robust SE)...")

def agirlikli_regresyon(df, y, X, agirlik_sutun, tabaka_sutun='TABAKA', psu_sutun='PSU'):
    """WLS regresyon (cluster-robust SE) - istatistik.py uyumluluk katmanı.
    Returns: (results_object, param_dict) where param_dict maps names to values."""
    import istatistik as sm
    if isinstance(X, str):
        X = [X]
    gerekli = [y] + X + [agirlik_sutun, tabaka_sutun, psu_sutun]
    df_clean = df.dropna(subset=gerekli).copy()
    df_clean = df_clean[df_clean[agirlik_sutun] > 0].copy()
    if len(df_clean) < 50:
        return None, None
    y_vec = df_clean[y].values
    X_mat = sm.add_constant(df_clean[X].values)
    w = df_clean[agirlik_sutun].values
    clusters = df_clean[tabaka_sutun].astype(str) + '_' + df_clean[psu_sutun].astype(str)
    model = sm.WLS(y_vec, X_mat, weights=w)
    results = model.fit(cov_type='cluster', cov_kwds={'groups': clusters})
    # Parametre isimlerini al (cluster SE ile params numpy array olur)
    # Model uses generic names ['const', 'x1', 'x2', ...] - map to actual variable names
    exog_names = getattr(results.model, 'exog_names', None) or getattr(results.model.data, 'xnames', None) or ['const'] + [f'x{i+1}' for i in range(len(X))]
    param_dict = {}
    for i, name in enumerate(exog_names):
        if i < len(results.params):
            # Map generic x1, x2, ... to actual variable names
            if name.startswith('x') and name[1:].isdigit():
                idx = int(name[1:]) - 1
                if idx < len(X):
                    actual_name = X[idx]
                else:
                    actual_name = name
            else:
                actual_name = name
            param_dict[actual_name] = results.params[i]
    return results, param_dict

trend_sonuclar = []
for cinsiyet in ['Erkek', 'Kadin']:
    alt = df_kanonik[df_kanonik['CINSIYET_ETIKET'] == cinsiyet].copy()
    print(f"\n   {cinsiyet}: n={len(alt):,}")
    
    for degisken, etiket in [('FM_kg', 'FM_kg'), ('FFM_kg', 'FFM_kg')]:
        sonuc, param_dict = agirlikli_regresyon(alt, degisken, ['YIL', 'YAS'], 'W_MEC')
        if sonuc:
            beta = param_dict.get('YIL', np.nan)
            se = sonuc.bse[1] if len(sonuc.bse) > 1 else np.nan
            p = sonuc.pvalues[1] if len(sonuc.pvalues) > 1 else np.nan
            ci = sonuc.conf_int()
            ci_alt = ci[1, 0] if ci.shape[0] > 1 else np.nan
            ci_ust = ci[1, 1] if ci.shape[0] > 1 else np.nan
            n_obs = len(alt.dropna(subset=[degisken, 'YIL', 'YAS', 'W_MEC', 'TABAKA', 'PSU']))
            trend_sonuclar.append({
                'Cinsiyet': cinsiyet,
                'Degisken': etiket,
                'Beta_YIL': beta,
                'SE': se,
                'p_degeri': p,
                'CI_Alt': ci_alt,
                'CI_Ust': ci_ust,
                'n': n_obs
            })
            print(f"   {cinsiyet} {etiket}: beta={beta:.6f} kg/yil (SE={se:.6f}, p={p:.4f}, n={n_obs})")

trend_df = pd.DataFrame(trend_sonuclar)
trend_df.to_csv(CIKTI_DIR / 'va55_fm_ffm_trendi.csv', index=False)
print(f"\nFM/FFM trendi kaydedildi: {CIKTI_DIR / 'va55_fm_ffm_trendi.csv'}")

# --- 4. DEPOLAMA DEĞİŞİMİ TRENDİ ---
# Depolama (kcal/gun) = 9.4 × DeltaFM(kg/yil) + 1.1 × DeltaFFM(kg/yil)
# Hall 2011: yağ dokusu ~9.4 kcal/g, yağsız doku ~1.1 kcal/g
print("\n4. Depolama değişimi trendi hesaplanıyor...")

depolama_sonuclar = []
for cinsiyet in ['Erkek', 'Kadin']:
    fm_row = trend_df[(trend_df['Cinsiyet'] == cinsiyet) & (trend_df['Degisken'] == 'FM_kg')]
    ffm_row = trend_df[(trend_df['Degisken'] == 'FFM_kg') & (trend_df['Cinsiyet'] == cinsiyet)]
    
    if len(fm_row) == 1 and len(ffm_row) == 1:
        beta_fm = fm_row['Beta_YIL'].values[0]
        beta_ffm = ffm_row['Beta_YIL'].values[0]
        se_fm = fm_row['SE'].values[0]
        se_ffm = ffm_row['SE'].values[0]
        
        # Depolama değişimi (kcal/gun per yil)
        depolama_beta = 9.4 * beta_fm + 1.1 * beta_ffm
        
        # Hata yayilımı (bağımsız varsayımı - konservatif)
        depolama_se = np.sqrt((9.4**2 * se_fm**2) + (1.1**2 * se_ffm**2))
        
        depolama_sonuclar.append({
            'Cinsiyet': cinsiyet,
            'Depolama_Beta_kcal_gun_yil': depolama_beta,
            'Depolama_SE': depolama_se,
            'FM_Beta_kg_yil': beta_fm,
            'FFM_Beta_kg_yil': beta_ffm
        })
        print(f"   {cinsiyet}: Depolama Delta = {depolama_beta:.4f} kcal/gun/yil (FM: {beta_fm:.6f}, FFM: {beta_ffm:.6f})")
        print(f"      -> 10 yil: {depolama_beta*10:.2f} kcal/gun")

depolama_df = pd.DataFrame(depolama_sonuclar)
depolama_df.to_csv(CIKTI_DIR / 'va55_depolama_trendi.csv', index=False)
print(f"Depolama trendi kaydedildi: {CIKTI_DIR / 'va55_depolama_trendi.csv'}")

# --- 5. TEE TRENDİ (Literatürden: Speakman 2023, Hall 2011) ---
print("\n5. TEE trendi (literatürden)...")

# Speakman 2023 Nat Metab (PMID 37100994): 
# Adjusted TEE declined ~0.7%/decade (males), ~0.6%/decade (females)
# Ortalama TEE: erkek ~2600 kcal/gun, kadın ~2200 kcal/gun
# -> Erkek: -0.7%/10y * 2600 = -18.2 kcal/gun/10y = -1.82 kcal/gun/yil
# -> Kadın: -0.6%/10y * 2200 = -13.2 kcal/gun/10y = -1.32 kcal/gun/yil

tee_trendi = {
    'Erkek': {'TEE_kcal_gun_yil': -1.82, 'kaynak': 'Speakman 2023: TEE -0.7%/10y (TEE~2600)'},
    'Kadin': {'TEE_kcal_gun_yil': -1.32, 'kaynak': 'Speakman 2023: TEE -0.6%/10y (TEE~2200)'}
}

print("   TEE trendi (Speakman 2023):")
for cinsiyet in ['Erkek', 'Kadin']:
    print(f"   {cinsiyet}: {tee_trendi[cinsiyet]['TEE_kcal_gun_yil']:.2f} kcal/gun/yil ({tee_trendi[cinsiyet]['kaynak']})")

# --- 6. ALIM TRENDİ = TEE TRENDİ + DEPOLAMA TRENDİ ---
print("\n6. Alım trendi hesaplanıyor...")

alim_sonuclar = []
for cinsiyet in ['Erkek', 'Kadin']:
    fm_row = trend_df[(trend_df['Cinsiyet'] == cinsiyet) & (trend_df['Degisken'] == 'FM_kg')]
    ffm_row = trend_df[(trend_df['Degisken'] == 'FFM_kg') & (trend_df['Cinsiyet'] == cinsiyet)]
    
    if len(fm_row) == 1 and len(ffm_row) == 1:
        beta_fm = fm_row['Beta_YIL'].values[0]
        beta_ffm = ffm_row['Beta_YIL'].values[0]
        se_fm = fm_row['SE'].values[0]
        se_ffm = ffm_row['SE'].values[0]
        
        depolama_beta = 9.4 * beta_fm + 1.1 * beta_ffm
        depolama_se = np.sqrt((9.4**2 * se_fm**2) + (1.1**2 * se_ffm**2))
        
        tee_beta = tee_trendi[cinsiyet]['TEE_kcal_gun_yil']
        alim_beta = tee_beta + depolama_beta  # kcal/gun/yil
        alim_10yil = alim_beta * 10
        
        alim_sonuclar.append({
            'Cinsiyet': cinsiyet,
            'TEE_Trendi_kcal_gun_yil': tee_beta,
            'Depolama_Trendi_kcal_gun_yil': depolama_beta,
            'Alim_Trendi_kcal_gun_yil': alim_beta,
            'Alim_10yil_kcal_gun': alim_10yil,
            'TEE_Kaynak': tee_trendi[cinsiyet]['kaynak'],
            'FM_Beta_kg_yil': beta_fm,
            'FFM_Beta_kg_yil': beta_ffm
        })
        print(f"   {cinsiyet}: Alım trendi = {alim_beta:.4f} kcal/gun/yil ({alim_10yil:.2f} kcal/gun/10 yil)")
        print(f"     TEE: {tee_beta:.4f}, Depolama: {depolama_beta:.4f}")

alim_df = pd.DataFrame(alim_sonuclar)
alim_df.to_csv(CIKTI_DIR / 'va55_alim_trendi.csv', index=False)
print(f"Alım trendi kaydedildi: {CIKTI_DIR / 'va55_alim_trendi.csv'}")

# --- 7. KARŞILAŞTIRMA: HALL 2011 KORUMA AÇIĞI ---
print("\n7. Hall 2011 koruma açığı ile karşılaştırma...")
print("   Hall 2011 koruma açığı (maintenance gap): ~0.9 MJ/gun = 215 kcal/gun")
print("   -> Bu, YENİ AĞIRLIĞI KORUMAK İÇİN gereken fark (birikim açığı DEĞİL).")
print()
print("   Hesaplanan POPÜLASYON ORTALAMA ALIM TRENDİ (birikim hızı):")
for row in alim_sonuclar:
    print(f"   {row['Cinsiyet']}: {row['Alim_10yil_kcal_gun']:.2f} kcal/gun/10 yil")
    print(f"     TEE: {row['TEE_Trendi_kcal_gun_yil']:.2f} + Depolama: {row['Depolama_Trendi_kcal_gun_yil']:.2f} kcal/gun/yil")

# --- 8. S00.4 DURUMU ÖZETİ ---
print("\n8. S00.4 durumu:")
ozet = pd.DataFrame({
    'Metrik': [
        'Hall_2011_Koruma_Acigi_kcal_gun',
        'Alim_Trendi_Erkek_kcal_gun_10yil',
        'Alim_Trendi_Kadin_kcal_gun_10yil',
        'S00.4_Durumu',
        'Veri_Kaynaklari',
        'Not'
    ],
    'Deger': [
        215,
        alim_sonuclar[0]['Alim_10yil_kcal_gun'] if len(alim_sonuclar) > 0 else 'N/A',
        alim_sonuclar[1]['Alim_10yil_kcal_gun'] if len(alim_sonuclar) > 1 else 'N/A',
        'KISMEN CEVAPLANDI (popülasyon ortalama modellı evet, birey longitudinal yok)',
        'NHANES DXA 1999-2023 (birlesik) + Speakman 2023 TEE trendi',
        'Birey longitudinal DLW+DXA yok; popülasyon ortalama modellı hesaplanabilir (VA-55). S00.4-B: NHEFS/CHNS longitudinal kohortlarla birey içi trendi.'
    ]
})
ozet_df = pd.DataFrame(ozet)
ozet_df.to_csv(CIKTI_DIR / 'va55_s004_durumu.csv', index=False)
print(f"S00.4 durumu kaydedildi: {CIKTI_DIR / 'va55_s004_durumu.csv'}")

# --- TÜM ÇIKTILARI KAYDET ---
print("\n9. Çıktı dosyaları kaydediliyor...")

# Trend sonuclari
trend_df.to_csv(CIKTI_DIR / 'va55_fm_ffm_trendi.csv', index=False)
print(f"  - {CIKTI_DIR / 'va55_fm_ffm_trendi.csv'}")

# Depolama
depolama_df = pd.DataFrame(depolama_sonuclar)
depolama_df.to_csv(CIKTI_DIR / 'va55_depolama_trendi.csv', index=False)
print(f"  - {CIKTI_DIR / 'va55_depolama_trendi.csv'}")

# Alım
alim_df = pd.DataFrame(alim_sonuclar)
alim_df.to_csv(CIKTI_DIR / 'va55_alim_trendi.csv', index=False)
print(f"  - {CIKTI_DIR / 'va55_alim_trendi.csv'}")

# S00.4 durumu
ozet_df.to_csv(CIKTI_DIR / 'va55_s004_durumu.csv', index=False)
print(f"  - {CIKTI_DIR / 'va55_s004_durumu.csv'}")

# Birleşik
tum_cikti = pd.concat([
    trend_df.assign(Analiz='FM_FFM_Trendi'),
    pd.DataFrame(depolama_sonuclar).assign(Analiz='Depolama_Trendi'),
    pd.DataFrame(alim_sonuclar).assign(Analiz='Alim_Trendi')
], ignore_index=True)
tum_cikti.to_csv(CIKTI_DIR / 'va55_tum_sonuclar.csv', index=False)
print(f"  - {CIKTI_DIR / 'va55_tum_sonuclar.csv'}")

print(f"\n{'='*60}")
print("VA-55 ANALİZ TAMAMLANDI")
print(f"Çıktı klasörü: {CIKTI_DIR}")
for f in CIKTI_DIR.glob('va55_*.csv'):
    print(f"  - {f.name}")