# VA323 — CB1 kaynakça çeşitlendi (12. tur); matris v259

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; insan RCT tolerabilite sınırı, karaciğer durumuna bağlı ters G proteini ve orexin-1 bağımlılığı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA322-kanonik-v247.csv dosyasından sıfırdan hesaplandı. 32-kaynak katmanında **CB1** (54 kenar) vardı; hedef CB1 seçildi (alfabetik ilk; son doğrudan hedef VA304'te 29→32 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va323.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41038215** (2025, Lancet Diabetes Endocrinol) | İnsan, 243 kişi, 16 hafta fase 2a RCT | Monlunabant plaseboya göre **-6.4/-6.9/-8.0 kg** kayıp; ama doza bağlı GI/psikiyatrik yan etki ve çekilme. |
| **40446956** (2025, Metabolism) | Fare, hepatosit CB1R KO | Zayıf karaciğerde Gi/oα→AMPK-FAO/lipoliz; obez karaciğerde Gsα→lipogenez; blokaj yalnızca obezde steatozu geri çevirdi. |
| **40911185** (2025, Pharmacol Res Perspect) | Erkek sıçan, oral kannabinoid + OX1 antagonisti | Hyperfaji yemek **sayısı** ile arttı; LHA orexin c-Fos arttı; OX1 antagonisti etkiyi **engelledi**. |

Sonuç: farklı kaynak **32 → 35**; 12 kenar eklendi.

## 3. K5 — aleyhte arama

Altı ayrı sorgu: `CB1+knockout+obesity+food intake`, `cannabinoid CB1+not+body weight+human`, `endocannabinoid+hypothalamus+leptin+mice`, `CNR1+mice+high fat+knockout`, `peripheral CB1 antagonist+obesity+mice+liver`, `cannabinoid CB1+hypothalamus+food intake+rats`.
- **40446956** aynı reseptörün zayıf/obez karaciğerde ters G proteini kuplemesi yaptığını gösterdi → karşı-yön.
- **41038215** kilo kaybına karşın doza bağlı yan etki/çekilme kaydetti → tolerabilite sınırı.
- **40911185** OX1 antagonistinin hyperfajiyi bloke ettiğini verdi → mekanistik karşı manipülasyon.
- 42662580, 42004545, 40777046, 41096816, 42196303, 42414306, 42965085, 42559446, 41867680, 42513202 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **İnsan RCT:** 41038215 CB1 invers agonizminin kilo kaybını gösterdi ama psikiyatrik/GI yan etkiler doza bağlı arttı → `PARTIAL_MEASUREMENT`; ilaç deneyseldir, öneri değil.
- **Duruma bağlı ters sinyal:** 40446956 hepatik CB1R'nin zayıf ve obez karaciğerde zıt yönlü çalıştığını gösterdi → `mek:AMPK`, `mek:DNL` köprüleri.
- **Orexin-1:** 40911185 kannabinoid hyperfajisinin lateral hipotalamik orexin-1 sinyalini gerektirdiğini gösterdi → `mek:istah_davranis`, `mek:hipotalamus` köprüleri.
- **Beşli açık:** insan RCT kilo/yan etki, fare karaciğer, sıçan LHA; fruktoz + leptin aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (ters G kuplemesi; yan etki sınırı; OX1 bloke etti) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/leptin bir arada yok) |
| Ö4 — merkezi/adipoz/klinik | **Tuttu** (insan RCT, fare karaciğer, sıçan LHA) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 10'u zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan RCT, fare ve sıçan modelleri; §A.4 korundu. Monlunabant, CP55940 ve SB334867 deneysel uygulamalardır, öneri değil; RCT sonuçları tolerabilite ile sınırlı. Ledger'a yazılmadı.

## 7. Graf ve matris v259

| Ölçü | VA322 | VA323 |
|---|---|---|
| Kenar | 2054 | **2066** (+12) |
| Düğüm | 948 | **951** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 171029.7 > iştah 104173.1 > hipotalamus 80801.8 > leptin 45883.8 > inflamasyon 37132.8 > CBF 28848.9.

## 8. AIKit iç-işleyiş bulgusu

156 uygulamanın ardından rule 7, CB1'i tek bir 'iştah artırıcı reseptör' anlatısından çıkarıyor: insan invers agonisti kilo kaybettiriyor ama yan etkilerle sınırlanıyor, aynı karaciğer reseptörü zayıf/obez durumda zıt sinyal veriyor ve kannabinoid hyperfajisi hipotalamik orexin-1'e bağlı. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA323 zinciri

VA44–VA322 → **VA323: CB1 32→35 kaynağa çıkarıldı (insan RCT tolerabilite sınırı, karaciğer ters G kuplemesi, orexin-1 bağımlı hyperfaji; AMPK/DNL/iştah/hipotalamus köprüleri); 2066 kenar/951 düğüm; matris v259**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va323_cb1_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
