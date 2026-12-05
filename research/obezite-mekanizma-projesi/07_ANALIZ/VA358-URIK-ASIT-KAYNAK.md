# VA358 — ürik_asit kaynakça çeşitlendi (47. tur); matris v294

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; eşik etkisi, koruyucu gözlem ve düzeltilmiş null ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA357-kanonik-v282.csv dosyasından sıfırdan hesaplandı. 37-kaynak katmanında yalnızca **ürik_asit** (64 kenar) kaldı; hedef bu düğüm seçildi (son doğrudan hedef VA340'ta 34→37 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va358.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42801228** (2026, Int J Gen Med) | 3718 diyabetli, iki merkez | SUA–inme ilişkisi **doğrusal değil**, ~330-340 µmol/L eşik; cinsiyet eşikleri hipotez üretici. |
| **42574488** (2026, PLoS NTD) | 23.051 kişi prospektif kohort | Geçmiş şistosom enfeksiyonu hiperurisemi riskini **%11 azalttı** (gözlemsel). |
| **43058476** (2026, BMC Cardiovasc Disord) | 553 yatan kalp yetmezliği | UA mortaliteyle ilişkili **AMA** NT-proBNP/CRP/kreatinin/LVEF düzeltilince anlam kayboldu. |

Sonuç: farklı kaynak **37 → 40**; 8 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `uric acid+fructose+knockout+mice+liver`, `serum uric acid+not+cardiovascular risk+mendelian`, `uric acid+obesity+cohort+incident diabetes`.
- **42574488** koruyucu gözlemsel ilişki verdi → karşı-yön.
- **43058476** düzeltilmiş modelde anlamlılığın kaybolduğunu kaydetti → `MEASUREMENT_ABSENT`.
- **42801228** doğrusal yerine eşik etkisi gösterdi → karşı-yön.
- 43016920, 42336330, 43092846, 42717509, 42991583, 42499222, 42736555 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Eşik:** 42801228 SUA'nın doğrusal olmayan risk bölgesini tanımladı → `PARTIAL_MEASUREMENT`.
- **Koruyucu gözlem:** 42574488 beklenmedik düşük risk kaydetti → `PARTIAL_MEASUREMENT`; nedensellik yok.
- **Null:** 43058476 ürik asidin mevcut biyobelirteçlere ek bilgi sunmadığını verdi → `MEASUREMENT_ABSENT` + iltihap köprüsü.
- **Beşli açık:** insan kohortları; hipotalamus + ürik asit + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (eşik etkisi; koruyucu gözlem; düzeltilmiş null) |
| Ö3 — beşli açık | **Tuttu** (merkezi ölçüm yok) |
| Ö4 — böbrek/karaciğer/kardiyovasküler | **Tuttu** (kardiyovasküler kohortlar) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 7'si zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan gözlemsel kohortları; §A.4 korundu. Ürik asit düşürücü tedavi önerisi yok; eşik ve cinsiyet bulguları hipotez üretici, düzeltilmiş analizler nedensellik kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris v294

| Ölçü | VA357 | VA358 |
|---|---|---|
| Kenar | 2482 | **2490** (+8) |
| Düğüm | 1053 | **1056** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 206891.2 > iştah 129886.3 > hipotalamus 100821.4 > leptin 51469.1 > inflamasyon 48979.7 > CBF 34655.1.

## 8. AIKit iç-işleyiş bulgusu

191 uygulamanın ardından rule 7, ürik_asit'i tek bir 'yüksek = kötü' anlatısından çıkarıyor: risk eşikle başlıyor, bir enfeksiyon öyküsü daha düşük insidansla ilişkileniyor ve ürik asit yerleşik biyobelirteçler karşısında prognostik üstünlüğünü kaybediyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA358 zinciri

VA44–VA357 → **VA358: ürik_asit 37→40 kaynağa çıkarıldı (eşik etkisi, koruyucu gözlem, düzeltilmiş null; iltihap köprüsü); 2490 kenar/1056 düğüm; matris v294**. 37-kaynak katmanı artık boş.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va358_urik_asit_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
