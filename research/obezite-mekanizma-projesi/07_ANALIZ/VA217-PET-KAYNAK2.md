# VA217 — Beyin PET kaynakça çeşitlendi (2. tur); matris v153

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; 50. uygulamada iki makale aynı kohort olabilir.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:PET_beyin_metabolizma` 15 kaynaklı en düşük gruptaydı. EPMC tek kayıt HTTPS GET ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **42269969** | **İnsan, n=461 PESA** | DNL biyomarkeri **palmitoleik asit** ile serebral glukoz hipometabolizması ilişkisi |
| **42103919** | İnsan, n=54 | Eşzamanlı PET/fMRI; T2DM ve MCI'nin ayrı ve sinerjik etkileri |
| **41938118** | İnsan, n=54 | Hibrit PET/fMRI T2DM+MCI — **42103919 ile muhtemelen aynı kohort** |

Sonuç: farklı kaynak sayısı **15 → 18**; 5 kenar eklendi.

## 2. İki uyarı

**Paylaşımlı kohort:** 42103919 ve 41938118 aynı n=54 T2DM/MCI örneklemi olabilir ( VA191'deki ikiz kohortu gibi). İki ayrı PMID, iki ayrı bağımsız örneklem demek değil; graf ikisini ayrı kaynak olarak tutuyor ama uyarı kaydedildi.

**Köprüler:** 42269969 hem PET hem **DNL** düğümüne kenar yazdı (DNL biyomarkeri → beyin metabolizması); 42103919 hem PET hem **RS_fMRI** düğümüne. Yerel hedef (en düşük kaynaklı düğüm) seçilmesine karşın etki komşu düğümlere yayılıyor — 50 uygulamanın istikrarlı örüntüsü.

## 3. Dürüst kısıt

- 42269969 korelasyonel; nedensel değil.
- T2DM/MCI çalışmaları hastalık bağlamı; fruktoz yüklemesi yok.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v153

| Ölçü | VA216 | VA217 |
|---|---|---|
| Kenar | 1152 | **1157** (+5) |
| Düğüm | 630 | **633** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 93709.0 > iştah 42251.3 > hipotalamus 35841.9 > leptin 26210.7 > POMC-AgRP 18005.5 > inflamasyon 15287.0.

## 5. AIKit iç-işleyiş bulgusu

50. uygulamada iki temel disiplin bir arada: (1) PMID sayısı bağımsız örneklem sayısı değil — paylaşımlı kohort uyarısı eklendi; (2) yerel hedef seçimi küresel etkiyi gizliyor — iki kayıt komşu düğümlere de yazdı. Graf her iki şeffaflığı da kayıt düzeyinde tutuyor: kaynak kimliği ayrı, kohort uyarısı açık, çapraz kenarlar ayrı.

## 6. VA44 → VA217 zinciri

VA44–VA216 → **VA217: beyin PET 15→18 kaynağa çıkarıldı (DNL biyomarkeri köprüsü, PET/fMRI, paylaşımlı kohort uyarısı); 1157 kenar/633 düğüm; matris v153**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va217_pet_kaynak2.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
