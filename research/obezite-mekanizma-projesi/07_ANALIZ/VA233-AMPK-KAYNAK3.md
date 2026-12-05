# VA233 — AMPK kaynakça çeşitlendi (3. tur); matris v169

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; önerilen mekanizma ile kanıtlanmış ayrı kenar tipleriyle saklanıyor.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:AMPK` ve `mek:fNIRS` 17 kaynaklı en düşük gruptaydı. EPMC tek kayıt HTTPS GET ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **40429553** | Derleme | Hepatik **fruktoz–metilglioksal–AMPK** ekseni önerisi; fruktoz DNL'yi uyarıyor |
| **41729130** | Fare HFFD | Fermente soya/arpaçık **AMPK–SIRT1** ve PI3K–Akt'i modüle ediyor, steatoz azalıyor |
| **39403317** | Fare hepatosit | *Lygodium microphyllum* özü SIRT1/AMPK üzerinden **de novo lipogenezi** baskılıyor |

Sonuç: farklı kaynak sayısı **17 → 20**; 5 kenar eklendi.

## 2. Öneri ile kanıt ayrımı

40429553 kesin bir bulgu değil, bir **öneri**: yazarlar fruktozun triose akışının AMPK sinyalini bozabileceğini öne sürüyor. Bu yüzden `HYPOTHESIS_LINK` olarak kaydedildi — `EVIDENCE_LINK` değil. Graf, "kanıtlandı" ile "önerildi" arasındaki farkı kenar tipiyle koruyor.

Buna karşılık 41729130 ve 39403317 gerçek deneysel ölçümler → `ANIMAL_MECHANISM`. Yani aynı düğümde üç farklı güven seviyesi yan yana duruyor.

## 3. İki DNL köprüsü

40429553 ve 39403317, aynı kayıttan hem AMPK hem **DNL** düğümüne kenar yazdı. Fruktoz→DNL→AMPK zinciri grafın iki düğümüne dağıldı; yerel hedef, küresel etki.

## 4. Dürüst kısıt

- 40429553 derleme/öneri; 41729130 ve 39403317 hayvan/hücre.
- Bitki ekstresi/fermente gıda mekanizma kanıtı; §A.4 tedavi önerisi değil.
- Üçü de hepatik/perifer; merkezi fruktoz–beyin iddiasına dolaylı, kapsam notu.
- §A.4 korundu; ledger'a yazılmadı.

## 5. Graf ve matris v169

| Ölçü | VA232 | VA233 |
|---|---|---|
| Kenar | 1230 | **1235** (+5) |
| Düğüm | 678 | **681** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 106803.8 > iştah 48011.1 > hipotalamus 40031.4 > leptin 29610.5 > POMC-AgRP 19418.8 > inflamasyon 17284.8.

## 6. AIKit iç-işleyiş bulgusu

67 uygulamanın ardından rule 7, **kanıt gücü** boyutunu netleştiriyor. AMPK düğümü artık önerilen bir ekseni (`HYPOTHESIS_LINK`), derlemeyi (`REVIEW_LINK`) ve iki deneysel mekanizmayı (`ANIMAL_MECHANISM`) ayrı kenar tipleriyle taşıyor. "Kaynak sayısı" bu farkı gizler; tip etiketi görünür kılar.

## 7. VA44 → VA233 zinciri

VA44–VA232 → **VA233: AMPK 17→20 kaynağa çıkarıldı (fruktoz–metilglioksal önerisi, HFFD AMPK–SIRT1, hepatosit DNL baskısı + iki DNL köprüsü); 1235 kenar/681 düğüm; matris v169**.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va233_ampk_kaynak3.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
