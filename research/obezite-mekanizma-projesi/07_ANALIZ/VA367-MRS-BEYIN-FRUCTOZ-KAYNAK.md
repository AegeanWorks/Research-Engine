# VA367 — MRS_BRAIN_FRUCTOZ kaynakça çeşitlendi (56. tur); matris v303

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; doku/yöntem kapsamı ve cinsiyete özgü biliş null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA366-kanonik-v291.csv dosyasından sıfırdan hesaplandı. 39-kaynak katmanında **MRS_BRAIN_FRUCTOZ** (73 kenar) vardı; hedef bu düğüm seçildi (alfabetik ilk; son doğrudan hedef VA349'te 36→39 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va367.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42228217** (2026, Neurochem Res) | Fare, yağ/fruktoz diyetleri, PFC | Fruktozlu diyet aminoasit-glukoz dengesini bozdu, tanıma belleği kötüleşti (doku metabolomu, MRS değil). |
| **42613015** (2026, NMR Biomed) | 5 insan, 7T 1H/31P MRS | Hiperglisemi Glc+Tau ve fosfat oranlarını artırdı; yöntemsel, glukoz ölçüldü. |
| **43090453** (2026, Metabolites) | db/db fare, beyin metabolomu + mikrobiyom | Metabolom/mikrobiyom değişti **AMA** biliş bozukluğu yalnızca erkeklerde. |

Sonuç: farklı kaynak **39 → 42**; 12 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `hyperpolarized fructose MRS brain`, `MRS brain fructose human`, `13C MRS fructose mice`; K5 no-change/not-significant/no-effect sorguları.
- **43090453** dişi db/db farelerde Y-maze bozukluğu olmadığını kaydetti → `MEASUREMENT_ABSENT`.
- **41219687** hyperpolarize piruvat infüzyon kinetiğini yöntemsel olarak verdi; derlemeler ve zaten grafikteki 41893947/42712815/42978998 elendi.

## 4. Kopru ve sınırlar

- **Fruktoz:** 42228217 yüksek fruktozlu diyetin PFC metabolomunu değiştirdiğini gösterdi → fruktoz köprüsü; MRS değil doku ölçümü olduğu `PARTIAL_MEASUREMENT` ile belirtildi.
- **Yöntem:** 42613015 7T çok çekirdekli MRS'in hiperglisemi enerji yanıtını izleyebildiğini verdi → beyin-metabolizma görüntüleme köprüsü; fruktoz ölçülmedi.
- **Cinsiyet:** 43090453 metabolom/mikrobiyom değişimine karşın dişilerde biliş korundu → bağırsak-beyin köprüsü.
- **Beşli açık:** MRS kortikal/bölgesel sinyal verir; hipotalamus + fruktoz MRS + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (dişi biliş null'u; yöntem/kapsam sınırları) |
| Ö3 — beşli açık | **Tuttu** (merkezi fruktoz+iştah ölçümü yok) |
| Ö4 — MRS/hayvan görüntüleme | **Kısmen tuttu** (insan MRS + fare modelleri; fruktoz MRS bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | beyin fruktoz MRS alanı dar; adayların çoğu zaten grafikte |

## 6. Dürüst kısıt

İnsan hiperglisemi klemp ve fare diyet/diyabet modelleri; §A.4 korundu. 42228217 doku metabolomudur, MRS değildir; 42613015 fruktoz değil glukoz ölçer — ikisi de `PARTIAL_MEASUREMENT` ile sınırlandırıldı. Ledger'a yazılmadı.

## 7. Graf ve matris v303

| Ölçü | VA366 | VA367 |
|---|---|---|
| Kenar | 2588 | **2600** (+12) |
| Düğüm | 1080 | **1083** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 216847.2 > iştah 137655.9 > hipotalamus 102568.5 > inflamasyon 52620.6 > leptin 52054.0 > CBF 38314.3.

## 8. AIKit iç-işleyiş bulgusu

200 uygulamanın ardından rule 7, MRS_BRAIN_FRUCTOZ'u tek bir 'beyin fruktozu MRS ile görülür' anlatısından çıkarıyor: fruktozlu diyet PFC metabolomunu bozuyor, çok çekirdekli MRS glukoz enerjisini izliyor ve db/db farelerde metabolom değişirken dişi bilişi korunuyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA367 zinciri

VA44–VA366 → **VA367: MRS_BRAIN_FRUCTOZ 39→42 kaynağa çıkarıldı (fruktoz PFC profili, 7T MRS yöntemi, cinsiyete özgü biliş null'u; fruktoz/görüntüleme/bağırsak köprüleri); 2600 kenar/1083 düğüm; matris v303**. 39-kaynak katmanında 4 düğüm kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va367_mrs_beyin_fruktoz_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
