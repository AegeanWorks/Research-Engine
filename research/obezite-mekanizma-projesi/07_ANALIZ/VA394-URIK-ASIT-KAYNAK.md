# VA394 — ürik_asit kaynakça çeşitlendi (83. tur); matris v330

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; alt-ajan raporu yeniden doğrulandı; üç null ayrı tiplerle tutuldu. 43-kaynak katmanı tamamlandı.

## 1. Denetim ve hedef seçimi

Denetim VA393-kanonik-v318.csv'den sıfırdan hesaplandı. 43-kaynak katmanında yalnızca **ürik_asit** kaldı (son doğrudan VA376, 40→43). K13: scratch/k13-va394.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42776458** (2026, Ir J Med Sci) | 478 CKD, yörünge analizi | Artan yörünge riskli, sabit koruyucu **AMA** tek ölçüm/ilaç ilişkisiz. |
| **43072584** (2026, Eur J Pharmacol) | Fruktoz HUA sıçan | Berberin/metformin KHK-pürin yolu ve mikrobiyomla UA düşürdü. |
| **42941644** (2026, J Clin Med) | 542 kişi, karotis plak | UA ~%32 odds; eGFR düzeltilince ilişki **zayıfladı**. |

Sonuç: farklı kaynak **43 → 46**; 12 kenar eklendi.

## 3. K5 — aleyhte arama

Alt-ajan (ses_dd8868ae9ffe29UJdnBXUauYPM) EPMC core taraması; üç PMID EXT_ID ile yeniden doğrulandı. Grafikteki kayıtlar, abstractsiz ve ADHD odaklı adaylar elendi.

## 4. Kopru ve sınırlar

- **fruktoz** köprüsü 43072584; **iltihap** köprüsü 42941644 (CRP).

- Beşli açık: insan+hipotalamus+ürik_asit+fruktoz+iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

Ö1 TUTTU, Ö2 TUTTU (tek nokta, eGFR ve ilaç null'ları), Ö3 TUTTU, Ö4 TUTTU (kohort/böbrek/damar).

## 6. Dürüst kısıt

İnsan kohortları ve sıçan modeli; ilaç uygulamaları deneyseldir, öneri değil; eGFR düzeltmesi UA ilişkisini zayıflattı. Ledger'a yazılmadı.

## 7. Graf ve matris v330

| Ölçü | VA393 | VA394 |
|---|---|---|
| Kenar | 2933 | **2945** (+12) |
| Düğüm | 1161 | **1164** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu

227 uygulamanın ardından rule 7, ürik_asit'i 'tek değer risk göstergesi' anlatısından çıkarıyor: yörünge tek ölçümden daha bilgilendirici, fruktoz kaynaklı üretim KHK-pürin yoluyla düzeliyor ve kanotis plak ilişkisi böbrek fonksiyonuyla zayıflıyor.

## 9. VA44 → VA394 zinciri

VA44–VA393 → **VA394: ürik_asit 43→46 kaynağa çıkarıldı; 2945 kenar/1164 düğüm; matris v330**. 43-kaynak katmanı artık boş.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va394_urik_asit_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
