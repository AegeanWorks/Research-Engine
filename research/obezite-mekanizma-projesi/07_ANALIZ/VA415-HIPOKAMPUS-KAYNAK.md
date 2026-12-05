# VA415 — hipokampus kaynakça çeşitlendi (106. tur); matris v353

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-7 alt-ajan raporu yeniden doğrulandı; HFCS null'u ve cinsiyet ayrışması ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA417-kanonik-v341.csv'den sıfırdan hesaplandı. 47-kaynak katmanında **hipokampus** kaldı (son köprü VA410, 46→47). K13: scratch/k13-va415.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42676805** (2026, Iran J Basic Med Sci) | Fruktoz MS sıçan + fasudil | Hipokampal enerji enzimleri baskılandı, fasudil geri döndürdü. |
| **41315901** (2025, BMC Neurosci) | Yaşlı sıçan + 11% HFCS | Kilo arttı **AMA** bellek/hipokampus hacmi değişmedi. |
| **41130433** (2026, Physiol Behav) | HFD fare, cinsiyet | Erkeklerde DG nörojenezi azaldı, dişiler korundu. |

Sonuç: farklı kaynak **47 → 50**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd826497affeEuxxv2ov62c6cJ) EPMC core taraması; üç PMID yeniden doğrulandı. Derleme/önbaskı/LPS/D-gal adaylar elendi.

## 4. Kopru ve sınırlar
42676805 **beyin-metabolizma** (biyokimyasal kapsam), 41315901 **fruktoz** köprüsü; merkezi fruktoz ölçümü yok (K12e).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (HFCS null'u, dişi koruması), Ö3 TUTTU, Ö4 TUTTU (sıçan/fare hipokampus).

## 6. Dürüst kısıt
Fasudil deneyseldir, öneri değil; hayvan modelleri merkezi insan iddiası kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris v353
| Ölçü | VA417 | VA415 |
|---|---|---|
| Kenar | 3242 | **3254** (+12) |
| Düğüm | 1230 | **1233** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
250 uygulamanın ardından rule 7, hipokampus'u 'fruktozun zarar verdiği bellek bölgesi' anlatısından çıkarıyor: enerji enzimleri baskılanıp geri döndürülebiliyor, geç yaşlı HFCS kilo artırıp bellek/hacmi değiştirmiyor ve HFD etkisi yalnızca erkeklerde görülüyor.

## 9. VA44 → VA415 zinciri
VA44–VA417 → **VA415: hipokampus 47→50 kaynağa çıkarıldı; 3254 kenar/1233 düğüm; matris v353**; 47-kaynak katmanı boşaldı, 48-kaynak katmanında 3 düğüm kaldı.

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va415_hipokampus_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
