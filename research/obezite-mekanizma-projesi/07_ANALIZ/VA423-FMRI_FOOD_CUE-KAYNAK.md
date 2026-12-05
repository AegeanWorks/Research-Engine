# VA423 — fMRI_food_cue kaynakça çeşitlendi (112. tur); matris v359

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-8 alt-ajan raporu yeniden doğrulandı; BOLD null'u ve ağ inversiyonu ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA422-kanonik-v347.csv'den sıfırdan hesaplandı. 49-kaynak katmanında **fMRI_food_cue** vardı (son doğrudan VA405, 46→49). K13: scratch/k13-va423.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39607733 (2025, JCEM)** | İnsülin + gıda-cue fMRI | Hipokampal FC arttı, cinsiyetler ters yönde. |
| **42061108 (2026, Clin Nutr)** | Lif takviyesi RCT | Ödül BOLD **değişmedi**, tokluk hormonları sabit. |
| **40962900 (2025, Commun Biol)** | PET-fMRI, obezite | Kontrol dorsal-attention, obezite salience ağı. |

Sonuç: farklı kaynak **49 → 52**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd815b9cbffeXqaV4QKbHNVHOL) EPMC core taraması; üç PMID yeniden doğrulandı. Zaten grafikteki/derleme/protokol adaylar elendi.

## 4. Kopru ve sınırlar
Üç **iştah**, bir **bagirsak_beyin_ekseni** ve kısmi **hipotalamus** köprüsü; leptin null, merkezi fruktoz yok.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (BOLD null'u, ağ ters-yönü), Ö3 TUTTU, Ö4 TUTTU (insan CNS).

## 6. Dürüst kısıt
İnsülin/lif müdahaleleri deneyseldir, öneri değil; korelasyonel FC nedensellik kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA422 | VA423 |
|---|---|---|
| Kenar | 3315 | **3327** (+12) |
| Düğüm | 1248 | **1251** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
256 uygulamanın ardından rule 7, gıda-cue fMRI'i 'obezitede yüksek ödül reaktivitesi' anlatısından çıkarıyor: reaktivite değişmeden iştah düşebiliyor, cinsiyetler zıt bağlantı veriyor ve ağ seçimi obezitede salience'a kayıyor.

## 9. VA44 → VA423 zinciri
VA44–VA422 → **VA423: fMRI_food_cue 49→52 kaynağa çıkarıldı; 49-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va423_fmri_food_cue_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
