# VA350 — RS_fMRI kaynakça çeşitlendi (39. tur); matris v286

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; rest üstünlüğü karşı-yönü, dayanıklılık yörüngesi ve dirençli ağ null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA349-kanonik-v274.csv dosyasından sıfırdan hesaplandı. 36-kaynak katmanında **RS_fMRI** (58 kenar) vardı; hedef bu düğüm seçildi (alfabetik ilk; son doğrudan hedef VA331'de 33→36 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va350.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42265316** (2026, Commun Biol) | İnsan film vs rest fMRI | Film FC, **5 kat fazla veriye karşın** rest FC'yi asttı. |
| **42477887** (2026, Sleep) | 16 kişi, 6 RS-fMRI, 39 saat uykusuzluk | Dayanıklı kişide bağlantı daha az negatif; dayaniksizda ilerleyen düşüş. |
| **42637707** (2026, Nat Commun) | Çoklu kohort, ML imza | İyileşme gecesi sonrası iz KALDI; bazı ağlar dirençli/normal. |

Sonuç: farklı kaynak **36 → 39**; 8 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `resting state fMRI+obesity+appetite+connectivity`, `resting state fMRI+not+weight loss+human`, `rsfMRI+gut brain+metabolic+human`.
- **42265316** rest FC'nin film FC'ye yenildiğini gösterdi → karşı-yön.
- **42477887** bağlantı yörüngesinin dayanıklılığa göre ayrıldığını verdi → karşı-yön.
- **42637707** dirençli/normalleşen ağları kaydetti → `MEASUREMENT_ABSENT`.
- 43030110, 43012903, 42230985, 41128009, 40893427, 39914619 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Rest sınırı:** 42265316 istirahet bağlantısının doğal izlemeye göre daha zayıf olduğunu gösterdi → `PARTIAL_MEASUREMENT`.
- **Zamansallık:** 42477887 yoğun boylamsal örneklemeyle bireysel yörüngeleri ayırdı → `TEMPORAL_CONTEXT`.
- **Null:** 42637707 bazı ağların değişmeden kaldığını verdi → `MEASUREMENT_ABSENT`.
- **Beşli açık:** insan kortikal/ağ RS-fMRI; hipotalamus çözünürlüğü, fruktoz/leptin yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (rest üstünlüğü yok; dayanıklılık yörüngesi; dirençli ağlar) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/leptin bir arada yok) |
| Ö4 — kortikal/ağ | **Tuttu** (üçü de insan RS-fMRI) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 6'sı zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan RS-fMRI kohortları; §A.4 korundu. Uyku yoksunluğu ve film izleme deneysel protokollerdir, öneri değil; bu çalışmalar obezite/iştah ölçmez, yöntemsel sınırlar olarak kaydedildi. Ledger'a yazılmadı.

## 7. Graf ve matris v286

| Ölçü | VA349 | VA350 |
|---|---|---|
| Kenar | 2383 | **2391** (+8) |
| Düğüm | 1029 | **1032** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 196701.5 > iştah 125220.1 > hipotalamus 95688.0 > leptin 50107.0 > inflamasyon 45620.9 > CBF 33872.0.

## 8. AIKit iç-işleyiş bulgusu

183 uygulamanın ardından rule 7, RS_fMRI'yı tek bir 'obezitede bozulan bağlantı' anlatısından çıkarıyor: istirahet verisi doğal izlemeye yeniliyor, aynı ağ dayanıklılığa göre farklı seyrediyor ve bazı devreler uykusuzluğa direnç gösteriyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA350 zinciri

VA44–VA349 → **VA350: RS_fMRI 36→39 kaynağa çıkarıldı (film üstünlüğü, dayanıklılık yörüngesi, dirençli ağ null'u); 2391 kenar/1032 düğüm; matris v286**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va350_rsfmri_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
