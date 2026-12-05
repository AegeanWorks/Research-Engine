# VA-17d: NİASİN AYRIŞMASININ KAYNAĞI — Et, İçecekler, Takviyeler?
# Veri: nhanes_birlesik.parquet (demografi, tasarım) + diyet.parquet (besin niasini, takviye niasini)
# Birleştirme: SEQN üzerinden
# Çıktı: 07_ANALIZ/cikti/va17d_niasin_kaynak_ozet.csv
# K11: Sonuçlar CSV'ye yazılır, yalnızca print() DEĞİL.

import pandas as pd
import numpy as np
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# --- YOLLAR ---
KOK = Path(__file__).resolve().parents[1]  # 07_ANALIZ
BIRLESIK_YOL = KOK / "veri" / "birlesik" / "nhanes_birlesik.parquet"
DIYET_YOL = KOK / "veri" / "genis" / "diyet.parquet"
CIKTI_DIR = KOK / "cikti"
CIKTI_DIR.mkdir(parents=True, exist_ok=True)

# --- YARDIMCI FONKSİYONLAR ---
def yukle_parquet(yol, sutunlar=None):
    return pd.read_parquet(yol, columns=sutunlar)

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

def sonuclari_csv_yaz(results, param_dict, cikti_yolu):
    if results is None or param_dict is None:
        return
    cikti_df = pd.DataFrame({
        'degisken': list(param_dict.keys()),
        'katsayi': list(param_dict.values()),
        'std_err': [results.bse[i] if i < len(results.bse) else np.nan for i in range(len(param_dict))],
        'p_degeri': [results.pvalues[i] if i < len(results.pvalues) else np.nan for i in range(len(param_dict))],
        'ci_alt': [results.conf_int()[i, 0] if i < results.conf_int().shape[0] else np.nan for i in range(len(param_dict))],
        'ci_ust': [results.conf_int()[i, 1] if i < results.conf_int().shape[0] else np.nan for i in range(len(param_dict))]
    })
    cikti_df.to_csv(cikti_yolu, index=False)
    print(f"Kaydedildi: {cikti_yolu}")

# --- 1. VERİ YÜKLEME VE BİRLEŞTİRME ---
print("=" * 60)
print("VA-17d: NİASİN KAYNAK ANALİZİ")
print("=" * 60)

print("\n1. nhanes_birlesik.parquet yükleniyor (demografi, tasarım)...")
birlesik_sutunlar = ['SEQN', 'TABAKA', 'PSU', 'W_MEC', 'CINSIYET', 'YAS', 'DONGU', 'ORTA_NOKTA', 'KANONIK_SERI']
birlesik = pd.read_parquet(BIRLESIK_YOL, columns=birlesik_sutunlar)
print(f"   Satır: {len(birlesik):,}, Sütun: {len(birlesik.columns)}")

print("\n2. diyet.parquet yükleniyor (besin niasini, takviye niasini)...")
diyet_sutunlar = ['SEQN', 'DR1TNIAC', 'DSQTNIAC', 'DR1TFA', 'DR1TFOLA', 'DR1TKCAL', 'DR1TFIBE', 'DR1TSODI', 'DR1TPOTA']
diyet = pd.read_parquet(DIYET_YOL, columns=diyet_sutunlar)
print(f"   Satır: {len(diyet):,}, Sütun: {len(diyet.columns)}")

print("\n3. SEQN üzerinde birleştirme (inner join)...")
df = birlesik.merge(diyet, on='SEQN', how='inner')
print(f"   Birleştirilmiş: {len(df):,} satır")
print(f"   Kayıp oranı: {(1 - len(df)/len(birlesik))*100:.1f}%")

# --- 2. DEĞİŞKEN HAZIRLIK ---
print("\n4. Değişken hazırlığı...")

# Yıl değişkeni: ORTA_NOKTA kullan (sayısal yıl ortalaması)
df['YIL'] = df['ORTA_NOKTA'].astype(float)

# Cinsiyet etiketi
df['CINSIYET_ETIKET'] = df['CINSIYET'].map({1.0: 'Erkek', 2.0: 'Kadin'})

