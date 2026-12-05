"""
VA-40: DÜŞÜK KARBONHİDRAT / KETOJENİK DİYET, VÜCUT KOMPOZİSYONU (FFM),
       LİF BARİYERİ VE ENFLAMASYON (NHANES 2003–2018)
======================================================================

§8 zorunlu analiz öncesi plan
------------------------------

**Birincil sonlanım 1 (Sonnenburg Mukus Hasadı / Lif Çöküşü):**
  NHANES 2003–2018 yetişkinlerinde (20–74 yaş) karbonhidrat alım yüzdesi
  kategorilerine göre (VLC/Keto: <20%, Düşük KH: 20–35%, Orta: 35–50%,
  Yüksek: 50–65%, Çok Yüksek: >65%) ağırlıklı lif yoğunluğu (g/1000 kcal).
  Hipotez: Ketojenik/VLC diyet tüketenler, VA-39'da tanımlanan 5.0 g/1000 kcal
  bariyer kalkanının (Q1 risk bölgesi) altına çöker.

**Birincil sonlanım 2 (DXA Vücut Kompozisyonu ve FFM):**
  DXA ölçümlü yetişkinlerde (n=17.087), BMI, yaş ve cinsiyet kontrolü altında
  karbonhidrat yüzdesinin DXA Yağ Yüzdesi ve Yağ/Yağsız Kütle Oranı üzerindeki
  WLS regresyon katsayısı.

**Birincil sonlanım 3 (hs-CRP ve Lif Tamponlama Etkileşimi):**
  hs-CRP (n=34.770) üzerinde karbonhidrat yüzdesi ve lif yoğunluğunun
  bağımsız ve ortak etkileri. Hipotez: Karbonhidrat kısıtlamasının potansiyel
  anti-enflamatuar etkisi, eşzamanlı lif çöküşü nedeniyle serbest yaşamda dengelenir.

**İkincil sonlanım 4 (Dulloo Aşımı / Kilo Döngüsü İlişkisi):**
  WHQ225 kilo döngüsü sayısı (10+ lb kayıp/kazanç sıklığı) ile diyet karbonhidrat
  yüzdesi arasındaki ilişki.

**Önceden yazılmış yorum kuralı:**
  - VLC/Keto (<20%) lif yoğunluğu < 5.0 g/1000 kcal çıkarsa -> Sonnenburg bariyer
    çöküşü hipotezi DESTEKLENİR.
  - Sabit BMI'de karbonhidrat düşüşü DXA yağ yüzdesini artırıyorsa (veya FFMI'yi
    düşürüyorsa, p < 0.01) -> Hall/Dulloo FFM kaybı hipotezi DESTEKLENİR.
  - Kilo döngüsü arttıkça karbonhidrat yüzdesi anlamlı düşüyorsa (p < 0.001) ->
    Kronik döngü yapanların düşük karbonhidrata yönelme imzası DOĞRULANIR.

**Sınırlamalar:**
  1. Kesitsel tasarım - ters nedensellik (yüksek kiloluların düşük KH seçmesi).
  2. 24 saatlik tek gün hatırlama (öz-bildirim).
  3. Serum BHB doğrudan ölçülmemiştir; ketojenik durum makrobesin eşiğinden türetilmiştir.
"""

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import pandas as pd
import numpy as np
import statsmodels.api as sm
import statsmodels.formula.api as smf

def weighted_mean(df, val_col, weight_col='W_MEC'):
    sub = df.dropna(subset=[val_col, weight_col])
    if len(sub) == 0:
        return np.nan
    return np.sum(sub[val_col] * sub[weight_col]) / np.sum(sub[weight_col])

def weighted_geom_mean(df, val_col, weight_col='W_MEC'):
    sub = df.dropna(subset=[val_col, weight_col])
    sub = sub[sub[val_col] > 0]
    if len(sub) == 0:
        return np.nan
    log_vals = np.log(sub[val_col])
    return np.exp(np.sum(log_vals * sub[weight_col]) / np.sum(sub[weight_col]))

print("--> Veri dosyaları yükleniyor...")
ana = pd.read_parquet('veri/birlesik/nhanes_birlesik.parquet')
diyet = pd.read_parquet('veri/genis/diyet.parquet')
whq = pd.read_parquet('veri/birlesik/nhanes_whq_2015_2018.parquet')

# 1. Ana veri birleştirme
cols_ana = ['SEQN', 'YAS', 'CINSIYET', 'BMI', 'BOY', 'KILO', 'W_MEC', 'PSU', 'TABAKA', 
            'CRP_MGL', 'DXA_YAGSIZ_G', 'DXA_YAG_G', 'DXA_YAG_PCT']
cols_diyet = ['SEQN', 'DR1TKCAL', 'DR1TCARB', 'DR1TPROT', 'DR1TTFAT', 'DR1TSFAT', 'DR1TFIBE']

