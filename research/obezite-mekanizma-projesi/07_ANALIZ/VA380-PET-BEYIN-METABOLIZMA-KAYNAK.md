# VA380 — PET_beyin_metabolizma kaynakça çeşitlendi (69. tur); matris v316

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; üç insan FDG-PET kohortunda düzeltme/anlam null'ları ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA379-kanonik-v304.csv dosyasından sıfırdan hesaplandı. 41-kaynak katmanında **PET_beyin_metabolizma** (69 kenar) vardı; hedef bu düğüm seçildi (alfabetik ilk; son doğrudan hedef VA356'da 37→40, sonraki turda 41'e çıktı). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va380.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **43088369** (2026, Brain Sci) | 150 karotis plak + 150 kontrol, FDG PET/MRI | Bölgesel farklar Bonferroni'yi **geçmedi**; keşifsel parietal/oksipital farklar var. |
| **42855800** (2026, Physiol Rep) | 12 AN + 13 kontrol, hiperinsulinemik FDG PET | Tüm vücut IS değişmedi; duodenum yüksek, GH-beyin ilişkisi AN'da **yok**. |
| **42667097** (2026, Neuroimage Rep) | 84 karotis stenoz, FDG PET | Sayısal hipometabolizma **istatistiksel olarak anlamsız**. |

Sonuç: farklı kaynak **41 → 44**; 11 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `FDG PET+brain metabolism+obesity+cognitive`, `FDG PET+T2D+brain metabolism`, `brain PET+insulin resistance+cohort`; K5 no-difference/not-altered/increased sorguları.
- **43088369** Bonferroni sonrası bölgesel fark kalmadığını verdi → `MEASUREMENT_ABSENT`.
- **42855800** GH'nin beyin insulin duyarlılığıyla ilişkisinin AN'da olmadığını kaydetti → `MEASUREMENT_ABSENT`.
- **42667097** stenoz ciddiyeti ile hipometabolizmanın anlamlı olmadığını gösterdi → `MEASUREMENT_ABSENT`.
- 42945313, 42395251, 41908279, 42889396, 42757935, 43076930, 42951206 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Plak:** 43088369 karotis plaklarının FDG bölgesel metabolizmasını düzeltilmiş analizde değiştirmediğini verdi → yöntemsel sınır.
- **İştah:** 42855800 anoreksiada duodenal glisemi artışını ve GH-beyin bağlantısının kaybını ölçtü → iştah köprüsü.
- **Damar:** 42667097 karotis stenozunda sayısal ama anlamsız hipometabolizmayı kaydetti → CBF köprüsü.
- **Beşli açık:** insan FDG-PET; hipotalamus + PET + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (üç anlamlılık null'u; duodenal artış) |
| Ö3 — beşli açık | **Tuttu** (merkezi fruktoz ölçümü yok) |
| Ö4 — insan klinik PET | **Tuttu** (üçü de insan FDG-PET) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

İnsan FDG-PET kohortları; §A.4 korundu. Keşifsel, düzeltilmemiş bulgular doğrulanmış etki olarak sunulmadı; hiperglisemik klemp deneysel uygulamadır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v316

| Ölçü | VA379 | VA380 |
|---|---|---|
| Kenar | 2759 | **2770** (+11) |
| Düğüm | 1119 | **1122** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 229675.1 > iştah 149847.4 > hipotalamus 108107.4 > inflamasyon 56028.6 > leptin 53832.7 > CBF 40776.3.

## 8. AIKit iç-işleyiş bulgusu

213 uygulamanın ardından rule 7, PET_beyin_metabolizma'yı tek bir 'obezitede azalan beyin glikozu' anlatısından çıkarıyor: karotis plak bulguları çoklu düzeltmeye dayanmıyor, anoreksiada tüm vücut insulin duyarlılığı korunurken GH-beyin bağlantısı kayboluyor ve stenoz hipometabolizması yalnızca sayısal kalıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA380 zinciri

VA44–VA379 → **VA380: PET_beyin_metabolizma 41→44 kaynağa çıkarıldı (üç düzeltme/anhlam null'u; iştah/CBF köprüleri); 2770 kenar/1122 düğüm; matris v316**. 41-kaynak katmanında 2 düğüm kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va380_pet_beyin_metabolizma_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
