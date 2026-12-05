# VA344 — NG2_glia kaynakça çeşitlendi (33. tur); matris v280

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; OPC ilaç taraması, GDM/VPA antagonizması ve yaş-bölge null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA343-kanonik-v268.csv dosyasından sıfırdan hesaplandı. 35-kaynak katmanında **NG2_glia** (60 kenar) vardı; hedef NG2_glia seçildi (alfabetik ilk; son doğrudan hedef VA325'te 32→35 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va344.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42493540** (2026, npj Drug Discov) | OPC taraması + kuprizone fare | CN045 (EC50 40 nM) OPC farklılaşmasını artırdı, remiyelinasyonu yükseltti; **kısa yarı ömür**. |
| **40774956** (2025, Transl Psychiatry) | GDM + prenatal VPA fare/OPC | Miyelinasyon azaldi **AMA** birleşik etki VPA tek başına gore **daha hafif** (ERK antagonizması). |
| **42936164** (2026, Aging Brain) | Kuprizone, genç/yaşlı fare MRI | Gençte forebrain hasarı; yaşlıda **değişim yok** ama serebellar çekirdekler duyarlı. |

Sonuç: farklı kaynak **35 → 38**; 11 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `NG2 glia+hypothalamus+obesity+mice`, `OPC+HFD+metabolic+mice`, `NG2 glia+not+remyelination+inflammation+metabolic`.
- **40774956** GDM'in VPA etkisini zayıflattığını gösterdi → karşı-yön.
- **42936164** yaşlı forebrain'de değişim olmadığını kaydetti → `MEASUREMENT_ABSENT`.
- **42493540** bileşiğin kısa yarı ömrünü verdi → `PARTIAL_MEASUREMENT`.
- 41065953, 40603647, 39325695, 35966104, 42562142, 42742406, 41957643 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **İlaç:** 42493540 CN045 insan/sıçan OPC'lerinde farklılaşmayı sürdü → `EVIDENCE` + `ANIMAL_MECHANISM`; kısa yarı ömür sınırı.
- **GDM/VPA:** 40774956 fetal OPC ERK sinyalinde antagonizma buldu → karşı-yön kaydı; clemastine deneyseldir.
- **Yaş/bölge:** 42936164 yaşa ve bölgeye bağlı duyarlılık gösterdi → `MEASUREMENT_ABSENT` + `mek:mikroglia` köprüsü.
- **Beşli açık:** fare OPC/miyelin ve GDM modelleri; fruktoz + leptin aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (GDM/VPA antagonizması; yaşlı forebrain null'u) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/leptin bir arada yok) |
| Ö4 — CNS/glial | **Tuttu** (OPC kültürü, hipotalamus dışı CNS, miyelin) |
| En çok yanlış çıkmasını beklediğim Ö1 | **Kısmen yanlış** — metabolik NG2 çalışmaları az ama üç birincil bulundu |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 7'si zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan OPC hücreleri ve fare modelleri; §A.4 korundu. CN045, clemastine ve kuprizone deneysel uygulamalardır, öneri değil; 40774956 obstetrik/otizm modelidir, obezite iddiası taşımaz. Ledger'a yazılmadı.

## 7. Graf ve matris v280

| Ölçü | VA343 | VA344 |
|---|---|---|
| Kenar | 2306 | **2317** (+11) |
| Düğüm | 1011 | **1014** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 191400.4 > iştah 118143.1 > hipotalamus 92716.2 > leptin 49544.7 > inflamasyon 43245.6 > CBF 32984.6.

## 8. AIKit iç-işleyiş bulgusu

177 uygulamanın ardından rule 7, NG2_glia'yı tek bir 'öncü hücre/iyileştirici' anlatısından çıkarıyor: ilaç taraması OPC farklılaşmasını artırıyor, GDM prenatal VPA etkisini zayıflatıyor ve yaşlanma forebrain'i miyelin hasarına karşı koruyup serebellumu duyarlı bırakıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA344 zinciri

VA44–VA343 → **VA344: NG2_glia 35→38 kaynağa çıkarıldı (OPC ilaç taraması, GDM/VPA antagonizması, yaş-bölge null'u; mikroglia köprüsü); 2317 kenar/1014 düğüm; matris v280**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va344_ng2_glia_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
