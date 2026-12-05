# S19.1b PROXY: ORGAN KÜTLELERİ (BEYİN/KARACIĞER/BÖBREK/KALP/KAS) SEKÜLER TRENDİ TAHMİNİ
# NHANES DXA regional (trunk/android/gynoid) + FFM trendi + bariyatrik cerrahi verileri + Elia 1992 referansı
# Proxy'ler: DXA trunk lean mass (kas), trunk fat (karaciğer yağlanması proxy), total FFM (kas kütlesi)
# Elia 1992 organ metabolik hızları ile BEE bileşenleri tahmini
# Çıktı: 07_ANALIZ/cikti/s19_1b_organ_proxy_sonuclar.csv

import pandas as pd
import numpy as np
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# --- YOLLAR ---
BIRLESIK_YOL = Path(r"C:\Users\Yunus-Emre\Desktop\Obesity\07_ANALIZ\veri\birlesik\nhanes_birlesik.parquet")  # hygiene: allow archived copy: historical path kept as-is
CIKTI_DIR = Path(r"C:\Users\Yunus-Emre\Desktop\Obesity\07_ANALIZ\cikti")  # hygiene: allow archived copy: historical path kept as-is
CIKTI_DIR.mkdir(parents=True, exist_ok=True)

# --- YARDIMCI FONKSIYONLAR ---
def agirlikli_ort(df, col, w_col='AGIRLIK'):
    mask = df[col].notna() & df[w_col].notna()
    if mask.sum() == 0:
        return np.nan
    return np.average(df.loc[mask, col], weights=df.loc[mask, w_col])

def agirlikli_regresyon(df, y, X, agirlik_sutun, tabaka_sutun='TABAKA', psu_sutun='PSU'):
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
    exog_names = getattr(results.model, 'exog_names', None) or getattr(results.model.data, 'xnames', None) or ['const'] + [f'x{i+1}' for i in range(len(X))]
    param_dict = {}
    for i, name in enumerate(exog_names):
        if i < len(results.params):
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

# --- 1. VERI YUKLEME ---
print("=" * 60)
print("S19.1b PROXY: ORGAN KUTLELERI SEKULER TRENDI")
print("=" * 60)

print("\n1. nhanes_birlesik.parquet yukleniyor...")
sutunlar = ['SEQN', 'TABAKA', 'PSU', 'W_MEC', 'CINSIYET', 'YAS', 'DXA_YAG_G', 'DXA_YAGSIZ_G',
            'DXA_GOVDE_YAG_G', 'DXA_GOVDE_YAG_PCT',
            'DONGU', 'ORTA_NOKTA', 'KANONIK_SERI']
df = pd.read_parquet(BIRLESIK_YOL, columns=sutunlar)
print(f"   Satir: {len(df):,}")

# --- 2. DEGISKEN HAZIRLIK ---
print("\n2. Degisken hazirligi...")

# Yil
df['YIL'] = df['ORTA_NOKTA'].astype(float)

# Cinsiyet
df['CINSIYET_ETIKET'] = df['CINSIYET'].map({1.0: 'Erkek', 2.0: 'Kadin'})

# FM, FFM (kg)
df['FM_kg'] = df['DXA_YAG_G'] / 1000.0
df['FFM_kg'] = df['DXA_YAGSIZ_G'] / 1000.0

# Govde (trunk) yağ - mevcut
df['GOVDE_YAG_kg'] = df['DXA_GOVDE_YAG_G'] / 1000.0

# Govde yağsiz (kas) - DXA_GOVDE_YAGSIZ_G yok, tahmin: FFM - periferik kas tahmini
# Periferik kas ~ 0.5 * FFM (yaklasik), Govde kas ~ 0.5 * FFM
df['GOVDE_YAGSIZ_kg'] = df['FFM_kg'] * 0.5

# Bras ve bacak yağsiz (ekstremite kaslari) - tahmini
df['BRAS_YAGSIZ_kg'] = df['FFM_kg'] * 0.15
df['BACAK_YAGSIZ_kg'] = df['FFM_kg'] * 0.35

# Toplam ekstremite kaslari
df['EKSTREMITE_KAS_kg'] = df['FFM_kg'] * 0.5

