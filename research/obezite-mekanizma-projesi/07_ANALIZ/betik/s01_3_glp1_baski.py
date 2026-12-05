# S01.3 — GLP-1 BASKI-ÜST-SINIRI (NHANES 2021-23 DİLİM-GÜVENİRLİĞİ, T312)
#
# BİRİNCİL SONLANIM (önceden belirlenmiş, veriye dokunulmadan yazıldı):
#   Baskı-üst-sınırı = uptake-tavanı × RCT-ortalama-etkisi, NHANES
#   2021-23 obezite-% (40.27) ve şiddetli-% (9.43) nokta-tahminlerine oranlanır;
#   birincil test = baskı-oranı < %50 (gözlenen düzeyin yarısından az).
#
# ÖNCEDEN YAZILMIŞ YORUM KURALI:
#   Üst-sınır <%50 ise → 2021-23 dilimi hüküm-dışı DEĞİL (Ö2 tutar);
#   ≥%100 ise → dilim hüküm-dışı kalır (falsifikatör ateşlenir, T305/307/309/311
#   recent-cycle sayıları şerhli).
#   Girdi-aralıkları L1/K5 kayıtlarından (2026-11-04 damgalı); RCT-etkisi
#   STEP-1/SURMOUNT-1 birincil-sonlanımlarıdır (yayınlanmış sabitler).
# DURDURMA KURALI: tek koşum; etki çıkana kadar tekrar YOK.
#
# Çıktılar (Kural 11):
#   07_ANALIZ/cikti/s01_3_baski_siniri.csv  (senaryo × baski_orani)

import csv
import os
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
CIKTI_DIR = KOK / "cikti"
CIKTI_DIR.mkdir(parents=True, exist_ok=True)

# Gözlenen 2021-23 NHANES (T305 betiği, yetişkin, MEC-ağırlıklı)
OBEZITE_PCT = 40.27
SIDDETLI_PCT = 9.43

# Uptake senaryoları (L1 kaydı, 2026-11-04; ever-use üst-tavan, current-use alt-tavan)
SENARYOLAR = [
    # (ad, uptake_orani, rct_ortalama_kilo_kaybi_orani, kaynak_notu)
    ("iyimser-alt", 0.041, 0.10, "MEPS-recete %0.79 x10 iyimserlik-katsayisi; etki %10 konservatif"),
    ("orta", 0.083, 0.13, "Sanborn ever-use %8.3; RCT-ortalama %13 (STEP/SURMOUNT araligi)"),
    ("kotu-ust", 0.18, 0.15, "klaim-serisi ust-bant %18; RCT-ust %15 (uyum-%100 varsayimi)"),
]

# Popülasyon-ağırlıklı baskı: uptake kesiminin kilo-kaybı, popülasyon-ortalamasına
# oranlanır (BMI-% etkisi ≈ kilo-% etkisi varsayımıyla; ham-cinsiyet-ayrıştırmasız).
def main():
    satirlar = []
    for ad, uptake, etki, not_ in SENARYOLAR:
        # Baskı = (kullanan-kesim payı) x (kesim-ici ortalama kayıp) / (popülasyon düzeyi)
        b_obez = 100.0 * (uptake * etki) / (OBEZITE_PCT / 100.0)
        b_siv = 100.0 * (uptake * etki) / (SIDDETLI_PCT / 100.0)
        satirlar.append({
            "senaryo": ad, "uptake": uptake, "rct_etki": etki,
            "baski_obezite_yuzde": round(b_obez, 2),
            "baski_siddetli_yuzde": round(b_siv, 2),
            "not": not_,
        })
        print(f"{ad}: uptake={uptake:.3f} etki={etki:.2f} -> baski_obezite=%{b_obez:.2f} baski_siddetli=%{b_siv:.2f}")
    yol = CIKTI_DIR / "s01_3_baski_siniri.csv"
    with open(yol, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(satirlar[0].keys()))
        w.writeheader()
        w.writerows(satirlar)
        f.flush()
        os.fsync(f.fileno())
    print(f"YAZILDI: {yol.name}")
    # Birincil karar kuralı çıktısı
    orta = [s for s in satirlar if s["senaryo"] == "orta"][0]
    kotu = [s for s in satirlar if s["senaryo"] == "kotu-ust"][0]
    print(f"BIRINCIL orta-senaryo obezite-baski=%{orta['baski_obezite_yuzde']:.2f} (<50 mi? {orta['baski_obezite_yuzde'] < 50})")
    print(f"BIRINCIL kotu-senaryo obezite-baski=%{kotu['baski_obezite_yuzde']:.2f} (>=100 mu? {kotu['baski_obezite_yuzde'] >= 100})")


if __name__ == "__main__":
    main()
