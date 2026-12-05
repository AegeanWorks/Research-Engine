# VA325 — NG2_glia kaynakça çeşitlendi (14. tur); matris v261

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; NG2 aktivasyon karşı-yönü, glial stabilite null'u ve lipid/miyelin ekseni ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA324-kanonik-v249.csv dosyasından sıfırdan hesaplandı. 32-kaynak katmanında **NG2_glia** (51 kenar) vardı; hedef NG2_glia seçildi (alfabetik ilk; son doğrudan hedef VA306'da 29→32 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va325.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41102947** (2026, Glia) | Fare NG2/Sox10+ OPC hM3Dq | Aktivasyon proliferasyonu artırdı **ama** olgunlaşma/miyelin proteinini azalttı; erişkinde miyelin kaybı/apoptoz. |
| **41714323** (2026, Nat Commun) | Fare mediobazal hipotalamus snRNA-seq | Agrp en beslenme-duyarlı; **çoğu glial popülasyon stabil**; mikroglia/oligodendrosit orta değişim. |
| **42522778** (2026, FASEB J) | Fare oligodendroglial Tango2 KO | Serebellar miyelin kaybı, fosfolipit metabolizması down; B5 takviyesi kusuru hafifletti. |

Sonuç: farklı kaynak **32 → 35**; 11 kenar eklendi.

## 3. K5 — aleyhte arama

Yedi ayrı sorgu: `NG2 glia+hypothalamus+obesity`, `oligodendrocyte progenitor+HFD+metabolic`, `NG2 glia+not+remyelination+inflammation`, `NG2 glia+energy balance+mice`, `OPC+HFD+hypothalamic glia+mice`, `NG2 glia+insulin+glucose+brain`.
- **41102947** hM3Dq aktivasyonunun olgunlaşmayı geciktirdiğini gösterdi → karşı-yön.
- **41714323** glial popülasyonların beslenmeye karşı stabil olduğunu kaydetti → `MEASUREMENT_ABSENT`.
- **42522778** B5 takviyesinin miyelin kusurunu hafiflettiğini verdi → karşı manipülasyon.
- 41065953, 40603647, 39325695, 35966104, 42742406, 41801572, 39043444, 42562142, 42811021, 42782771 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **NG2 karşı-yön:** 41102947 aynı hücrenin aktivasyonunun proliferasyonu artırıp olgunlaşmayı baskıladığını gösterdi → `ANIMAL_MECHANISM` + `PARTIAL_MEASUREMENT`.
- **Hipotalamik stabilite:** 41714323 beslenme değişimine karşı çoğu glianın stabil kaldığını gösterdi → `MEASUREMENT_ABSENT` + `mek:hipotalamus` köprüsü.
- **Lipid/miyelin:** 42522778 oligodendroglial lipid metabolizmasını miyelin bütünlüğüne bağladı → `mek:DNL` köprüsü; B5 deneyseldir.
- **Beşli açık:** fare OPC/miyelin ve hipotalamik snRNA-seq; hipotalamus + NG2_glia + fruktoz + iştah/leptin aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (aktivasyon geciktiriyor; glial stabilite) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/iştah bir arada yok) |
| Ö4 — CNS/glial | **Tuttu** (OPC, hipotalamus, oligodendroglia) |
| En çok yanlış çıkmasını beklediğim Ö1 | **Kısmen yanlış** — metabolik NG2 çalışmaları az ama üç birincil bulundu |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 10'u zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare modelleri ve hipotalamik snRNA-seq; §A.4 korundu. hM3Dq DREADD, Olig2/Tango2 KO ve B5 takviyesi deneysel uygulamalardır, öneri değil; snRNA-seq gözlemsel. Ledger'a yazılmadı.

## 7. Graf ve matris v261

| Ölçü | VA324 | VA325 |
|---|---|---|
| Kenar | 2076 | **2087** (+11) |
| Düğüm | 954 | **957** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 171923.3 > iştah 105112.2 > hipotalamus 81872.9 > leptin 46094.8 > inflamasyon 37298.6 > CBF 29233.3.

## 8. AIKit iç-işleyiş bulgusu

158 uygulamanın ardından rule 7, NG2_glia'yı tek bir 'öncü hücre/iyileştirici' anlatısından çıkarıyor: aktivasyon olgunlaşmayı geciktiriyor, hipotalamik glia beslenmeye karşı çoğunlukla stabil kalıyor ve oligodendroglial lipid metabolizması miyelin kusurunu belirliyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA325 zinciri

VA44–VA324 → **VA325: NG2_glia 32→35 kaynağa çıkarıldı (aktivasyon karşı-yönü, glial stabilite null'u, lipid/miyelin ekseni; hipotalamus/DNL köprüleri); 2087 kenar/957 düğüm; matris v261**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va325_ng2_glia_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