# Takviye niasini (DSQTNIAC) - eksikse 0
df['TAKVIYE_NIASIN'] = df['DSQTNIAC'].fillna(0)

# Toplam niasin (besin + takviye)
df['TOPLAM_NIASIN'] = df['DR1TNIAC'] + df['TAKVIYE_NIASIN']

# Yoğunluklar (mg/1000 kcal)
df['DR1TNIAC_YOGUNLUK'] = np.where(df['DR1TKCAL'] > 0, df['DR1TNIAC'] / df['DR1TKCAL'] * 1000, np.nan)
df['TOPLAM_NIASIN_YOGUNLUK'] = np.where(df['DR1TKCAL'] > 0, df['TOPLAM_NIASIN'] / df['DR1TKCAL'] * 1000, np.nan)

# Folik asit (DR1TFA) - tahıl fortifikasyonu vekili
df['FOLIK_ASIT'] = df['DR1TFA']

# Sodyum/Potasyum oranı
df['SODYUM_POTASYUM'] = np.where(df['DR1TPOTA'] > 0, df['DR1TSODI'] / df['DR1TPOTA'], np.nan)

# Ağırlık: Besin ağırlığı (WTDRD1) yok, W_MEC kullan (OPERASYONEL §4.3 uyarısı: 2017-Mar2020 WTDRD1PP/1.6)
# Bu veri setinde WTDRD1 yok, W_MEC kullanıyoruz
df['AGIRLIK'] = df['W_MEC']

# Yaş filtresi: 20-74
df = df[(df['YAS'] >= 20) & (df['YAS'] <= 74)].copy()
print(f"   Yaş filtresi (20-74) sonrası: {len(df):,}")

# --- 3. BETİMLİ İSTATİSTİKLER ---
print("\n5. Betimli istatistikler (ağırlıklı)...")
print(f"   N (ağırlıklı): {df['AGIRLIK'].sum():,.0f}")
print(f"   Besin niasini (DR1TNIAC): {agirlikli_ort(df, 'DR1TNIAC'):.2f} mg")
print(f"   Takviye niasini (DSQTNIAC, kullanıcılar): {agirlikli_ort(df[df['TAKVIYE_NIASIN']>0], 'TAKVIYE_NIASIN'):.2f} mg")
print(f"   Takviye kullanım oranı: {(df['TAKVIYE_NIASIN']>0).mean()*100:.1f}%")
print(f"   Toplam niasin: {agirlikli_ort(df, 'TOPLAM_NIASIN'):.2f} mg")
print(f"   Folik asit (DR1TFA): {agirlikli_ort(df, 'FOLIK_ASIT'):.2f} µg")
print(f"   Kalori (DR1TKCAL): {agirlikli_ort(df, 'DR1TKCAL'):.1f} kcal")
print(f"   Lif (DR1TFIBE): {agirlikli_ort(df, 'DR1TFIBE'):.2f} g")
print(f"   Sodyum/Potasyum: {agirlikli_ort(df, 'SODYUM_POTASYUM'):.3f}")

# --- 4. YILLIK EĞİLİMLER (Tüm popülasyon) ---
print("\n6. Yıllık eğilimler (ağırlıklı WLS, cluster-robust SE)...")
egitim_degiskenler = ['DR1TNIAC', 'DR1TNIAC_YOGUNLUK', 'TOPLAM_NIASIN', 'FOLIK_ASIT', 'DR1TFIBE', 'DR1TKCAL', 'DR1TSODI', 'DR1TPOTA']

for degisken in egitim_degiskenler:
    sonuc, param_dict = agirlikli_regresyon(df, degisken, ['YIL'], 'AGIRLIK')
    if sonuc:
        beta = param_dict.get('YIL', np.nan)
        p = sonuc.pvalues[1] if len(sonuc.pvalues) > 1 else np.nan
        se = sonuc.bse[1] if len(sonuc.bse) > 1 else np.nan
        print(f"   {degisken}: beta={beta:.4f}/yil (SE={se:.4f}, p={p:.4f})")
        print(f"      -> 10 yil: {beta*10:.2f} birim degisim")

