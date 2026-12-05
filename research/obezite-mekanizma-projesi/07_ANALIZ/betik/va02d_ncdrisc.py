"""
VA-02d · YAŞA ÖZGÜ KÜRESEL BMI GENİŞLEMESİ (NCD-RisC)

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI  (GUIDELINE §8)
============================================================================

SORU
  Obezite epidemisi tüm yaşları aynı oranda mı vurdu, yoksa belirli yaş 
  grupları (örneğin 20-30 yaş arası gençler) daha mı fazla BMI artışı yaşadı?

MANTIK
  Seküler obezojen hipotezleri (örn. plastikler, işlenmiş gıdalar), her yeni 
  neslin önceki nesilden daha ağır olmasını gerektirir (cohort effect). NCD-RisC 
  kadın verisi (1990-2022, küresel) kullanılarak yaş gruplarına göre ortalama
  BMI değişimi hesaplanacaktır.

BİRİNCİL SONLANIM
  - 1990 ile 2022 yılları arasında yaş grubuna (Age group) göre ortalama BMI
    farkı ve yüzde değişimi (Delta).

YORUM KURALI
  - Eğer en yüksek yüzde büyüme genç yaş gruplarındaysa (örn. 20-29), obezite 
    epidemisinin ağırlıklı olarak yeni kohortların hızlı kilo almasıyla 
    yönlendirildiği (H08, H10 gibi erken dönem maruziyetleri) kabul edilir.
============================================================================
"""
from __future__ import annotations
import pandas as pd
import nhanes as nh

def main():
    print("=" * 78)
    print("VA-02d: NCD-RisC YAŞA ÖZGÜ KÜRESEL GENİŞLEME")
    print("=" * 78)
    
    dosya = nh.KOK / "veri/dis/ncdrisc_yas_kadin.parquet"
    if not dosya.exists():
        print("Dosya bulunamadı:", dosya)
        return
        
    df = pd.read_parquet(dosya)
    
    # Beklenen sütunlar: Country, Year, Age group, Mean BMI
    # Sütun isimlerini kontrol et
    cols = df.columns.tolist()
    yil_col = "Year" if "Year" in cols else "year"
    yas_col = "Age group"
    bmi_col = "Prevalence of BMI>=30 kg/m² (obesity)"
    # Due to encoding issues, let's just find the column containing ">=30" and "obesity" but not "lower" or "upper"
    for c in cols:
        if ">=30" in c and "obesity" in c.lower() and "lower" not in c.lower() and "upper" not in c.lower():
            bmi_col = c
            break
    
    # 1990 ve 2022 arası küresel ortalama
    df_1990 = df[df[yil_col] == 1990].groupby(yas_col)[bmi_col].mean().reset_index()
    df_2022 = df[df[yil_col] == 2022].groupby(yas_col)[bmi_col].mean().reset_index()
    
    res = df_1990.merge(df_2022, on=yas_col, suffixes=("_1990", "_2022"))
    res["Mutlak_Artis"] = res[f"{bmi_col}_2022"] - res[f"{bmi_col}_1990"]
    res["Yuzde_Artis"] = (res["Mutlak_Artis"] / res[f"{bmi_col}_1990"]) * 100
    
    print(res.sort_values("Yuzde_Artis", ascending=False).to_string(index=False, float_format="%.2f"))

if __name__ == "__main__":
    main()
