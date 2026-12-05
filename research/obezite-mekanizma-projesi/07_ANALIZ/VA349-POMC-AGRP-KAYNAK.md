# VA349 — POMC-AgRP kaynakça çeşitlendi (38. tur); matris v285

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; CtBP2 baskı kaybı, üreme durumu ve GPR75 doku özgüllüğü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA348-kanonik-v273.csv dosyasından sıfırdan hesaplandı. 36-kaynak katmanında **POMC-AgRP** (69 kenar) vardı; hedef bu düğüm seçildi (alfabetik ilk; son doğrudan hedef VA326'da 33→36 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va349.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42522895** (2026, FASEB J) | Fare hipotalamus CtBP2 ChIP-seq | CtBP2 oksitoresigenik promoterleri baskılar; obezitede ayrılıp ifadeyi **derepresse** eder. |
| **42265978** (2026, J Neuroendocrinol) | Fare, gebelik/laktasyon AgRP fotometri | Gebelikte ghrelin yeme yanıtı **yok**, laktasyonda arttı; yemeyle AgRP baskılanması **yoktu**. |
| **42759884** (2026, Mol Metab) | Global/doku özgül Gpr75 KO | Global koruma enerji harcaması **düşerek** oldu; yalnız AgRP KO'su kilo azalttı. |

Sonuç: farklı kaynak **36 → 39**; 17 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `POMC AgRP+obesity+KO+food intake+mice`, `AgRP+not+food intake+mice`, `POMC+leptin+fructose+hypothalamus+mice`.
- **42522895** homeostatik baskının obezitede kaybolduğunu verdi → karşı-yön.
- **42265978** gebelikte ghrelin direnci ve yeme geri bildiriminin yokluğunu kaydetti → `MEASUREMENT_ABSENT`.
- **42759884** periferik KO'ların etkisiz, AgRP KO'sunun etkili olduğunu gösterdi → `MEASUREMENT_ABSENT` + karşı-yön.
- 42827204, 42883940, 42741020, 42469283, 42269609, 42941247 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **CtBP2:** 42522895 obezitenin epigenetik baskıyı bozduğunu gösterdi → `mek:istah_davranis`, `mek:hipotalamus` köprüleri.
- **Üreme:** 42265978 aynı AgRP nöronunun durum bağımlı farklı yanıt verdiğini kaydetti → `TEMPORAL_CONTEXT` + iştah/hipotalamus köprüleri.
- **GPR75:** 42759884 korumayı AgRP nöronlarına lokalize etti → `MEASUREMENT_ABSENT` (periferik KO null'ları) + iştah köprüsü.
- **Beşli açık:** fare hipotalamus; fruktoz + leptin aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (baskı kaybı; ghrelin direnci; periferik KO null'ları) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/leptin bir arada yok) |
| Ö4 — hipotalamus/ARC | **Tuttu** (CtBP2, AgRP fotometri, AgRP KO) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 6'sı zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare hipotalamus modelleri; §A.4 korundu. Footdrug benzeri genetik KO ve GSK-J4 tipi inhibitörler deneyseldir, öneri değil; 42265978 üreme fizyolojisi çalışmasıdır, obezite tedavisi iddiası taşımaz. Ledger'a yazılmadı.

## 7. Graf ve matris v285

| Ölçü | VA348 | VA349 |
|---|---|---|
| Kenar | 2366 | **2383** (+17) |
| Düğüm | 1026 | **1029** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 196256.7 > iştah 123918.4 > hipotalamus 94783.8 > leptin 50019.7 > inflamasyon 45510.6 > CBF 33790.3.

## 8. AIKit iç-işleyiş bulgusu

182 uygulamanın ardından rule 7, POMC-AgRP'yi tek bir 'Agrp=acık, POMC=tok' anlatısından çıkarıyor: obezite baskılayıcı transkripsiyonu bozuyor, aynı AgRP nöronu gebelikte ghrelin'e duyarsızlaşıyor ve GPR75 koruması yalnızca AgRP'de görülüyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA349 zinciri

VA44–VA348 → **VA349: POMC-AgRP 36→39 kaynağa çıkarıldı (CtBP2 derepresyonu, ghrelin durumu, GPR75 AgRP özgüllüğü; iştah/hipotalamus köprüleri); 2383 kenar/1029 düğüm; matris v285**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va349_pomc_agrp_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