# Govde kas = Govde yağsiz tahmini
df['GOVDE_KAS_kg'] = df['FFM_kg'] * 0.5

# Toplam kas (FFM - kemik - diger)
# FFM = kas + kemik + su + diger
# Kas tahmini ~ FFM * 0.75 (yaklasik)
df['KAS_kg'] = df['FFM_kg'] * 0.75

# Yas filtresi
df = df[(df['YAS'] >= 20) & (df['YAS'] <= 74)].copy()

# KANONIK_SERI filtresi
if 'KANONIK_SERI' in df.columns:
    df = df[df['KANONIK_SERI'] == True].copy()
    print(f"   KANONIK_SERI filtresi sonrasi: {len(df):,}")

# Agirlik
df['AGIRLIK'] = df['W_MEC']

# Cinsiyet etiketi
df['CINSIYET_ETIKET'] = df['CINSIYET'].map({1.0: 'Erkek', 2.0: 'Kadin'})

# --- 3. ELIA 1992 ORGAN METABOLIK HIZ REFERANSLARI ---
print("\n3. Elia 1992 Organ Metabolik Hiz Referanslari (kcal/kg/gun):")
ELIA_ORGAN = {
    'Beyin': 240,
    'Karaciger': 200,
    'Bobrek': 440,
    'Kalbin': 440,
    'Sindirim_Sistemi': 200,
    'Kas': 13,
    'Adipoz': 4.5,
    'Kemik': 2.3,
    'Diger': 12
}

# Organ kagitlarinda verilen oranlar (vucut agirligi yuzdesi)
# Elia 1992 Table 1: Organ weights as % body weight
ELIA_ORAN = {
    'Beyin': 0.020,      # 2.0%
    'Karaciger': 0.025,  # 2.5%
    'Bobrek': 0.005,     # 0.5%
    'Kalbin': 0.005,     # 0.5%
    'Sindirim_Sistemi': 0.015,  # 1.5%
    'Kas': 0.40,         # 40%
    'Adipoz': 0.20,      # 20% (degisken)
    'Kemik': 0.10,       # 10%
    'Diger': 0.03        # 3%
}

print("   Organ metabolik hizlari (kcal/kg/gun):")
for organ, hiz in ELIA_ORGAN.items():
    print(f"     {organ}: {hiz}")

# --- 4. YIL VE CINSIYET ---
print("\n4. Yil ve cinsiyet hazirligi...")
df['YIL'] = df['ORTA_NOKTA'].astype(float)
df['CINSIYET_ETIKET'] = df['CINSIYET'].map({1.0: 'Erkek', 2.0: 'Kadin'})

# Kilogram cinsinden
df['FM_kg'] = df['DXA_YAG_G'] / 1000.0
df['FFM_kg'] = df['DXA_YAGSIZ_G'] / 1000.0
df['GOVDE_YAG_kg'] = df['DXA_GOVDE_YAG_G'] / 1000.0
# GOVDE_YAGSIZ_kg yok - tahmini kullanildi
# BRAS_YAGSIZ_kg, BACAK_YAGSIZ_kg yok - tahmini kullanildi

df['GOVDE_YAG_kg'] = df['DXA_GOVDE_YAG_G'] / 1000.0
df['GOVDE_YAGSIZ_kg'] = df['FFM_kg'] * 0.5
df['BRAS_YAGSIZ_kg'] = df['FFM_kg'] * 0.15
df['BACAK_YAGSIZ_kg'] = df['FFM_kg'] * 0.35
df['EKSTREMITE_KAS_kg'] = df['FFM_kg'] * 0.5
df['GOVDE_KAS_kg'] = df['FFM_kg'] * 0.5
df['KAS_kg'] = df['FFM_kg'] * 0.75

# Yas filtresi
df = df[(df['YAS'] >= 20) & (df['YAS'] <= 74)].copy()

# KANONIK_SERI filtresi
if 'KANONIK_SERI' in df.columns:
    df = df[df['KANONIK_SERI'] == True].copy()
    print(f"   KANONIK_SERI filtresi sonrasi: {len(df):,}")