# --- 5. TAKVİYE ETKİSİ AYRIŞTIRMA ---
print("\n7. Takviye etkisi ayrıştırma...")

# Sadece besin niasini (takviye = 0)
df_besin_only = df[df['TAKVIYE_NIASIN'] == 0].copy()
print(f"   Takviye KULLANMAYANLAR: {len(df_besin_only):,}")

sonuc_besin, param_besin = agirlikli_regresyon(df_besin_only, 'DR1TNIAC', ['YIL'], 'AGIRLIK')
if sonuc_besin:
    beta = param_besin.get('YIL', np.nan)
    p = sonuc_besin.pvalues[1] if len(sonuc_besin.pvalues) > 1 else np.nan
    print(f"   Besin niasini (takviyesiz) egilimi: beta={beta:.4f}/yil (p={p:.4f}) -> 10 yil: {beta*10:.2f} mg")

# Tüm popülasyonda toplam niasin
sonuc_toplam, param_toplam = agirlikli_regresyon(df, 'TOPLAM_NIASIN', ['YIL'], 'AGIRLIK')
if sonuc_toplam:
    beta = param_toplam.get('YIL', np.nan)
    p = sonuc_toplam.pvalues[1] if len(sonuc_toplam.pvalues) > 1 else np.nan
    print(f"   Toplam niasin (besin+takviye) egilimi: beta={beta:.4f}/yil (p={p:.4f}) -> 10 yil: {beta*10:.2f} mg")

# --- 6. REGRESYON: Besin niasini ~ Folik asit (tahıl vekili) + Yıl ---
print("\n8. Çok değişkenli regresyon: Besin niasini ~ Folik asit + Yıl")
sonuc_mv, param_mv = agirlikli_regresyon(df, 'DR1TNIAC', ['FOLIK_ASIT', 'YIL'], 'AGIRLIK')
if sonuc_mv:
    sonuclari_csv_yaz(sonuc_mv, param_mv, CIKTI_DIR / 'va17d_regresyon_besin_niasin_folik_yil.csv')
    print(f"   FOLIK_ASIT beta={param_mv.get('FOLIK_ASIT', np.nan):.6f}, YIL beta={param_mv.get('YIL', np.nan):.6f}")

# --- 7. GIDA GRUBU AYRIŞTIRMA (Folik asit quartilleri ile) ---
print("\n9. Tahıl tüketimi (folik asit vekili) ile niasin ilişkisi...")
df['TAHIL_GRUBU'] = pd.qcut(df['FOLIK_ASIT'].rank(method='first'), 4, labels=['Q1 (Düşük)', 'Q2', 'Q3', 'Q4 (Yüksek)'])

for grubu in ['Q1 (Düşük)', 'Q4 (Yüksek)']:
    alt = df[df['TAHIL_GRUBU'] == grubu]
    ort_n = agirlikli_ort(alt, 'DR1TNIAC')
    ort_topl = agirlikli_ort(alt, 'TOPLAM_NIASIN')
    print(f"   {grubu} folik asit: Besin niasini={ort_n:.2f} mg, Toplam={ort_topl:.2f} mg")

# --- 8. ÖZET ÇIKTI CSV ---
print("\n10. Özet CSV çıktıları...")

ozet = pd.DataFrame({
    'Metrik': [
        'Toplam_N',
        'Besin_Niasin_Ort_mg',
        'Besin_Niasin_Yogunluk_mg_1000kcal',
        'Takviye_Kullanim_Orani_pct',
        'Takviye_Niasin_Ort_Kullanicilarda_mg',
        'Toplam_Niasin_Ort_mg',
        'Folik_Asit_Ort_ug',
        'Lif_Ort_g',
        'Kalori_Ort_kcal',
        'Sodyum_Potasyum_Ort'
    ],
    'Deger': [
        len(df),
        agirlikli_ort(df, 'DR1TNIAC'),
        agirlikli_ort(df, 'DR1TNIAC_YOGUNLUK'),
        (df['TAKVIYE_NIASIN'] > 0).mean() * 100,
        agirlikli_ort(df[df['TAKVIYE_NIASIN'] > 0], 'TAKVIYE_NIASIN'),
        agirlikli_ort(df, 'TOPLAM_NIASIN'),
        agirlikli_ort(df, 'FOLIK_ASIT'),
        agirlikli_ort(df, 'DR1TFIBE'),
        agirlikli_ort(df, 'DR1TKCAL'),
        agirlikli_ort(df, 'SODYUM_POTASYUM')
    ]
})
ozet.to_csv(CIKTI_DIR / 'va17d_ozet.csv', index=False)
print(f"   Kaydedildi: {CIKTI_DIR / 'va17d_ozet.csv'}")

