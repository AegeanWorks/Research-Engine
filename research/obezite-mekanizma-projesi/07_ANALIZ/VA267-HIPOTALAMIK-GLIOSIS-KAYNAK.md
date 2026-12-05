# VA267 — Hipotalamik gliosis kaynakça çeşitlendi (6. tur); matris v203

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; 1 yıllık öngörü, çok merkezli yöntem ve MRI tespit edememe ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA266-kanonik-v191.csv dosyasından sıfırdan hesaplandı. 22 kaynaklı **son mek düğümü hipotalamik_gliosis** (35 kenar) idi; hedef bu düğüm seçildi (son doğrudan hedef VA248). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va267.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **34734493** (2021, Obesity) | İnsan ABCD n=169+238 | MBH/amigdala T2 oranı başlangıç BMI z ile ilişkili ve **1 yıllık yağ artışını öngördü**. |
| **33084253** (2021, Pediatr Obes) | İnsan n=31 çok merkezli pilot | Dokuz bölgede merkez farkı yok; bölgesel T2 farkı var; MBH gliosis çocuklarda artan adipotozla ilişkili. |
| **24914942** (2014, Endocrinology) | Fare HFD 16 hafta + chow 4 hafta | Arkuat astrosit/mikroglia aktivasyonu diyet geri dönüşüyle **büyük ölçüde geri döndü**; **AMA MRI T2 bunu tespit etmedi**; POMC nöron sayısı değişmedi. |

Sonuç: farklı kaynak **22 → 25**; 9 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `reversible+MRI`, `MBH gliosis+children+site`, `predicts+adiposity`, `radiologic evidence+IR`.
- `reversible+MRI` havuzunda **24914942** çıktı: histoloji geri dönüşümü gösterirken MRI göstermedi → `MEASUREMENT_ABSENT`.
- `MBH gliosis+children+site` havuzunda **33084253** çıktı: merkez etkisi yok, yöntem güvenilirliği kaydı → `PARTIAL_MEASUREMENT`.
- 40240914, 40741982 ve 38273035 zaten grafikte; tekrar sayılmadı.

## 4. Kopru ve sınırlar

- **Zaman:** 34734493 1 yıllık öngörü → `TEMPORAL_CONTEXT`; 24914942 diyet geri dönüş penceresi → `TEMPORAL_CONTEXT`. 'Gliosis kalıcıdır' hükmü bu fare modelinde desteklenmiyor.
- **Yöntem sınırı:** 24914942'de MRI geri dönüşümü tespit edemedi; görüntüleme negatifi histolojik geri dönüşü geçersiz kılmaz. İki ölçüm düzeyi ayrı kenar tipleriyle tutuldu.
- **POMC köprüsü:** 24914942 POMC nöron sayısını ölçtü ve fark bulmadı → `mek:POMC-AgRP` düğümüne `EVIDENCE_LINK`.
- **Beşli açık:** çocuk MRI kohortları var ama fruktoz maruziyeti, iştah ve leptin bir arada yok.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (24914942 MRI geri dönüşümü tespit etmedi; gliosis geri döndü) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — klinik kohort/hayvan | **Tuttu** (merkezi gliosis ölçümü; fruktoz-a özgü değil) |
| En çok yanlış çıkması beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 5 adayın 5'i EPMC'de doğrulandı; 2'si zaten grafikte |

## 6. Dürüst kısıt

Kohortlar korelasyonel; fare diyet modelinde fruktoz izole edilmedi. §A.4 korundu; diyet müdahalesi kaynakta uygulandı, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v203

| Ölçü | VA266 | VA267 |
|---|---|---|
| Kenar | 1472 | **1481** (+9) |
| Düğüm | 780 | **783** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 132316.3 > iştah 65452.9 > hipotalamus 54923.5 > leptin 36419.5 > POMC-AgRP 24281.1 > inflamasyon 21303.2.

## 8. AIKit iç-işleyiş bulgusu

100. uygulamanın ardından 22 kaynaklı mek grubu tamamlandı. Rule 7 bu turda aynı fenomeni üç ölçüm düzeyinde ayırdı: MRI çocuklarda yağ artışını öngörüyor, çok merkezli T2 yöntemi merkez etkisi göstermiyor ve histoloji geri dönüşümü yakalarken MRI yakalayamıyor. Görüntüleme negatifi, doku kanıtının yerine geçmiyor.

## 9. VA44 → VA267 zinciri

VA44–VA266 → **VA267: hipotalamik gliosis 22→25 kaynağa çıkarıldı (1 yıllık adipozite öngörüsü, merkez etkisiz çok merkezli MRI, diyetle geri dönüş ama MRI tespit edememe); 1481 kenar/783 düğüm; matris v203**. 22 kaynaklı mek düğümü kalmadı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va267_gliosis_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