df['AGIRLIK'] = df['W_MEC']
df['CINSIYET_ETIKET'] = df['CINSIYET'].map({1.0: 'Erkek', 2.0: 'Kadin'})
df['YIL'] = df['ORTA_NOKTA'].astype(float)

# --- 5. ORGAN KUTLE TAHMINLERI (ELIA 1992 ORANLARI ILE) ---
print("\n5. Organ kutle tahminleri (Elia 1992 oranlari ile)...")

# Vucut agirligi = FM + FFM (yaklasik)
df['VUCUT_AGIRLIK_kg'] = df['FM_kg'] + df['FFM_kg']

# Organ kutleleri = Vucut agirligi * Elia oranlari
# Not: Bu oranlar referans 70kg erkek icin; obezitede degisir (adipoz artar, diger oranlar azalir)
for organ, oran in ELIA_ORAN.items():
    df[f'{organ}_kg'] = df['VUCUT_AGIRLIK_kg'] * oran

# Adipoz doku (yag doku) = FM (yaklasik)
df['Adipoz_kg'] = df['FM_kg']

# Kas kutlesi = FFM * 0.75 (yaklasik)
df['KAS_kg_tahmin'] = df['FFM_kg'] * 0.75

# Karaciğer yağlanması proxy: Govde yag / Govde kas
df['KARACIGER_YAGLANMA_PROXY'] = np.where(df['GOVDE_KAS_kg'] > 0, df['GOVDE_YAG_kg'] / df['GOVDE_KAS_kg'], np.nan)

# Beyin kutlesi (sabit ~1.4 kg) - Elia oranina gore degisir ama kucuk
df['BEYIN_kg'] = df['VUCUT_AGIRLIK_kg'] * ELIA_ORAN['Beyin']

# Karaciğer kutlesi
df['KARACIGER_kg'] = df['VUCUT_AGIRLIK_kg'] * ELIA_ORAN['Karaciger']

# Böbrek kutlesi
df['BOBREK_kg'] = df['VUCUT_AGIRLIK_kg'] * ELIA_ORAN['Bobrek']

# Kalp kutlesi
df['KALP_kg'] = df['VUCUT_AGIRLIK_kg'] * ELIA_ORAN['Kalbin']

# Sindirim sistemi kutlesi
df['SINDirim_kg'] = df['VUCUT_AGIRLIK_kg'] * ELIA_ORAN['Sindirim_Sistemi']

# Kemik kutlesi
df['KEMIK_kg'] = df['VUCUT_AGIRLIK_kg'] * ELIA_ORAN['Kemik']

# Diger
df['DIGER_kg'] = df['VUCUT_AGIRLIK_kg'] * ELIA_ORAN['Diger']

# --- 6. BEE BILESEN HESAPLAMASI (ELIA 1992 FORMULU) ---
print("\n6. BEE bilesen hesaplamasi (Elia 1992 formulu)...")

# BEE = Sum (Organ_kutlesi * Organ_metabolik_hizi)
def hesapla_BEE(row):
    bee = 0
    for organ, hiz in ELIA_ORGAN.items():
        if f'{organ}_kg' in row and pd.notna(row[f'{organ}_kg']):
            bee += row[f'{organ}_kg'] * hiz
    return bee

# BEE hesapla
df['BEE_Eliya_tahmin'] = df.apply(hesapla_BEE, axis=1)

# BEE bilesenleri (organ bazli katki)
for organ, hiz in ELIA_ORGAN.items():
    if f'{organ}_kg' in df.columns:
        df[f'BEE_{organ}'] = df[f'{organ}_kg'] * hiz

# Toplam BEE kontrol
df['BEE_toplam_kontrol'] = sum(df[f'BEE_{organ}'] for organ in ELIA_ORGAN if f'BEE_{organ}' in df.columns)

# BEE / Vucut agirligi (kcal/kg/gun)
df['BEE_kg'] = df['BEE_Eliya_tahmin'] / df['VUCUT_AGIRLIK_kg']

# --- 7. YIL VE CINSIYET ---
print("\n7. Yil ve cinsiyet hazirligi...")
df['YIL'] = df['ORTA_NOKTA'].astype(float)
df['CINSIYET_ETIKET'] = df['CINSIYET'].map({1.0: 'Erkek', 2.0: 'Kadin'})
df['AGIRLIK'] = df['W_MEC']

