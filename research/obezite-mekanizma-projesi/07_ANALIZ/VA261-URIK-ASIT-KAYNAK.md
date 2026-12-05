# VA261 — Ürik asit kaynakça çeşitlendi (5. tur); matris v197

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; insan kohortlarında fruktoz null sonucu ve karıştırıcı kas kütlesi ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA260-kanonik-v185.csv dosyasından sıfırdan hesaplandı. 21 kaynaklı **son mek düğümü ürik_asit** (26 kenar) idi; hedef bu düğüm seçildi (son doğrudan hedef VA232). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va261.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **39380170** (2024, Hum Reprod) | İnsan n=774 PCOS | Serum fruktoz ve ürik asit PCOS'ta yüksek; serum fruktoz hiperurisemi için bağımsız risk faktörü. Kesitsel, yalnızca kadın, bazı kovaryatlar eksik. |
| **39796487** (2024, Nutrients) | İnsan n=200 Pasifik genci | Şekerli içecek SUA ile pozitif **ama** apendiküler iskelet kas kütlesi de pozitif (erkeklerde r=0.593) ve ilişkiyi zayıflatıyor. |
| **22701608** (2012, PLoS One) | İnsan n=2076 İskoçya | Şekerli içecek tüketimi plazma urat ile pozitif (p=0.008) **AMA** enerjiyle düzeltilmiş fruktoz alımı ilişkili **değil** (p=0.66); purin yönünden zengin sebzeler de null. |

Sonuç: farklı kaynak **21 → 24**; 6 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `energy-adjusted fructose+urate+not`, `SUA+fructose+PCOS`, `SUA+sugary drinks+muscle mass`, `FBP1+ABCG2+urate`.
- `energy-adjusted fructose+urate+not` havuzunda **22701608** çıktı: SSB ilişkisi var ama fruktoz yok → `MEASUREMENT_ABSENT`.
- `muscle mass` havuzunda **39796487** çıktı: kas kütlesi karıştırıcı → `PARTIAL_MEASUREMENT`.
- 41323133, 43016920 ve 42336330 zaten grafikte; tekrar sayılmadı.

## 4. Belirsizlik kataloğu

- **Marker mı driver mı:** 22701608 SSB→urat ilişkisini bulurken fruktoz dozunu düzelttikten sonra ilişkiyi kaybetti. 'Fruktoz ürik asiti artırır' cümlesi bu kohorta göre nedensel değil, içecek düzeyinde ilişki (`MEASUREMENT_ABSENT`).
- **Karıştırıcı:** 39796487 kas kütlesinin SUA'yı artırdığını ve şeker ilişkisini zayıflattığını gösterdi; tek değişkenli anlatı yetersiz.
- **Klinik kohort:** 39380170 PCOS kadınlarında serum fruktoz/ürik asit ilişkisi var ama kesitsel; hipotalamus ve iştah ölçülmedi.
- **Beşli açık:** üçü de insan ama hipotalamus, iştah ve leptın bir arada yok.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (22701608 fruktoz null; 39796487 karıştırıcı) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — insan kohort kompartmanı | **Tuttu** (PCOS, Pasifik gençleri, İskoçya; merkeze aktarım yok) |
| En çok yanlış çıkması beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 5 adayın 5'i EPMC'de doğrulandı; 2'si zaten grafikte |

## 6. Dürüst kısıt

Kesitsel kohortlar; nedensellik çıkarılamaz. §A.4 korundu; diyet önerisi yapılmadı. Ledger'a yazılmadı.

## 7. Graf ve matris v197

| Ölçü | VA260 | VA261 |
|---|---|---|
| Kenar | 1428 | **1434** (+6) |
| Düğüm | 762 | **765** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 127206.2 > iştah 62605.6 > hipotalamus 53506.7 > leptin 35586.7 > POMC-AgRP 23442.5 > inflamasyon 20539.4.

## 8. AIKit iç-işleyiş bulgusu

94 uygulamanın ardından 21 kaynaklı mek grubu tamamlandı. Rule 7 bu turda en uzun süren merkezi iddialardan birini (fruktoz→ürik asit) insan kohortlarında sınırladı: içecek düzeyinde ilişki var, düzeltilmiş fruktoz dozunda yok, kas kütlesi karıştırıcı. Graf artık 'ilişki var' ile 'fruktoz causal' arasındaki ayrımı kenar tipiyle taşıyor.

## 9. VA44 → VA261 zinciri

VA44–VA260 → **VA261: ürik asit 21→24 kaynağa çıkarıldı (PCOS serum fruktoz, Pasifik kas karıştırıcısı, İskoç fruktoz null'u); 1434 kenar/765 düğüm; matris v197**. 21 kaynaklı mek düğümü kalmadı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va261_urik_asit_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
