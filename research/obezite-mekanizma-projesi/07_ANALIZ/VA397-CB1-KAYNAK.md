# VA397 — CB1 kaynakça çeşitlendi (86. tur); matris v333

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; alt-ajan raporu yeniden doğrulandı; geçici etki ve RCT karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA396-kanonik-v321.csv'den sıfırdan hesaplandı. 44-kaynak katmanında **CB1** vardı (son doğrudan VA377, 41→44). K13: scratch/k13-va397.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41775653** (2026, Br J Nutr) | KK-Ay fare | Bağırsak 2-AG/CB1 hipofajiyi sürdürdü; CB1 blokajı yemeği azalttı. |
| **41092478** (2025, Eur J Endocrinol) | HFD fare, DAGL/NAPE-PLD inhibitörü | Kilo etkisi 1 hafta sonra **kalmadı**. |
| **41869774** (2026, RCT) | 21 sağlıklı erkek, klamp | CB1 antagonisti insülin duyarlılığını **azalttı**; iştah/AMPK/DNL ölçülmedi. |

Sonuç: farklı kaynak **44 → 47**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd85fa79fffeU7TxFX2lfgshXp) EPMC core taraması; üç PMID EXT_ID ile yeniden doğrulandı. Derlemeler, düzeltme ve CB1-bağımsız çalışmalar elendi.

## 4. Kopru ve sınırlar
41775653 **iştah** ve **bağırsak-beyin** köprüsü; 41092478 iştah köprüsü; merkezi fruktoz ölçümü yok (K12e).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (geçici etki, antagonist karşı-yönü), Ö3 TUTTU, Ö4 TUTTU (fare/insan RCT).

## 6. Dürüst kısıt
İlaç uygulamaları deneyseldir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v333
| Ölçü | VA396 | VA397 |
|---|---|---|
| Kenar | 2969 | **2981** (+12) |
| Düğüm | 1170 | **1173** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
230 uygulamanın ardından rule 7, CB1'i 'bloke etmek metabolizmayı iyileştirir' varsayımından çıkarıyor: bağırsak 2-AG yemeği sürdürüyor, sentez inhibitörünün etkisi sönüyor ve insan klampında antagonist insülin duyarlılığını düşürüyor.

## 9. VA44 → VA397 zinciri
VA44–VA396 → **VA397: CB1 44→47 kaynağa çıkarıldı; 2981 kenar/1173 düğüm; matris v333**; 44-kaynak katmanında 4 düğüm kaldı.

## 10. Tekrar üretim
```powershell
python 07_ANALIZ/betik/va397_cb1_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
