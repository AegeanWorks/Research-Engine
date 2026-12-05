# VA448 — fNIRS kaynakça çeşitlendi (137. tur); matris v384

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-12 alt-ajan raporu yeniden doğrulandı; kompansatuar aktivasyon ve kilo null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA447-kanonik-v372.csv'den sıfırdan hesaplandı. 53-kaynak katmanında **fNIRS** kaldı (son doğrudan VA430, 50→53). K13: scratch/k13-va448.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **37127798 (2023, Exp Brain Res)** | T2DM postmenopozal kadın | Bellek kötü AMA PFC yanıtı büyük. |
| **40800507 (2024, Imaging Neurosci)** | Aerobik fitness + n-back | PFC aktivasyonu aracılık etti. |
| **41900976 (2026, Life)** | Fasyal egzersiz pilotu | ΔHbO arttı AMA kilo/BMI aynı. |

Sonuç: farklı kaynak **53 → 56**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7de0672ffe7H9LWRAnAYTDUi) EPMC core taraması; üç PMID yeniden doğrulandı. Zaten grafikteki/protokol/derleme/fNIRS'süz adaylar elendi.

## 4. Kopru ve sınırlar
Üç **CBF** köprüsü (kortikal hemodinamik vekil); iştah/gıda-cue ölçülmedi.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan PFC).

## 6. Dürüst kısıt
Egzersiz programları deneyseldir, öneri değil; HbO doğrudan kan akımı ölçümü değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA447 | VA448 |
|---|---|---|
| Kenar | 3655 | **3664** (+9) |
| Düğüm | 1323 | **1326** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
281 uygulamanın ardından rule 7, fNIRS'i 'daha az aktivasyon = daha kötü performans' anlatısından çıkarıyor: diyabetli kadınlar kötü bellekle birlikte daha geniş aktivasyon gösteriyor, yaşlılar performansları kötü olsa da daha fazla PFC kullanıyor ve egzersiz oxy-Hb'yi kilo değiştirmeden artırıyor.

## 9. VA44 → VA448 zinciri
VA44–VA447 → **VA448: fNIRS 53→56 kaynağa çıkarıldı; 53-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va448_fnirs_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