# --- 9. EĞİLİM ÖZETİ CSV ---
print("\n11. Eğilim özeti CSV...")
egitim_ozet = []
for degisken in ['DR1TNIAC', 'DR1TNIAC_YOGUNLUK', 'TOPLAM_NIASIN', 'FOLIK_ASIT', 'DR1TFIBE', 'DR1TKCAL', 'DR1TSODI', 'DR1TPOTA']:
    sonuc, param_dict = agirlikli_regresyon(df, degisken, ['YIL'], 'AGIRLIK')
    if sonuc:
        beta = param_dict.get('YIL', np.nan)
        se = sonuc.bse[1] if len(sonuc.bse) > 1 else np.nan
        p = sonuc.pvalues[1] if len(sonuc.pvalues) > 1 else np.nan
        ci = sonuc.conf_int()
        ci_alt = ci[1, 0] if ci.shape[0] > 1 else np.nan
        ci_ust = ci[1, 1] if ci.shape[0] > 1 else np.nan
        egitim_ozet.append({
            'Degisken': degisken,
            'Beta_YIL': beta,
            'SE': se,
            'p_degeri': p,
            'CI_Alt': ci_alt,
            'CI_Ust': ci_ust,
            'Beta_10YIL': beta * 10
        })

egitim_df = pd.DataFrame(egitim_ozet)
egitim_df.to_csv(CIKTI_DIR / 'va17d_yillik_egilimler.csv', index=False)
print(f"   Kaydedildi: {CIKTI_DIR / 'va17d_yillik_egilimler.csv'}")

# --- 10. REGRESYON ÇIKTILARI KAYDET ---
print("\n12. Regresyon çıktıları kaydediliyor...")

# Takviyesiz grup regresyonu
if sonuc_besin:
    sonuclari_csv_yaz(sonuc_besin, param_besin, CIKTI_DIR / 'va17d_regresyon_takviyesiz_besin_niasin.csv')

# Toplam niasin regresyonu
if sonuc_toplam:
    sonuclari_csv_yaz(sonuc_toplam, param_toplam, CIKTI_DIR / 'va17d_regresyon_toplam_niasin.csv')

# Çok değişkenli regresyon
if sonuc_mv:
    sonuclari_csv_yaz(sonuc_mv, param_mv, CIKTI_DIR / 'va17d_regresyon_mv_folik_yil.csv')

# --- 11. TAKVIYE GRUBU REGRESYONU ---
print("\n13. Takviye kullananlar için regresyon...")
df_takviye = df[df['TAKVIYE_NIASIN'] > 0].copy()
sonuc_takviye, param_takviye = agirlikli_regresyon(df_takviye, 'TAKVIYE_NIASIN', ['YIL'], 'AGIRLIK')
if sonuc_takviye:
    beta = param_takviye.get('YIL', np.nan)
    p = sonuc_takviye.pvalues[1] if len(sonuc_takviye.pvalues) > 1 else np.nan
    print(f"   Takviye niasini (kullanicilar) egilimi: beta={beta:.4f}/yil (p={p:.4f})")
    sonuclari_csv_yaz(sonuc_takviye, param_takviye, CIKTI_DIR / 'va17d_regresyon_takviye_niasin.csv')

print(f"\n{'='*60}")
print("VA-17d ANALİZ TAMAMLANDI")
print(f"Çıktı klasörü: {CIKTI_DIR}")
for f in CIKTI_DIR.glob('va17d_*.csv'):
    print(f"  - {f.name}")