df = pd.merge(ana[cols_ana], diyet[cols_diyet], on='SEQN', how='inner')

# Erişkin filtre: 20-74 yaş, geçerli kalori (600-6000 kcal), geçerli ağırlık
df = df[(df['YAS'] >= 20) & (df['YAS'] <= 74) & 
        (df['DR1TKCAL'] >= 600) & (df['DR1TKCAL'] <= 6000) & 
        df['W_MEC'].notna() & df['BMI'].notna()]

print(f"Analitik örneklem: {len(df):,} yetişkin")

# Makrobesin oranları
df['carb_pct'] = (df['DR1TCARB'] * 4.0 / df['DR1TKCAL']) * 100.0
df['fat_pct'] = (df['DR1TTFAT'] * 9.0 / df['DR1TKCAL']) * 100.0
df['prot_pct'] = (df['DR1TPROT'] * 4.0 / df['DR1TKCAL']) * 100.0
df['sfat_pct'] = (df['DR1TSFAT'] * 9.0 / df['DR1TKCAL']) * 100.0
df['fiber_density'] = (df['DR1TFIBE'] / df['DR1TKCAL']) * 1000.0
df['prot_g_kg'] = df['DR1TPROT'] / df['KILO']

# Karbonhidrat kategorileri
bins = [0, 20, 35, 50, 65, 100]
labels = ['VLC_Keto (<20%)', 'Low_Carb (20-35%)', 'Moderate (35-50%)', 'High (50-65%)', 'Very_High (>65%)']
df['carb_cat'] = pd.cut(df['carb_pct'], bins=bins, labels=labels)

# -------------------------------------------------------------
# BÖLÜM 1: KATEGORİK AĞIRLIKLI ORTALAMALAR
# -------------------------------------------------------------
print("\n--> Bölüm 1: Karbonhidrat kategorilerine göre ağırlıklı profiller...")
summary_rows = []

for cat in labels:
    sub = df[df['carb_cat'] == cat]
    n = len(sub)
    bmi_m = weighted_mean(sub, 'BMI')
    fiber_m = weighted_mean(sub, 'fiber_density')
    fat_m = weighted_mean(sub, 'fat_pct')
    sfat_m = weighted_mean(sub, 'sfat_pct')
    prot_m = weighted_mean(sub, 'prot_pct')
    prot_gkg_m = weighted_mean(sub, 'prot_g_kg')
    crp_geom = weighted_geom_mean(sub, 'CRP_MGL')
    
    # DXA alt kümesi
    sub_dxa = sub.dropna(subset=['DXA_YAG_PCT', 'DXA_YAGSIZ_G'])
    n_dxa = len(sub_dxa)
    dxa_fat_m = weighted_mean(sub_dxa, 'DXA_YAG_PCT')
    ffm_kg_m = weighted_mean(sub_dxa, 'DXA_YAGSIZ_G') / 1000.0 if n_dxa > 0 else np.nan
    
    summary_rows.append({
        'Kategori': cat,
        'N': n,
        'N_DXA': n_dxa,
        'Ağırlıklı_BMI': round(bmi_m, 2),
        'Lif_Yoğunluğu_g_1000kcal': round(fiber_m, 2),
        'Yağ_Yüzdesi_kcal': round(fat_m, 1),
        'Doymuş_Yağ_Yüzdesi_kcal': round(sfat_m, 1),
        'Protein_Yüzdesi_kcal': round(prot_m, 1),
        'Protein_g_kg': round(prot_gkg_m, 2),
        'Geometrik_hsCRP_mgL': round(crp_geom, 2),
        'DXA_Yağ_Yüzdesi': round(dxa_fat_m, 2),
        'DXA_Yağsız_Kütle_kg': round(ffm_kg_m, 2)
    })

res_summary = pd.DataFrame(summary_rows)
print(res_summary.to_string(index=False))

# -------------------------------------------------------------
# BÖLÜM 2: DXA VÜCUT KOMPOZİSYONU REGRESYONLARI (HALL/DULLOO)
# -------------------------------------------------------------
print("\n--> Bölüm 2: DXA vücut kompozisyonu WLS modelleri...")
dxa = df.dropna(subset=['DXA_YAGSIZ_G', 'DXA_YAG_PCT', 'BOY', 'BMI']).copy()
dxa['ffm_kg'] = dxa['DXA_YAGSIZ_G'] / 1000.0
dxa['fat_kg'] = dxa['DXA_YAG_G'] / 1000.0
dxa['ffmi'] = dxa['ffm_kg'] / ((dxa['BOY'] / 100.0) ** 2)
dxa['fat_lean_ratio'] = dxa['fat_kg'] / dxa['ffm_kg']

