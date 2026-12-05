# VA333 — bagirsak_beyin_ekseni kaynakça çeşitlendi (22. tur); matris v269

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; vagotomi geri alma, vagal duyarsızlaşma ve mikrobiyom-hipokamp ekseni ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA332-kanonik-v257.csv dosyasından sıfırdan hesaplandı. 33-kaynak katmanında **bagirsak_beyin_ekseni** (44 kenar) vardı; hedef bu düğüm seçildi (alfabetik ilk). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va333.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42860590** (2026, Gut Microbes) | Sirt3 KO fare + vagotomi | Mikrobiyom değişimi ve davranış bozukluğu; subdiafragmatik vagotomi NTS GABA/amigdala etkilerini **WT'ye döndürdü**. |
| **42343675** (2026, Zhen ci yan jiu) | Kısa HFD + ST36 elektroakupunktur | HFD gastrik vagal afferentleri **duyarsızlaştırdı**; EA yemeyi azalttı, vagotomi etkiyi kaldırdı. |
| **42916053** (2026, J Agric Food Chem) | HFFD obez fare + quercetin | Mikrobiyom/barafer düzeldi, nöroiltihap azaldı, hipokampal PI3K/AKT/GSK3β aktive oldu. |

Sonuç: farklı kaynak **33 → 36**; 13 kenar eklendi.

## 3. K5 — aleyhte arama

On ayrı sorgu: `gut-brain axis+obesity+mice+vagus+KO`, `microbiota-gut-brain+not+obesity+human trial`, `gut-brain axis+fructose+liver+mice`, vagotomi/FMT/SCFA/ilkokul kombinasyonları.
- **42860590** vagotominin davranış ve NTS etkilerini geri aldığını gösterdi → karşı-yön.
- **42343675** HFD'nin vagal duyarsızlaşmaya yol açtığını ve vagotominin EA etkisini silmesini kaydetti → `MEASUREMENT_ABSENT`.
- **42916053** çok omikli, tek hedefe indirgenemeyen bir eksen raporu verdi → `PARTIAL_MEASUREMENT`.
- 42942979, 42883860, 42195997, 40893427, 42662784, 43047723 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Vagal bağımlılık:** 42860590 mikrobiyom etkisinin vagus sinyaline bağlı olduğunu gösterdi → karşı-yön kaydı; davranış Parkinson/ankiyete bağlamında, obezite değil.
- **Vagal duyarsızlaşma:** 42343675 kısa HFD'nin afferent sinyali baskıladığını, EA'nın bunu onardığını gösterdi → `mek:istah_davranis` köprüsü.
- **Mikrobiyom–hipokamp:** 42916053 quercetin'in mikrobiyomu ve hipokampal insülin sinyalini birlikte etkilediğini verdi → `mek:inflamasyon` köprüsü ve HFFD diyet bağlamı (`mek:fruktoz`).
- **Beşli açık:** fare vagus/mikrobiyom diyet modelleri; insan + hipotalamus + GBA + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (vagotomi geri alma; vagal duyarsızlaşma) |
| Ö3 — beşli açık | **Tuttu** (insan/hipotalamus ölçümü yok) |
| Ö4 — bağırsak/vagus/klinik | **Kısmen tuttu** (fare vagus/mikrobiyom; insan kohort bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 6'sı zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare vagotomi, elektroakupunktur ve diyet modelleri; §A.4 korundu. Vagotomi, EA ve quercetin deneysel uygulamalardır, öneri değil; 42860590 obezite değil davranış modelidir. Ledger'a yazılmadı.

## 7. Graf ve matris v269

| Ölçü | VA332 | VA333 |
|---|---|---|
| Kenar | 2174 | **2187** (+13) |
| Düğüm | 978 | **981** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 179293.0 > iştah 113231.1 > hipotalamus 85338.8 > leptin 47853.5 > inflamasyon 39502.6 > POMC-AgRP 30117.8.

## 8. AIKit iç-işleyiş bulgusu

166 uygulamanın ardından rule 7, bagirsak_beyin_ekseni'ni tek bir 'mikrobiyom-iştah hattı' anlatısından çıkarıyor: vagus kesilince etki kayboluyor, kısa yağlı diyet afferent sinyali duyarsızlaştırıyor ve quercetin mikrobiyomu hipokampal insülin sinyaline bağlıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA333 zinciri

VA44–VA332 → **VA333: bagirsak_beyin_ekseni 33→36 kaynağa çıkarıldı (vagotomi geri alma, vagal duyarsızlaşma, mikrobiyom-hipokamp; iştah/iltihap/fruktoz köprüleri); 2187 kenar/981 düğüm; matris v269**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va333_bagirsak_beyin_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
