# VA347 — KHK kaynakça çeşitlendi (36. tur); matris v283

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; fenotip ayrışması, antibiyotik null'u ve ergenlik maruziyeti ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA346-kanonik-v271.csv dosyasından sıfırdan hesaplandı. 36-kaynak katmanında **KHK** (62 kenar) vardı; hedef KHK seçildi (alfabetik ilk; son doğrudan hedef VA329'da 33→36 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va347.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **34684643** (2021, Nutrients) | F2 fare kohortu | Karaciğer TG'si hipertrigliseridemi/hiperinsülinemiden **ayrı** yollarla ilişkili. |
| **41494643** (2026, Am J Physiol Endocrinol Metab) | Kastrasyon + fruktoz + antibiyotik | Sinerjistik TG artışı; antibiyotik TG'yi azalttı **AMA** Khk-A/Khk-C/Aldob ifadesini baskılamadı. |
| **41657461** (2026, Transl Pediatr) | Ergenlik fruktozu → erişkinlik | Kardiyak disfonksiyon, SIRT1↓, histon asetilasyonu↑. |

Sonuç: farklı kaynak **36 → 39**; 16 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `ketohexokinase+inhibitor+fructose+mice+liver`, `KHK+knockout+not+body weight`, `ketohexokinase+human+variants+metabolic traits`.
- **34684643** fenotiplerin ayrıştığını gösterdi → karşı-yön.
- **41494643** antibiyotiğin gen ifadesini düzeltmediğini kaydetti → `MEASUREMENT_ABSENT`.
- **41657461** geçici maruziyetin kalıcı hasara yol açtığını verdi → `TEMPORAL_CONTEXT`.
- 42910225, 43016920, 41555787, 41214144, 40186919, 41408829, 42178306, 42675041 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Ayrışma:** 34684643 fruktozun farklı sonuçlarının bağımsız yolları olduğunu gösterdi → `mek:fruktoz`, `mek:DNL` köprüleri.
- **Barsak piruvatı:** 41494643 testosteron eksikliği + fruktoz sinerjisini piruvat aracılığıyla bağladı → `MEASUREMENT_ABSENT` + fruktoz/DNL köprüleri.
- **Zamansallık:** 41657461 ergenlikten erişkinliğe uzanan etkiyi kaydetti → `TEMPORAL_CONTEXT` + fruktoz köprüsü.
- **Beşli açık:** fare karaciğer/kalp; hipotalamus + KHK + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (fenotip ayrışması; gen ifadesi null'u) |
| Ö3 — beşli açık | **Tuttu** (merkezi ölçüm yok) |
| Ö4 — karaciğer/bağırsak/böbrek | **Kısmen tuttu** (karaciğer/kalp; bağırsak dolaylı, böbrek bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 8'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare modelleri; §A.4 korundu. Kastrasyon, antibiyotik ve fruktoz suyu deneysel uygulamalardır, öneri değil; korelasyonel transkripsiyonel ilişkiler nedensellik kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris v283

| Ölçü | VA346 | VA347 |
|---|---|---|
| Kenar | 2339 | **2355** (+16) |
| Düğüm | 1020 | **1023** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 195097.3 > iştah 121366.0 > hipotalamus 93501.6 > leptin 49809.6 > inflamasyon 45203.1 > CBF 33596.7.

## 8. AIKit iç-işleyiş bulgusu

180 uygulamanın ardından rule 7, KHK'yi tek bir 'fruktoz hasarını başlatan enzim' anlatısından çıkarıyor: karaciğer yağı ile kan lipitleri ayrışıyor, antibiyotik yağı azaltıp KHK ifadesini değiştirmiyor ve ergenlikteki kısa maruziyet erişkin kalbinde iz bırakıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA347 zinciri

VA44–VA346 → **VA347: KHK 36→39 kaynağa çıkarıldı (fenotip ayrışması, antibiyotik null'u, ergenlik maruziyeti; fruktoz/DNL köprüleri); 2355 kenar/1023 düğüm; matris v283**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va347_khk_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
