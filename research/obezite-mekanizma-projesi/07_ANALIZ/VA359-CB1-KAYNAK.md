# VA359 — CB1 kaynakça çeşitlendi (48. tur); matris v295

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; egzom null'u, kronik karışım null'u ve kısa süreli fayda ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA358-kanonik-v283.csv dosyasından sıfırdan hesaplandı. 38-kaynak katmanında **CB1** (72 kenar) vardı; hedef CB1 seçildi (alfabetik ilk; son doğrudan hedef VA341'de 35→38 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va359.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42856855** (2026, Front Endocrinol) | 93 şiddetli obezite, egzom | FAAH R326P en destabilize **AMA** taşıyıcı/kontrol antropometrik fark yok. |
| **40458821** (2025, Exp Biol Med) | Fare Western diet + NEPE14 24 hafta | Ne hepatotoksisite ne MASH artışı, **AMA koruma da yok**. |
| **42278403** (2026, IJMS) | Fare, 2 hafta kannabinoid kombinasyonu | Kilo/glisemi/karaciğer patolojisi **iyileşti**. |

Sonuç: farklı kaynak **38 → 41**; 11 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `CB1 receptor+knockout+obesity+food intake+mice`, `cannabinoid CB1+not+body weight+human trial`, `endocannabinoid+adipocyte+insulin+human cells`; antagonist/KO/egzom aramaları.
- **42856855** taşıyıcılarda fenotip farkı olmadığını kaydetti → `MEASUREMENT_ABSENT`.
- **40458821** ne zarar ne fayda verdi → `MEASUREMENT_ABSENT` (çift null).
- **42278403** kısa sürede iyileşme gösterdi → karşı-yön (kronik null'a göre).
- 42004545, 41096816, 41751183, 40777046, 42719962, 42921228, 42272837, 42965085, 41867680 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Egzom:** 42856855 nadir ECS varyantlarını fenotipsiz olarak verdi → `MEASUREMENT_ABSENT`; in-silico tahminler doğrulanmadı.
- **Kronik karışım:** 40458821 çift null sonuç kaydetti → `MEASUREMENT_ABSENT`.
- **Kısa kombinasyon:** 42278403 karaciğer steatozunu iyileştirdi → `mek:DNL` köprüsü.
- **Beşli açık:** insan egzom ve fare MASH; fruktoz aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (egzom null'u; kronik çift null; kısa süreli fayda) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/leptin bir arada yok) |
| Ö4 — merkezi/adipoz/klinik | **Kısmen tuttu** (egzom/karaciğer; merkezi CB1 bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 9'u zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan egzom kohortu ve fare MASH modelleri; §A.4 korundu. Kannabinoid karışımları deneysel uygulamalardır, öneri değil; varyant patojenitesi işlevsel olarak doğrulanmadı. Ledger'a yazılmadı.

## 7. Graf ve matris v295

| Ölçü | VA358 | VA359 |
|---|---|---|
| Kenar | 2490 | **2501** (+11) |
| Düğüm | 1056 | **1059** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 208141.8 > iştah 130216.2 > hipotalamus 101670.5 > leptin 51577.2 > inflamasyon 49133.2 > CBF 34749.2.

## 8. AIKit iç-işleyiş bulgusu

192 uygulamanın ardından rule 7, CB1'i tek bir 'iştah artırıcı reseptör' anlatısından çıkarıyor: nadir varyantlar fenotipsiz kalıyor, kronik kannabinoid karışımı ne zarar ne fayda veriyor ve yalnızca kısa kombinasyon karaciğer patolojisini düzeltiyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA359 zinciri

VA44–VA358 → **VA359: CB1 38→41 kaynağa çıkarıldı (egzom null'u, kronik çift null, kısa süreli fayda; DNL köprüsü); 2501 kenar/1059 düğüm; matris v295**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va359_cb1_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
