# VA327 — fNIRS kaynakça çeşitlendi (16. tur); matris v263

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; paradoksal stimülasyon, yeme ölçümü null'u ve egzersiz-iştah yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA326-kanonik-v251.csv dosyasından sıfırdan hesaplandı. 32-kaynak katmanında **fNIRS** (56 kenar) vardı; hedef fNIRS seçildi (alfabetik ilk; son doğrudan hedef VA308'de 29→32 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va327.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **33615370** (2023, Soc Cogn Affect Neurosci) | İnsan, 43 kişi, iTBS+fNIRS RCT | dmPFC stimülasyonu medial PFC aktivitesini artırdı **ama** kadınlarda atıştırma sham'a göre arttı. |
| **33371197** (2020, Nutrients) | İnsan, 78 kişi, uyarı etiketi fNIRS | OFC/frontopolar/dlPFC hemodinamiği değişti, mesajlar hatırlandı **ama** yeme ölçülmedi. |
| **31798434** (2019, Front Hum Neurosci) | İnsan, 56 kişi, egzersiz+fNIRS | Orta yoğunluklu egzersiz yüksek kalorili gıda görüntüsüne OFC yanıtını ve aclığı **artırdı**. |

Sonuç: farklı kaynak **32 → 35**; 12 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `fNIRS+food cue+prefrontal+obesity`, `fNIRS+eating+appetite`, `fNIRS+not+prefrontal+food+response`.
- **33615370** dmPFC iTBS'in kadınlarda yemeyi artırdığını gösterdi → karşı-yön.
- **33371197** nöral yanıt olmasına karşın yeme ölçümü yapılmadığını kaydetti → `MEASUREMENT_ABSENT`.
- **31798434** egzersizin iştahı baskılamak yerine artırdığını verdi → karşı-yön.
- 42018158, 41498449, 34215149, 42545988, 41407205, 41386336, 42189484, 42591853 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Paradoksal stimülasyon:** 33615370 evaluatif işlemenin artırılmasının izin verici bağlamda yeme artışına yol açabileceğini gösterdi → `mek:istah_davranis`, `mek:fMRI_food_cue` köprüleri.
- **Uyarı etiketi:** 33371197 prefrontal hemodinamiği gösterdi ama davranışsal yeme ölçümü yok → `MEASUREMENT_ABSENT` + fMRI_food_cue köprüsü.
- **Egzersiz:** 31798434 orta yoğunluklu egzersizin doğal ödül duyarlılığını geri getirdiğini gösterdi → `TEMPORAL_CONTEXT` (egzersiz/dinlenme) + iştah/fMRI köprüleri.
- **Beşli açık:** insan prefrontal fNIRS; hipotalamus derin yapı, fruktoz/leptin aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (paradoksal yeme artışı; yeme ölçümü yok; egzersiz iştahı artırdı) |
| Ö3 — beşli açık | **Tuttu** (hipotalamus/fruktoz/leptin bir arada yok) |
| Ö4 — prefrontal/kortikal | **Tuttu** (üçü de insan PFC fNIRS) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 8'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan fNIRS korelasyonel/eksperimental ölçümleri; §A.4 korundu. iTBS, uyarı etiketleri ve egzersiz protokolleri deneysel uygulamalardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v263

| Ölçü | VA326 | VA327 |
|---|---|---|
| Kenar | 2102 | **2114** (+12) |
| Düğüm | 960 | **963** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 172849.6 > iştah 108684.6 > hipotalamus 82528.4 > leptin 47064.5 > inflamasyon 37412.2 > POMC-AgRP 29628.1.

## 8. AIKit iç-işleyiş bulgusu

160 uygulamanın ardından rule 7, fNIRS'u tek bir 'prefrontal kontrol/iştah baskısı' anlatısından çıkarıyor: dmPFC stimülasyonu kadınlarda yemeyi artırabiliyor, uyarı etiketleri nöral yanıt üretip yeme ölçümü bırakmıyor ve orta egzersiz iştahı baskılamak yerine geri getiriyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA327 zinciri

VA44–VA326 → **VA327: fNIRS 32→35 kaynağa çıkarıldı (paradoksal iTBS, uyarı etiketi null'u, egzersiz-iştah yönü; iştah/fMRI_food_cue köprüleri); 2114 kenar/963 düğüm; matris v263**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va327_fnirs_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
