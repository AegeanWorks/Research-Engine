# VA186 — İkinci düzeltme: CBF kaynakça çeşitlendi; matris v122

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; "tükendi" iddiası tekrar yanlış çıktı.

## 1. Düzeltme

VA185'te "≥8 eşiğindeki tüm düğümler temizlendi" yazıldı. Bu **ikinci kez** yanlıştı: aynı turun denetimi `mek:CBF`'yi 8 kaynakla listeliyordu. Kural yeniden çalıştırıldı ve CBF hedef alındı.

Bu tekrarlanan hata, VA182'deki düzeltmenin yetmediğini gösteriyor: **kuralın tükenip tükenmediği her tur yeniden denetlenmeli**, bir önceki turun "tükendi" yargısı hiçbir zaman devralınmamalı. Bu tur doğrudan kendi denetim çıktısından okunarak yapıldı.

## 2. Hedef ve doğrulama

`mek:CBF` (13 kenar, **8 farklı kaynak**) için dört kaynak EPMC core abstract ile doğrulandı — dördü de insan:

| PMID | Tür | Bulgular |
|---|---|---|
| **41057689** | **İnsan ergenler, T1D** | Hiperinsülinemik klamp + ASL-fMRI; **hipo/hiperglisemi öncesi–sırası–sonrası** CBF ölçümü |
| **41978122** | **İnsan, n=15** | Egzersiz + intranasal insülin; pCASL CBF (akumbens/talamus/amigdala), iştah VAS |
| **41439617** | **İnsan, n=15** | Tek egzersiz; açlık CBF ve beyin insülin duyarlılığı, kilolu + bozuk glukoz toleransı |
| **42723264** | **İnsan, n=23** | 4 hafta düşük doz rapamisin pilotunda **CBF artışı** (APOE4 taşıyıcıları) |

Sonuç: farklı kaynak sayısı **8 → 12**; 5 kenar eklendi.

## 3. Dürüst kısıt

- 42723264 açık-etiketli, tek kollu pilot — nedensellik zayıf, kapsam sınırlandı.
- 41978122 ve 41439617 aynı laboratuvarın benzer küçük çalışmaları olabilir; **kaynak kimliği korundu**, bağımsız kanıt gibi çoğaltılmadı.
- Hiçbiri fruktoz yüklemesi içermiyor; CBF ölçüm aracı olarak kullanıldı.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v122

| Ölçü | VA185 | VA186 |
|---|---|---|
| Kenar | 1029 | **1034** (+5) |
| Düğüm | 534 | **538** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 68178.7 > iştah 31099.4 > hipotalamus 26163.1 > leptin 21155.2 > POMC-AgRP 15227.6 > inflamasyon 12004.4.

## 5. AIKit iç-işleyiş bulgusu

Aynı yanlış iddia iki kez tekrarlandı (VA181 ve VA185). Bu bir tesadüf değil: bir kuralın kapsamını **anlatı düzeyinde** değerlendirip sonra denetimi gözden geçirmeden sonuçlandırma eğilimi var. Düzeltme, "bu tur yeniden denetle" kuralını değil, **"bir önceki turun tükenme yargısını hiç devralma"** kuralını gerektiriyor. İkisi aynı görünse de biri hafıza, diğeri varsayım hatası.

## 6. VA44 → VA186 zinciri

VA44–VA185 → **VA186: ikinci "tükendi" düzeltmesi; CBF 8→12 kaynağa çıkarıldı (dört insan CBF çalışması); 1034 kenar/538 düğüm; matris v122**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va186_cbf2_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