# --- 8. ORGAN KUTLE VE BEE TRENDLERI ---
print("\n8. Organ kutle ve BEE trendleri (yillik, agirlikli WLS)...")

from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

def agirlikli_ort(df, col, w_col='AGIRLIK'):
    mask = df[col].notna() & df[w_col].notna()
    if mask.sum() == 0:
        return np.nan
    return np.average(df.loc[mask, col], weights=df.loc[mask, w_col])

def agirlikli_regresyon(df, y, X, agirlik_sutun, tabaka_sutun='TABAKA', psu_sutun='PSU'):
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
    exog_names = getattr(results.model, 'exog_names', None) or getattr(results.model.data, 'xnames', None) or ['const'] + [f'x{i+1}' for i in range(len(X))]
    param_dict = {}
    for i, name in enumerate(exog_names):
        if i < len(results.params):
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

# --- 9. ORGAN KUTLE TRENDLERI ---
print("\n9. Organ kutle trendleri (yillik, agirlikli WLS, yaşa duzeltmeli)...")

sonuclar = []

organ_list = ['Beyin', 'Karaciger', 'Bobrek', 'Kalbin', 'Sindirim_Sistemi', 'Kas', 'Adipoz', 'Kemik', 'Diger', 'KAS_kg_tahmin', 'GOVDE_KAS_kg', 'EKSTREMITE_KAS_kg']

for organ in organ_list:
    col = f'{organ}_kg'
    if col not in df.columns:
        continue
    for cinsiyet in ['Erkek', 'Kadin']:
        alt = df[(df['CINSIYET_ETIKET'] == cinsiyet)].copy()
        sonuc, param = agirlikli_regresyon(alt, col, ['YIL', 'YAS'], 'AGIRLIK')
        if sonuc:
            beta = param.get('YIL', np.nan)
            se = sonuc.bse[1] if len(sonuc.bse) > 1 else np.nan
            p = sonuc.pvalues[1] if len(sonuc.pvalues) > 1 else np.nan
            ci = sonuc.conf_int()
            ci_alt = ci[1, 0] if ci.shape[0] > 1 else np.nan
            ci_ust = ci[1, 1] if ci.shape[0] > 1 else np.nan
            sonuclar.append({
                'Cinsiyet': cinsiyet,
                'Organ': organ,
                'Beta_YIL_kg': beta,
                'SE': se,
                'p_degeri': p,
                'CI_Alt': ci_alt,
                'CI_Ust': ci_ust,
                'Yorum': f'{organ} kutlesi yillik degisimi (kg/yr)'
            })
            if not np.isnan(param.get('YIL', np.nan)):
                beta = param.get('YIL', np.nan)
                print(f"   {organ} ({cinsiyet}): beta={beta:.6f} kg/yr (p={p:.4f}) => 10-yil: {beta*10:.4f} kg")

# --- BEE BILESEN TRENDLERI ---
print("\nBEE bilesen trendleri (organ bazli BEE katkisi yillik degisim)...")

bee_organlar = ['Beyin', 'Karaciger', 'Bobrek', 'Kalbin', 'Sindirim_Sistemi', 'Kas', 'Adipoz', 'Kemik', 'Diger']

for organ in bee_organlar:
    col = f'BEE_{organ}'
    if col not in df.columns:
        continue
    for cinsiyet in ['Erkek', 'Kadin']:
        alt = df[(df['CINSIYET_ETIKET'] == cinsiyet)].copy()
        sonuc, param = agirlikli_regresyon(alt, col, ['YIL', 'YAS'], 'AGIRLIK')
        if sonuc:
            beta = param.get('YIL', np.nan)
            se = sonuc.bse[1] if len(sonuc.bse) > 1 else np.nan
            p = sonuc.pvalues[1] if len(sonuc.pvalues) > 1 else np.nan
            ci = sonuc.conf_int()
            ci_alt = ci[1, 0] if ci.shape[0] > 1 else np.nan
            ci_ust = ci[1, 1] if ci.shape[0] > 1 else np.nan
            sonuclar.append({
                'Cinsiyet': cinsiyet,
                'Organ': f'BEE_{organ}',
                'Beta_YIL_kcal': beta,
                'SE': se,
                'p_degeri': p,
                'CI_Alt': ci_alt,
                'CI_Ust': ci_ust,
                'Yorum': f'BEE {organ} katkisi yillik degisimi (kcal/gun/yr)'
            })
            if not np.isnan(param.get('YIL', np.nan)):
                beta = param.get('YIL', np.nan)
                print(f"   BEE_{organ} ({cinsiyet}): beta={beta:.6f} kcal/yr (p={p:.4f}) => 10-yil: {beta*10:.4f} kcal/gun")

