# VA331 — RS_fMRI kaynakça çeşitlendi (20. tur); matris v267

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; aç/tok durumu, cinsiyet ayrışması ve bilişsel null ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA330-kanonik-v255.csv dosyasından sıfırdan hesaplandı. 33-kaynak katmanında **RS_fMRI** (49 kenar) vardı; hedef RS_fMRI seçildi (alfabetik ilk). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va331.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42322676** (2026, Psychiatry Res Neuroimaging) | İnsan, SZ + kontrol, aç/tok RS-fMRI | Yağ yüzdesi FC modelleri iki grupta da ödül/yeme bölgelerinden etkilendi **ama** ağlar tanı ve açlık durumuna göre değişti. |
| **39914619** (2025, Neuropharmacology) | Uyanık sıçan rsfMRI, GLP-1/amilin | FC/aktivite etkileri **cinsiyete göre ayrıştı**; yeme azalmasını süren bölgeler erkek/dişide farklı. |
| **39873400** (2025, Obesity) | İnsan, LSG öncesi/sonrası 12 ay | mOFC RSFC arttı, GMV azaldı, kilo kaybıyla ilişkili **AMA** genel bilişsel iyileşme yok. |

Sonuç: farklı kaynak **33 → 36**; 13 kenar eklendi.

## 3. K5 — aleyhte arama

Beş ayrı sorgu: `resting state fMRI+obesity+appetite+connectivity`, `resting state fMRI+not+weight loss+human`, `rsfMRI+gut brain+metabolic+human`, bariyatrik ve yemek-ipucu FC aramaları.
- **39914619** cinsiyete göre zıt ağ etkileri verdi → karşı-yön.
- **39873400** RSFC değişmesine karşın bilişsel iyileşme olmadığını kaydetti → `MEASUREMENT_ABSENT`.
- **42322676** aç/tok ve tanıya göre değişen desenler verdi → `TEMPORAL_CONTEXT`.
- 43030110, 43012903, 42230985, 41906407, 41128009, 40893427, 42058712, 40878593 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Aç/tok:** 42322676 ağ prediktörlerinin metabolik duruma göre değiştiğini gösterdi → `TEMPORAL_CONTEXT` + `mek:fMRI_food_cue` köprüsü.
- **Cinsiyet:** 39914619 aynı anorektik peptitlerin farklı ağları işe koştuğunu gösterdi → `mek:istah_davranis`, `mek:hipotalamus` köprüleri.
- **Bilişsel null:** 39873400 yapısal/fonksiyonel değişime karşın genel bilişte iyileşme olmadığını verdi → `MEASUREMENT_ABSENT` + iştah köprüsü.
- **Beşli açık:** insan kortikal ağlar ve sıçan rsfMRI; fruktoz + leptin aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (cinsiyet ayrışması; bilişsel iyileşme yok) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/leptin bir arada yok) |
| Ö4 — kortikal/ağ | **Tuttu** (insan ağları, sıçan rsfMRI) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 8'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan RS-fMRI ve sıçan rsfMRI; §A.4 korundu. Bariyatrik cerrahi ve peptit uygulamaları deneysel/klinik uygulamalardır, öneri değil; FC korelasyoneldir. Ledger'a yazılmadı.

## 7. Graf ve matris v267

| Ölçü | VA330 | VA331 |
|---|---|---|
| Kenar | 2147 | **2160** (+13) |
| Düğüm | 972 | **975** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 177581.0 > iştah 112099.0 > hipotalamus 83853.3 > leptin 47577.9 > inflamasyon 37927.2 > POMC-AgRP 29967.5.

## 8. AIKit iç-işleyiş bulgusu

164 uygulamanın ardından rule 7, RS_fMRI'yı tek bir 'obezitede bozulan bağlantı' anlatısından çıkarıyor: ağlar açlık durumuna ve tanıya göre değişiyor, aynı peptit cinsiyete göre farklı devreleri işe koşuyor ve cerrahi sonrası FC değişirken biliş değişmiyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA331 zinciri

VA44–VA330 → **VA331: RS_fMRI 33→36 kaynağa çıkarıldı (aç/tok durumu, cinsiyet ayrışması, bilişsel null; fMRI/iştah/hipotalamus köprüleri); 2160 kenar/975 düğüm; matris v267**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va331_rsfmri_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
