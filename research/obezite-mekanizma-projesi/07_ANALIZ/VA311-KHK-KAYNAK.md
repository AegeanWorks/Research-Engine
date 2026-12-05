# VA311 — KHK kaynakça çeşitlendi (5. tur); matris v247

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; türlere özgü güvenlik, bağırsak karşı-yönü ve insan AKI null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA310-kanonik-v235.csv dosyasından sıfırdan hesaplandı. 30-kaynak katmanında **KHK** (45 kenar) vardı; hedef KHK seçildi (son doğrudan hedef VA294'te 27→30 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va311.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42520955** (2026, Regul Toxicol Pharmacol) | Sıçan/köpek, PF-06835919 | Sıçan güvenlik bulguları köpeklerde **yok**, türlere özgü; terapötik düzeyde **PPAR aktivasyonu yok**. |
| **42664326** (2026, Sci Adv) | Fare, bağırsak KHK baskısı | Bağırsakta fruktoz katabolizmasını baskılama **beklenmeden** obezite/insulin direncini azalttı; ileal lenfler kısaldı, mikrobiyotaya bağlı makrofajlar azaldı. |
| **42302737** (2026, Am J Physiol) | n=12 insan çift kör RCT | Yüksek fruktozlu spor içeceği AKI belirteçlerini **artırmadı** (P=0.677). |

Sonuç: farklı kaynak **30 → 33**; 11 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `ketohexokinase+inhibitor+clinical`, `KHK+knockout+not+steatosis`, `fructokinase+fructose+kidney+trial`.
- **42520955** güvenlik bulgularının türe özgü olduğunu ve PPAR aktivasyonu olmadığını bildirdi → `MEASUREMENT_ABSENT`.
- **42664326** bağırsak KHK baskısının obeziteyi azalttığını gösterdi → karşı-yön.
- **42302737** içecek fruktoz oranının AKI riskini değiştirmediğini kaydetti → `MEASUREMENT_ABSENT`.
- 42910225, 40358849, 43016920, 42336330, 41555787, 41214144, 39418102, 41998215 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Türlere özgü güvenlik:** 42520955 sıçan karaciğer enzim indüksiyonunu köpeklerde görmedi → KHK inhibitörü güvenliğinin tür bağlamına duyarlılığı; `MEASUREMENT_ABSENT`.
- **Bağırsak karşı-yönü:** 42664326 bağırsak KHK'sını baskılamanın obeziteyi **azalttığını** gösterdi → 'KHK her yerde zararlı' anlatısı kırıldı; `mek:fruktoz`, `mek:inflamasyon`, `mek:bagirsak_beyin_ekseni` köprüleri.
- **İnsan AKI null'u:** 42302737 fruktoz oranı farkına karşın böbrek stres belirteci değişmedi → `mek:fruktoz` köprüsü + `MEASUREMENT_ABSENT`.
- **Beşli açık:** bağırsak/böbrek/güvenlik kompartmanları; insan + hipotalamus + KHK + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (PPAR null'u, karşı-yön obezite azalması, AKI null'u) |
| Ö3 — beşli açık | **Tuttu** (hipotalamus/iştah ölçümü yok) |
| Ö4 — karaciğer/bağırsak/tümör | **Kısmen tuttu** (bağırsak/böbrek; karaciğer/tümör bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | 9 adayın 9'u EPMC'de doğrulandı; 8'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Sıçan/köpek nonklinik, fare mekanistik ve insan krossover çalışmaları; §A.4 korundu. PF-06835919 deneysel ilaçtır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v247

| Ölçü | VA310 | VA311 |
|---|---|---|
| Kenar | 1933 | **1944** (+11) |
| Düğüm | 912 | **915** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 161205.5 > iştah 95948.2 > hipotalamus 74153.1 > leptin 44499.1 > inflamasyon 33504.1 > POMC-AgRP 27887.2.

## 8. AIKit iç-işleyiş bulgusu

144 uygulamanın ardından rule 7, KHK'i tek bir 'fruktoz katabolizma enzimi' anlatısından çıkarıyor: güvenlik bulguları türlere özgü, bağırsakta baskılama obeziteyi azaltabiliyor ve insan AKI riski fruktoz oranından etkilenmiyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA311 zinciri

VA44–VA310 → **VA311: KHK 30→33 kaynağa çıkarıldı (türe özgü güvenlik, bağırsak karşı-yönü, insan AKI null'u; fruktoz/iltihap/bağırsak-beyin köprüleri); 1944 kenar/915 düğüm; matris v247**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va311_khk_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
