# VA312 — Beyin MRS/fruktoz kaynakça çeşitlendi (6. tur); matris v248

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; hipotalamik nörokimya, ölçüm güvenilirliği ve hemodinamik ayrışma ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA311-kanonik-v236.csv dosyasından sıfırdan hesaplandı. 30-kaynak katmanında **MRS_BRAIN_FRUCTOZ** (45 kenar) vardı; hedef bu düğüm seçildi (son doğrudan hedef VA295'te 27→30 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va312.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42380768** (2026, Mol Med) | DIO fare, celastrol | Kilo azaldı, **hipotalamusta** difüzyon MRI değişti, glial aktivasyon azaldı, osmolitler düzeldi (¹H HR-MAS). |
| **42903583** (2026, Imaging Neurosci) | n=19 hipokampal ¹H-MRS güvenilirlik | Mutlak güvenilirlik yüksek **ama** göreli güvenilirlik düşük-iyi; kreatin-referanslı hiçbiri iyi eşiğe ulaşmadı. |
| **42922952** (2026, Front Neurosci) | Sıçan kemogenetik fMRI/fMRS | Güçlü BOLD (+3.5%/−3.3%) **ama** akut Glx/GABA değişmedi; gecikmeli metabolik farklar. |

Sonuç: farklı kaynak **30 → 33**; 12 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `MRS+brain+metabolites+diet`, `1H-MRS+brain+insulin+cognition`, `MRS+brain+no significant+metabolite`.
- **42903583** yüksek mutlak güvenilirliğe karşın zayıf göreli güvenilirlik bildirdi → `MEASUREMENT_ABSENT`.
- **42922952** güçlü hemodinamik yanıta karşın akut nörokimyasal değişim olmadığını kaydetti → `MEASUREMENT_ABSENT`.
- 42445753 zaten grafikte; çok sayıda derleme/yöntem kaydı birincil olmadığı için elendi.
- Bir sorgu HTTP 000 ve biri timeout verdi; aynı REST uç noktaları `curl.exe --max-time` ile okundu — kanıt boşluğu yok.

## 4. Kopru ve sınırlar

- **Hipotalamik nörokimya:** 42380768 celastrolün hipotalamik iltihap/osmolit dengesini düzelttiğini gösterdi → `mek:hipotalamus`, `mek:inflamasyon` köprüleri.
- **Ölçüm güvenilirliği:** 42903583 grup düzeyi tahminlerin güvenilir, bireysel fark uygulamalarının güvenilmez olabileceğini kaydetti → `mek:hipokampus` köprüsü + `MEASUREMENT_ABSENT`.
- **Hemodinamik ayrışma:** 42922952 BOLD ile nörokimya arasında zaman/ölçek ayrışması gösterdi → `mek:CBF` köprüsü + `MEASUREMENT_ABSENT`.
- **Beşli açık:** sıçan/insan konvansiyonel MRS; fruktoz + iştah/leptin aynı kayıtta yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (göreli güvenilirlik null'u; hemodinamik ayrışma) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/iştah ölçümü yok) |
| Ö4 — hayvan/kortikal/tümör MRS | **Kısmen tuttu** (tümör bu turda yok; hipokampus/hipotalamus var) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişim sorunları curl ile aşıldı) |
| Taban-oran (%30) | 8 adayın 8'i EPMC'de doğrulandı; 1'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare DIO/kemogenetik ve insan güvenilirlik çalışması; §A.4 korundu. Celastrol ve CNO deneysel uygulamalardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v248

| Ölçü | VA311 | VA312 |
|---|---|---|
| Kenar | 1944 | **1956** (+12) |
| Düğüm | 915 | **918** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 161322.3 > iştah 95842.4 > hipotalamus 74751.5 > leptin 44534.9 > inflamasyon 34043.8 > POMC-AgRP 27971.1.

## 8. AIKit iç-işleyiş bulgusu

145 uygulamanın ardından rule 7, beyin MRS'i tek bir 'metabolit ölçümü' anlatısından çıkarıyor: hipotalamik nörokimya tedaviyle düzelebiliyor, mutlak güvenilirlik bireysel farkları desteklemiyor ve BOLD ile nörokimya aynı zaman ölçeğinde hareket etmiyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA312 zinciri

VA44–VA311 → **VA312: MRS_BRAIN_FRUCTOZ 30→33 kaynağa çıkarıldı (hipotalamik koruma, güvenilirlik null'u, hemodinamik ayrışma; hipotalamus/iltihap/hipokampus/CBF köprüleri); 1956 kenar/918 düğüm; matris v248**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va312_mrs_fruktoz_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
