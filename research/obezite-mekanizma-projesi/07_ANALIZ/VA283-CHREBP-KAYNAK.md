# VA283 — ChREBP kaynakça çeşitlendi (5. tur); matris v219

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; DNL null'u, koruyucu FAO ve adiposit insulin direnci ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA282-kanonik-v207.csv dosyasından sıfırdan hesaplandı. 25-kaynak katmanında **ChREBP** (40 kenar) vardı; hedef ChREBP seçildi (son doğrudan hedef VA261). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va283.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **38972375** (2024, Mol Metab) | Aldob−/− fare + ChREBP shRNA | ChREBP knockdown DNL enzimlerini/fraksiyonel DNL'yi **normalleştirdi ama** intrahepatik trigliseriti azaltmadı; F1P hem DNL substratı hem sinyal. |
| **38740087** (2024, Mol Metab) | Hepatosit ChREBPα KO/overexpression | KO FAO'yı bozdu, steatoz/iltihap/fibrozu **ağırlaştırdı**; overexpression CYP2C50 yoluyla korudu. |
| **29069585** (2017, Cell Rep) | Adiposit ChREBP KO | Sistemik insulin direnci, GLUT4 translokasyon bozukluğu, AT iltihabı; **9-PAHSA tamamen kurtardı**. |

Sonuç: farklı kaynak **25 → 28**; 11 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `ChREBP+fructose+lipogenesis 2024-2026`, `ChREBP+KO+HFD+liver`, `ChREBP+not+steatosis`, `ChREBP+adipose+insulin resistance`.
- **38972375** DNL düşmesine karşın IHTG'nin değişmediğini bildirdi → `MEASUREMENT_ABSENT`.
- **38740087** ve **29069585** KO modellerinde ChREBP'in **koruyucu** yönünü gösterdi → ters yön kayıtları.
- 42653001, 41196673, 29107286, 40076869, 41373582 zaten grafikte; 33137488 kayıt olarak tutuldu; derlemeler elendi.

## 4. Kopru ve sınırlar

- **DNL≠trigliserit:** 38972375 ChREBP'i baskılayıp DNL'yi düşürse de yağ birikimini azaltmadı → bu ayrışma ölçüm düzeyinde `MEASUREMENT_ABSENT`; `mek:DNL` ve `mek:fruktoz` köprüleri (F1P sinyali).
- **Koruyucu FAO:** 38740087 hepatosit ChREBPα'nın yağ asidi oksidasyonunu sürdürdüğünü ve kaybının MASH'ı ağırlaştırdığını gösterdi → `mek:inflamasyon` köprüsü.
- **Adiposit köprüsü:** 29069585 adipose ChREBP kaybının insulin direncine yol açtığını ve 9-PAHSA ile geri döndüğünü gösterdi → `mek:inflamasyon` köprüsü; 9-PAHSA deneysel uygulamadır.
- **Beşli açık:** fare karaciğer/adipoz; insan + hipotalamus + ChREBP + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (DNL↓ ama IHTG aynı; iki KO'da koruyucu yön) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — karaciğer/adipoz | **Tuttu** (merkeze aktarım yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 11 adayın 11'i EPMC'de doğrulandı; 5'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare karaciğer/adipoz modelleri; §A.4 korundu. ShRNA, 9-PAHSA ve PPAR agonistleri kaynaklarda deneysel uygulamalardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v219

| Ölçü | VA282 | VA283 |
|---|---|---|
| Kenar | 1624 | **1635** (+11) |
| Düğüm | 828 | **831** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 142010.1 > iştah 74313.1 > hipotalamus 61239.1 > leptin 39434.1 > POMC-AgRP 25727.5 ≈ inflamasyon 25719.4.

## 8. AIKit iç-işleyiş bulgusu

116 uygulamanın ardından rule 7, ChREBP'i tek bir 'lipogenik transkripsiyon faktörü' anlatısından çıkarıyor: DNL'yi düşürmek trigliseriti düşürmüyor, hepatosit ChREBPα yağ oksidasyonunu koruyor ve adiposit ChREBP kaybı insulin direnci yaratıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA283 zinciri

VA44–VA282 → **VA283: ChREBP 25→28 kaynağa çıkarıldı (DNL/IHTG ayrışması, CYP2C50–FAO koruması, 9-PAHSA ile geri dönen adiposit direnci; DNL/fruktoz/iltihap köprüleri); 1635 kenar/831 düğüm; matris v219**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va283_chrebp_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