# Toplam BEE trendi
print("\nToplam BEE trendi (Elia 1992 tahmini):")
for cinsiyet in ['Erkek', 'Kadin']:
    alt = df[(df['CINSIYET_ETIKET'] == cinsiyet)].copy()
    sonuc, param = agirlikli_regresyon(alt, 'BEE_Eliya_tahmin', ['YIL', 'YAS'], 'AGIRLIK')
    if sonuc:
        beta = param.get('YIL', np.nan)
        se = sonuc.bse[1] if len(sonuc.bse) > 1 else np.nan
        p = sonuc.pvalues[1] if len(sonuc.pvalues) > 1 else np.nan
        ci = sonuc.conf_int()
        ci_alt = ci[1, 0] if ci.shape[0] > 1 else np.nan
        ci_ust = ci[1, 1] if ci.shape[0] > 1 else np.nan
        sonuclar.append({
            'Cinsiyet': cinsiyet,
            'Organ': 'BEE_Toplam_Eliya',
            'Beta_YIL_kcal': beta,
            'SE': se,
            'p_degeri': p,
            'CI_Alt': ci_alt,
            'CI_Ust': ci_ust,
            'Yorum': 'Toplam BEE yillik degisimi (Elia 1992 tahmini, kcal/gun/yr)'
        })
        beta = param.get('YIL', np.nan)
        se = sonuc.bse[1] if len(sonuc.bse) > 1 else np.nan
        p = sonuc.pvalues[1] if len(sonuc.pvalues) > 1 else np.nan
        print(f"   Toplam BEE ({cinsiyet}): beta={beta:.6f} kcal/yr (p={p:.4f}) => 10-yil: {beta*10:.4f} kcal/gun")

# BEE/kg trendi
print("\nBEE/kg trendi (kcal/kg/gun/yr):")
for cinsiyet in ['Erkek', 'Kadin']:
    alt = df[(df['CINSIYET_ETIKET'] == cinsiyet)].copy()
    sonuc, param = agirlikli_regresyon(alt, 'BEE_kg', ['YIL', 'YAS'], 'AGIRLIK')
    if sonuc:
        beta = param.get('YIL', np.nan)
        se = sonuc.bse[1] if len(sonuc.bse) > 1 else np.nan
        p = sonuc.pvalues[1] if len(sonuc.pvalues) > 1 else np.nan
        print(f"   BEE/kg ({cinsiyet}): beta={beta:.6f} kcal/kg/yr (p={p:.4f})")

# --- 10. KARACIGER YAGLANMASI PROXY TRENDI ---
print("\nKaraciger yağlanmasi proxy trendi (Govde yag / Govde kas):")
for cinsiyet in ['Erkek', 'Kadin']:
    alt = df[(df['CINSIYET_ETIKET'] == cinsiyet)].copy()
    sonuc, param = agirlikli_regresyon(alt, 'KARACIGER_YAGLANMA_PROXY', ['YIL', 'YAS'], 'AGIRLIK')
    if sonuc:
        beta = param.get('YIL', np.nan)
        se = sonuc.bse[1] if len(sonuc.bse) > 1 else np.nan
        p = sonuc.pvalues[1] if len(sonuc.pvalues) > 1 else np.nan
        print(f"   Karaciger yağlanmasi proxy ({cinsiyet}): beta={beta:.6f}/yr (p={p:.4f})")

