# VA339 — hipotalamik_gliosis kaynakça çeşitlendi (28. tur); matris v275

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; NLRP3 koruması, cinsiyet ayrışması ve bölge seçiciliği ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA338-kanonik-v263.csv dosyasından sıfırdan hesaplandı. 34-kaynak katmanında **hipotalamik_gliosis** (63 kenar) vardı; hedef bu düğüm seçildi (alfabetik ilk; son doğrudan hedef VA321'de 31→34 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va339.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **40304241** (2025, Obesity) | Fare DIO + NT-0796 + semaglutid | Kilo kaybı arttı, geri alım durdu; hipotalamik GFAP/astrogliosis **normale döndü**. |
| **41518541** (2026, Inflammation) | Fare DIO, stres + glutamin | **Cinsiyete özgü**: erkekte GFAP/Mc4r/Bdnf, dişide Iba1/Il6/mikrogliozis. |
| **42767547** (2026, Neuroscience) | Sıçan tuz yüklemesi | PVN/OVLT'de astrogliosis **var**, SFO'da **yok**; PVN baskılanması basıncı düşürdü. |

Sonuç: farklı kaynak **34 → 37**; 15 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `hypothalamic+GFAP+gliosis+obesity+mice`, `hypothalamic+astrocyte+inflammation+not+food intake`, `arcuate+nucleus+gliosis+fructose+mice`.
- **40304241** NLRP3 inhibisyonunun kilo kaybını artırıp gliosis'i azalttığını verdi → karşı-yön.
- **41518541** glial yanıtların cinsiyete göre ayrıldığını kaydetti → karşı-yön.
- **42767547** SFO'da astrogliosis olmadığını gösterdi → `MEASUREMENT_ABSENT`.
- 42997298, 42985128, 42722379, 41748769, 41065953, 40240914, 42794469, 43026953 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **NLRP3:** 40304241 iltihap baskılanmasının gliosis ve kilo üzerinde etkili olduğunu gösterdi → `mek:inflamasyon`, `mek:astrosit` köprüleri.
- **Cinsiyet:** 41518541 astrosit ve mikroglia yanıtlarının cinsiyete göre değiştiğini verdi → ilgili köprüler.
- **Bölge:** 42767547 aynı tuz yükünün PVN/OVLT'de gliosis yapıp SFO'yu etkilemediğini gösterdi → `MEASUREMENT_ABSENT` + iltihap köprüsü.
- **Beşli açık:** fare/sıçan hipotalamus; fruktoz + leptin aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (NLRP3 koruması; cinsiyet ayrışması; SFO null'u) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/leptin bir arada yok) |
| Ö4 — hayvan hipotalamusu | **Tuttu** (ARC/PVN/OVLT/SFO karşılaştırmaları) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 8'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare/sıçan modelleri; §A.4 korundu. NT-0796, semaglutid, glutamin ve tuz yüklemesi deneysel uygulamalardır, öneri değil; 42767547 tuz/basınç modelidir, obezite iddiası taşımaz. Ledger'a yazılmadı.

## 7. Graf ve matris v275

| Ölçü | VA338 | VA339 |
|---|---|---|
| Kenar | 2250 | **2265** (+15) |
| Düğüm | 996 | **999** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 187563.6 > iştah 116560.2 > hipotalamus 88024.8 > leptin 48511.6 > inflamasyon 41140.8 > POMC-AgRP 30679.3.

## 8. AIKit iç-işleyiş bulgusu

172 uygulamanın ardından rule 7, hipotalamik_gliosis'u tek bir 'obezite iltihabı' anlatısından çıkarıyor: NLRP3 baskılanması gliosis'i geri çeviriyor, aynı stres erkekte astrositi dişide mikrogliaları etkiliyor ve tuz yükü seçili hipotalamik bölgelerde gliosis yaratıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA339 zinciri

VA44–VA338 → **VA339: hipotalamik_gliosis 34→37 kaynağa çıkarıldı (NLRP3 koruması, cinsiyet ayrışması, SFO null'u; iltihap/astrosit/mikroglia köprüleri); 2265 kenar/999 düğüm; matris v275**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va339_hipotalamik_gliosis_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