m_fat_pct = smf.wls('DXA_YAG_PCT ~ carb_pct + YAS + C(CINSIYET) + BMI', data=dxa, weights=dxa['W_MEC']).fit()
m_ratio = smf.wls('fat_lean_ratio ~ carb_pct + YAS + C(CINSIYET) + BMI', data=dxa, weights=dxa['W_MEC']).fit()
m_ffmi = smf.wls('ffmi ~ carb_pct + prot_pct + YAS + C(CINSIYET) + BMI', data=dxa, weights=dxa['W_MEC']).fit()

print(f"Model 1 (DXA Yağ % ~ KH % | BMI, Yaş, Cinsiyet): beta={m_fat_pct.params['carb_pct']:.4f}, p={m_fat_pct.pvalues['carb_pct']:.4e}")
print(f"Model 2 (Yağ/Yağsız Oranı ~ KH % | BMI, Yaş, Cinsiyet): beta={m_ratio.params['carb_pct']:.5f}, p={m_ratio.pvalues['carb_pct']:.4e}")
print(f"Model 3 (FFMI ~ KH % + Protein % | BMI, Yaş, Cinsiyet): beta_carb={m_ffmi.params['carb_pct']:.4f}, p={m_ffmi.pvalues['carb_pct']:.4e}; beta_prot={m_ffmi.params['prot_pct']:.4f}, p={m_ffmi.pvalues['prot_pct']:.4f}")

# -------------------------------------------------------------
# BÖLÜM 3: hs-CRP VE LİF ZIRHI REGRESYONLARI
# -------------------------------------------------------------
print("\n--> Bölüm 3: hs-CRP enflamasyon WLS modelleri...")
crp_df = df.dropna(subset=['CRP_MGL', 'BMI']).copy()
crp_df = crp_df[crp_df['CRP_MGL'] > 0]
crp_df['log_crp'] = np.log(crp_df['CRP_MGL'])

m_crp1 = smf.wls('log_crp ~ carb_pct + YAS + C(CINSIYET) + BMI', data=crp_df, weights=crp_df['W_MEC']).fit()
m_crp2 = smf.wls('log_crp ~ carb_pct + fiber_density + YAS + C(CINSIYET) + BMI', data=crp_df, weights=crp_df['W_MEC']).fit()

print(f"Model CRP-1 (log(CRP) ~ KH % | BMI, Yaş, Cinsiyet): beta={m_crp1.params['carb_pct']:.4f}, p={m_crp1.pvalues['carb_pct']:.4e}")
print(f"Model CRP-2 (log(CRP) ~ KH % + Lif | BMI, Yaş, Cinsiyet): beta_carb={m_crp2.params['carb_pct']:.4f} (p={m_crp2.pvalues['carb_pct']:.4e}), beta_fiber={m_crp2.params['fiber_density']:.4f} (p={m_crp2.pvalues['fiber_density']:.4e})")

# -------------------------------------------------------------
# BÖLÜM 4: KİLO DÖNGÜSÜ (WHQ225) × KARBONHİDRAT İLİŞKİSİ
# -------------------------------------------------------------
print("\n--> Bölüm 4: Kilo döngüsü (WHQ225) analizleri...")
df_whq = pd.merge(whq[['SEQN', 'DONGU_SAYI', 'WHQ225', 'W_MEC', 'YAS', 'CINSIYET', 'BMI']], 
                  diyet[['SEQN', 'DR1TKCAL', 'DR1TCARB', 'DR1TTFAT', 'DR1TFIBE']], on='SEQN', how='inner')
df_whq = df_whq[(df_whq['DR1TKCAL'] >= 600) & (df_whq['DR1TKCAL'] <= 6000) & df_whq['DONGU_SAYI'].notna()]
df_whq['carb_pct'] = (df_whq['DR1TCARB'] * 4.0 / df_whq['DR1TKCAL']) * 100.0
df_whq['fiber_density'] = (df_whq['DR1TFIBE'] / df_whq['DR1TKCAL']) * 1000.0

m_cycle = smf.wls('carb_pct ~ DONGU_SAYI + YAS + C(CINSIYET) + BMI', data=df_whq, weights=df_whq['W_MEC']).fit()
print(f"Model Döngü (KH % ~ Döngü Sayısı | BMI, Yaş, Cinsiyet, n={len(df_whq)}): beta={m_cycle.params['DONGU_SAYI']:.4f}, p={m_cycle.pvalues['DONGU_SAYI']:.4e}")

# -------------------------------------------------------------
# ÇIKTI CSV KAYDI
# -------------------------------------------------------------
out_dir = pathlib.Path(__file__).resolve().parent.parent / 'cikti'
out_dir.mkdir(parents=True, exist_ok=True)
output_path = out_dir / 'va40_keto_ffm_enflamasyon.csv'
res_summary.to_csv(output_path, index=False, encoding='utf-8')
print(f"\n--> Çıktı tablosu başarıyla kaydedildi: {output_path}")