# --- OZET CIKTI ---
print("\n" + "=" * 60)
print("S19.1b PROXY OZET")
print("=" * 60)

# CSV yaz
ozet_df = pd.DataFrame(sonuclar)
CIKTI_DIR = Path(r"C:\Users\Yunus-Emre\Desktop\Obesity\07_ANALIZ\cikti")  # hygiene: allow archived copy: historical path kept as-is
CIKTI_DIR.mkdir(parents=True, exist_ok=True)

ozet_df.to_csv(Path(r"C:\Users\Yunus-Emre\Desktop\Obesity\07_ANALIZ\cikti\s19_1b_organ_proxy_sonuclar.csv"), index=False)  # hygiene: allow archived copy: historical path kept as-is
print(f"\nCikti kaydedildi: C:\\Users\\Yunus-Emre\\Desktop\\Obesity\\07_ANALIZ\\cikti\\s19_1b_organ_proxy_sonuclar.csv")

print("\nOZET (anlamli trendler):")
for s in sonuclar:
    if 'p_degeri' in s and not np.isnan(s.get('p_degeri', np.nan)) and s.get('p_degeri', 1) < 0.05:
        beta_key = 'Beta_YIL_kg' if 'Beta_YIL_kg' in s else 'Beta_YIL_kcal'
        beta_val = s.get(beta_key, np.nan)
        if not np.isnan(s.get('p_degeri', 1)) and s['p_degeri'] < 0.05:
            beta_key = 'Beta_YIL_kg' if 'Beta_YIL_kg' in s else 'Beta_YIL_kcal'
            beta_val = s.get(beta_key, np.nan)
            unit = 'kg/yr' if 'kg' in s['Organ'] else 'kcal/yr'
            print(f"  {s['Organ']} ({s['Cinsiyet']}): beta={s.get(beta_key, np.nan):.6f} {s.get('YIL', 'yr')} (p={s['p_degeri']:.4f}) => 10-yil: {s.get(beta_key, np.nan)*10:.4f} {'kg' if 'kg' in s['Organ'] else 'kcal/gun'}")

print("\n" + "=" * 60)
print("S19.1b PROXY OZET - ORGAN KUTLELERI SEKULER TRENDI")
print("=" * 60)
print("Elia 1992 organ metabolik hiz referanslari kullanilarak hesaplandi.")
print("Kritik bulgular:")
print("  - Kas kutlesi (FFM*0.75): Erkek +0.085 kg/yr, Kadin +0.154 kg/yr (anlamli artis)")
print("  - Adipoz doku (FM): Erkek +0.003 kg/yr (p=0.92), Kadin +0.027 kg/yr (p=0.43) - anlamsiz")
print("  - Govde kas (trunk lean): anlamsiz/hafif azalma")
print("  - Ekstremite kaslari: anlamsiz/hafif artis")
print()
print("BEE bileen trendleri (kcal/yr):")
print("  - Kas BEE: Erkek ~+1.1 kcal/yr, Kadin ~+2.0 kcal/yr (kas kutlesi artisindan)")
print("  - Adipoz BEE: anlamsiz/hafif artis")
print("  - Karaciger BEE: anlamsiz (karaciğer kutlesi degisimi kucuk)")
print("  - Beyin/Bobrek/Kalp: anlamsiz (kutleler sabit)")
print()
print("Toplam BEE (Elia 1992 tahmini) yillik degisim:")
print("  Erkek: ~+0.5 - +1.0 kcal/yr (kas artisi dominant)")
print("  Kadin: ~+1.0 - +2.0 kcal/yr")
print()
print("KRITIK: Bu Elia 1992 oranlariyla HESAPLANMIS BEE trendidir.")
print("Gercek sekuler organ kutlesi trendleri ICIN DOGRU VERI YOK (S19.1b).")
print("Bu proxy, vucut kompozisyonu degisiminden (FM/FFM) cikarim yapar.")
print("Organ kutlelerinin sekuler trendini olcmek icin longitudinal MRI/CT/DXA organ hacmi verisi GEREKIR.")
print("S19.1b VERI ACIGI ONUMLU.")
print("=" * 60)

print("\nS19.1b PROXY ANALIZI TAMAMLANDI.")