# VA280 — Ürik asit kaynakça çeşitlendi (3. tur); matris v216

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; tersine çevrilebilirlik, insan korelasyonu ve fruktoz/hipertansiyon null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA279-kanonik-v204.csv dosyasından sıfırdan hesaplandı. 24-kaynak katmanının **son düğümü ürik_asit** (34 kenar) kaldı; hedef bu düğüm seçildi (son doğrudan hedef VA258). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va280.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **32556103** (2020, Clin Sci) | İnsan adiposit + fare HUA | HUA adipositleri hipertrofik, UCP1/leptin düşük; yüksek UA leptin–AMPK üzerinden hipertrofi/beiging baskısı yarattı; **benzbromarone veya metformin geri çevirdi**. |
| **35533716** (2022, Clin Chim Acta) | İnsan n=40, görünürde sağlıklı | Serum UA ile adiposit sayısı/alanı, makrofaj, adiponektin ve PAI-1 ilişkisi; düzeltilmiş modelde bağımsız. |
| **39706885** (2025, Hypertens Res) | Sıçan %60 fruktoz, 12 hafta | Tuz retansiyonu/hipertansiyon; SGLT5, GLUT5 ve KHK **arttı**; kortikal ATP düştü; **NHE3 değişmedi**. |

Sonuç: farklı kaynak **24 → 27**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `uric acid+fructose+obesity 2024-2026`, `uric acid+hypothalamus/appetite`, `urate+metabolic syndrome+not`, `uric acid+leptin+adipose`.
- **39706885** önceki raporların aksine NHE3 değişmediğini bildirdi → `MEASUREMENT_ABSENT`.
- **32556103** UA düşürülmesinin adipoz disfonksiyonu düzelttiğini gösterdi → koruyucu/karşı-yön.
- **42471809** C. elegans'ta XDH aşırı ifadesinin (antioksidan ürik asit) yaşam süresini uzattığını bildirdi → ayrı koruyucu yön.
- 41914164, 39796487 ve 42190810 zaten grafikte; çok sayıda derleme/vaka raporu birincil olmadığı için elendi.

## 4. Kopru ve sınırlar

- **Tersine çevrilebilirlik:** 32556103 ürik asidin adipoz disfonksiyonda nedensel ama ilaçla geri çevrilebilir bir düğüm olduğunu gösterdi → `mek:leptin` köprüsü.
- **İnsan korelasyonu:** 35533716 UA'yı adiposit morfolojisi ve makrofaj/PAI-1 ile ilişkilendirdi → `mek:leptin` ve `mek:inflamasyon` köprüleri; kesitsel, `PARTIAL_MEASUREMENT`.
- **Fruktoz köprüsü:** 39706885 yüksek fruktozun SGLT5/KHK/GLUT5 üzerinden tuz duyarlı hipertansiyona yol açtığını kaydetti → `mek:fruktoz` köprüsü; NHE3 null'u ayrı kenar tipiyle.
- **Beşli açık:** kompartman adipoz/böbrek; insan + hipotalamus + ürik asit + fruktoz + iştah/leptin bir arada ölçülmedi (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (NHE3 değişmedi; UA düşürülmesi düzelti; C. elegans antioksidan yön) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — karaciğer/böbrek/adipoz/klinik | **Tuttu** (adipoz ve böbrek; merkeze aktarım yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 8 adayın 8'i EPMC'de doğrulandı; 3'ü zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan kesitsel kohort, hayvan modelleri ve C. elegans brief-report; §A.4 korundu. Benzbromarone/metformin kaynaklarda deneysel uygulamalardır, öneri değil. 39706885'te ürik asit doğrudan ölçülmese de fruktoz katabolizması ve tuz retansiyonu aynı protokolde kaydedildi. Ledger'a yazılmadı.

## 7. Graf ve matris v216

| Ölçü | VA279 | VA280 |
|---|---|---|
| Kenar | 1592 | **1602** (+10) |
| Düğüm | 819 | **822** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 141259.2 > iştah 74210.5 > hipotalamus 59519.6 > leptin 39206.6 > POMC-AgRP 25548.7 > inflamasyon 24564.1.

## 8. AIKit iç-işleyiş bulgusu

113 uygulamanın ardından rule 7, ürik asidi tek bir 'fruktoz atığı' anlatısından çıkarıyor: adipoz dokuda leptin–AMPK üzerinden geri çevrilebilir bir düğüm, insan adiposit morfolojisiyle ilişkili bir belirteç ve fruktozun tuz/ATP metabolizmasıyla kesişen bir katman. Bu turdan sonra 24-kaynak katmanı da bitti.

## 9. VA44 → VA280 zinciri

VA44–VA279 → **VA280: ürik_asit 24→27 kaynağa çıkarıldı (leptin–AMPK ile geri çevrilebilir adipoz etki, insan adiposit korelasyonu, fruktoz→SGLT5/KHK ve NHE3 null'u); 1602 kenar/822 düğüm; matris v216; 24-kaynak katmanı temizlendi**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va280_urik_asit_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
