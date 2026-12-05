# VA271 — DNL kaynakça çeşitlendi (7. tur); matris v207

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; DNL/steatoz ayrışması, cinsiyet ve BCAA katmanı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA270-kanonik-v195.csv dosyasından sıfırdan hesaplandı. 23 kaynaklı mek grubunda **DNL** (33 kenar) vardı; hedef DNL seçildi (son doğrudan hedef VA263). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va271.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **40334788** (2025, J Nutr) | Sıçan HF/HFr | Fruktoz DNL'yi artırdı **ama** mitokondriyal oksijen/TCA da arttı; HF ve HF/HFr steatozu benzerdi. |
| **28559436** (2017, Am J Physiol Endocrinol Metab) | Sıçan HFFD, dişi/erkek/OVX | Dişilerde steatoz/lipogenez, erkeklerde karaciğer hasarı/iltihap; hepatik FGF21 yalnızca erkeklerde arttı; ovarektomi FGF21'i düşürüp yağı artırdı, estrogen geri çevirdi. |
| **42172899** (2026, BBRC) | Fare/hepatosit Bckdha KO | Fruktoz BCAA katabolizmasını baskıladı; Bckdha eksikliği lipit birikimini ve DNL genlerini (Srebf1/Acaca/Fasn/Scd1/Elovl6) artırdı. |

Sonuç: farklı kaynak **23 → 26**; 9 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `DNL+mitochondrial oxygen`, `FGF21+sex differences+fatty liver`, `BCAA catabolism+fructose+steatosis`, `DNL+not increased+fructose`.
- `DNL+mitochondrial oxygen` havuzunda **40334788** çıktı: DNL artarken steatoz farkı yok → `MEASUREMENT_ABSENT`.
- `FGF21+sex differences` havuzunda **28559436** çıktı: FGF21 cinsiyete özgü, iki köprü yazıldı.
- 42094865, 42641959 ve 40267913 zaten grafikte; tekrar sayılmadı.

## 4. Kopru ve sınırlar

- **DNL≠steatoz:** 40334788 DNL ve oksidatif ağların birlikte arttığını, steatozun ise HF ile aynı kaldığını gösterdi → 'DNL arttı yağ birikti' cümlesi bu modelde desteklenmiyor (`MEASUREMENT_ABSENT`).
- **Cinsiyet:** 28559436 lipogenez ve iltihap sonlanımlarını cinsiyete ayırdı → `mek:FGF21` ve `mek:inflamasyon` köprüleri.
- **Yeni katman:** 42172899 BCAA katabolizmasını DNL'nin yukarı akış düzenleyicisi olarak ekledi; hepatosit-spesifik KO, `PARTIAL_MEASUREMENT`.
- **Beşli açık:** üçü de hayvan; insan + hipotalamus + DNL + fruktoz + iştah/leptin bir arada yok.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (40334788 steatoz farkı yok; 28559436 cinsiyet zıtlığı) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — karaciğer kompartmanı | **Tuttu** (merkeze aktarım yapılmadı) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 5 adayın 5'i EPMC'de doğrulandı; 3'ü zaten grafikte |

## 6. Dürüst kısıt

Hayvan modelleri; §A.4 korundu, diyet/ilaç uygulamaları kaynaklara ait deneysel koşullar, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v207

| Ölçü | VA270 | VA271 |
|---|---|---|
| Kenar | 1510 | **1519** (+9) |
| Düğüm | 792 | **795** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 134258.1 > iştah 67796.2 > hipotalamus 56758.5 > leptin 36890.1 > POMC-AgRP 24564.1 > inflamasyon 22897.4.

## 8. AIKit iç-işleyiş bulgusu

104 uygulamanın ardından rule 7, DNL'yi tek bir lipogenez anlatısından ayırıyor: DNL artsa da steatoz artmayabiliyor, sonlanım cinsiyete göre değişiyor ve BCAA katabolizması yeni bir yukarı akış katmanı ekliyor. Aynı düğüm bu üç okunuşu ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA271 zinciri

VA44–VA270 → **VA271: DNL 23→26 kaynağa çıkarıldı (DNL/steatoz ayrışması, FGF21 cinsiyet dimorfizmi, BCAA katmanı); 1519 kenar/795 düğüm; matris v207**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va271_dnl_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
