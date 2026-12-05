# VA368 — POMC-AgRP kaynakça çeşitlendi (57. tur); matris v304

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; nedensellik null'u, cinsiyete özgü koruma ve fruktoz programlaması ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA367-kanonik-v292.csv dosyasından sıfırdan hesaplandı. 39-kaynak katmanında **POMC-AgRP** (81 kenar) vardı; hedef bu düğüm seçildi (alfabetik ilk; son doğrudan hedef VA350'de 36→39 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va368.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42958748** (2026, Adv Sci) | AgRP'ye özgü UBE3A silinmesi | Hiperfaji/obezite/hiperleptinemi; GSK-J4 düzeltti **AMA** UTX nedenselliği kanıtlanmadı. |
| **40956393** (2025, Pharmacol Rep) | Anne fruktoz diyeti, sıçan yavruları | Pomc/Agrp/Mc4r ifadesi değişti; erkeklerde sukroz tüketimi arttı (mezokortikolimbik). |
| **42680850** (2026, EMBO Rep) | POMC AMPKα1 KO | ERKEK farelerde BAT termojenezi/obezite direnci; **dişilerde etki yok**. |

Sonuç: farklı kaynak **39 → 42**; 18 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `AgRP neurons+KO+HFD+food intake`, `POMC neurons+optogenetic+feeding`, `POMC AgRP+fructose+hypothalamus`; ayrı K5 not-required/ablation-no-effect/compensation sorguları.
- **42680850** dişilerde koruma olmadığını verdi → `MEASUREMENT_ABSENT` + karşı-yön.
- **41679434** AgRP FGFR1 KO'nun HFD'de enerji dengesini bozduğunu gösterdi (karşı-yön).
- **42958748** UTX/ATF4'ün metabolik fenotipteki nedensel rolünün kurulmadığını kaydetti → `MEASUREMENT_ABSENT`.
- 42883940, 42827204, 42522895, 42741020, 42269609, 42265978 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **AgRP/leptin:** 42958748 AgRP nöronlarındaki proteostazın hiperfaji ve hiperleptinemiyi yönettiğini verdi → iştah/leptin/hipotalamus köprüleri.
- **Fruktoz:** 40956393 anne fruktozunun melanokortin ifadesini programladığını gösterdi → fruktoz/iştah köprüleri; bölge mezokortikolimbik, hipotalamik değil (`PARTIAL_MEASUREMENT`).
- **AMPK:** 42680850 POMC AMPKα1 silinmesinin erkeklere özgü koruma sağladığını kaydetti → AMPK/hipotalamus köprüleri.
- **Beşli açık:** fare/sıçan modelleri; fruktoz + POMC/AgRP + iştah/leptin aynı kayıtta yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (dişi null; UTX nedensellik null'u; KO koruması) |
| Ö3 — beşli açık | **Tuttu** (insan ölçümü yok, fruktoz ayrı kayıtta) |
| Ö4 — fare hipotalamus/ARC | **Kısmen tuttu** (ARC KO'lar + mezokortikolimbik fruktoz programlaması) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

Fare/sıçan ARC ve mezokortikolimbik modeller; §A.4 korundu. GSK-J4 deneysel uygulamadır, öneri değil; UBE3A/UTX nedenselliği ve 40956393'ün hipotalamik olmayan bölgeleri açıkça sınırlandırıldı. Ledger'a yazılmadı.

## 7. Graf ve matris v304

| Ölçü | VA367 | VA368 |
|---|---|---|
| Kenar | 2600 | **2618** (+18) |
| Düğüm | 1083 | **1086** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 217898.7 > iştah 138459.3 > hipotalamus 103819.4 > inflamasyon 52708.0 > leptin 52255.4 > CBF 38435.5.

## 8. AIKit iç-işleyiş bulgusu

201 uygulamanın ardından rule 7, POMC-AgRP'yi tek bir 'iştahı açan/swıran nöron çifti' anlatısından çıkarıyor: AgRP proteostaz kaybı hiperfaji yaratıyor ama önerilen epigenetik aracının nedenselliği yok, anne fruktozu mezokortikolimbik melanokortini programlıyor ve POMC AMPK silinmesi sadece erkekleri koruyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA368 zinciri

VA44–VA367 → **VA368: POMC-AgRP 39→42 kaynağa çıkarıldı (AgRP UBE3A hiperfajisi, anne fruktoz programlaması, POMC AMPKα1 cinsiyete özgü koruması; iştah/leptin/fruktoz/AMPK/hipotalamus köprüleri); 2618 kenar/1086 düğüm; matris v304**. 39-kaynak katmanında 3 düğüm kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va368_pomc_agrp_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
