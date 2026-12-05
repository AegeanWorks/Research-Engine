# T693 — Ç-15 kapanışı: hipotalamus mu beyin sapı mı — ikisi de, ayrı kompartmanlarda

#gliosis #hipotalamus #beyin-sapi #AP #ME #GFAP #Iba1 #C15

| Yeni iddia | Şerh düşülen | Kapanan çelişki | Öz-düzeltme |
|---|---|---|---|
| 2821, 2822, 2823 (D1/E2 + D9) | Ç-15 (açık çelişki satırı), Brown 2023 atfı | **Ç-15 KAPANDI** · açık çelişki 43→42 | 1 (Ö2 alıntı özette yok) |

## K13 kartının sonucu
Ö1 **tuttu** — Thaler 2012 (PMID 22201683) ve Schur 2015 (PMID 26530930) doğrulandı. Ö2 **kısmen yanlış** — beyin sapı çalışması PMID 32152264 (Stein 2020) bulundu ve yön özette teyitli (obezite DVC astrogliyozisini azaltıyor) ama satırdaki birebir alıntı ("alters gliosis in the brainstem but NOT the hypothalamus") özette yer almıyor; tam metin cümlesi doğrulanamadı. Ö3 **tuttu** — Van Hove 2026 Immunity (PMID 42810333): AP/ME ayrı kompartman, ME CLEC7A-high mikroglia yaş+metabolizma ile şekilleniyor. Ö4 **kısmen** — eşzamanlı AP+ME GFAP/Iba1 zaman seyri birincili bulunamadı. Ö5 **tuttu**. "En çok yanlış çıkmasını beklediğim" Ö2 kısmen yanlış çıktı. 4 PMID doğrulandı (ilk deneme API timeout, yeniden denendi), 0 geri çekilme.

## Arama kaydı (Europe PMC REST; 2026-12-05)
- `AUTH:"Thaler JP" + 2012` → PMID 22201683; `AUTH:"Schur EA" + obesity + 2015` → PMID 26530930.
- `TITLE_ABS:"gliosis" + brainstem + hypothalamus + high-fat` → **0 hit**; `TITLE_ABS:"area postrema" + GFAP + diet-induced` → **0 hit**; tam ifade araması `"high-fat diet alters gliosis"` → 1 (PMID 32152264).
- `TITLE_ABS:"circumventricular organs" + microglia + distinct` → PMID 42810333 (Van Hove 2026, Immunity).
- K5 aleyhte ayrı geçiş: yukarıdaki 0-hit'ler + `gliosis + area postrema` (6 hit, ilgisiz) — eşzamanlı ölçüm birincili **başlık/özet düzeyinde bulunamadı**; tam metin taraması değil.
- K12b: 4 PMID → ilk denemede API timeout ("BULUNAMADI" göründü, **API hatasıydı**), yeniden denemede 4 bulundu / 0 geri çekilme.

## Ne değişti
- Ç-15 Kural 7 ile şerhlendi: açık çelişki → **KAPANDI** (kompartman + belirteç farkı).
- Brown 2023 atfı bu turda teyit edilmedi (satırda PMID'siz kalır, dürüstlük notu 2821'de).
- Açık çelişki 43→42.

## Açılan borçlar
| Ç-15b | Aynı hayvanda AP + ME'de GFAP ve Iba1'in eşzamanlı, zaman seyirli ölçümü; VA-33'ün bölge seçiminin bu ışıkta yeniden değerlendirilmesi | 2823 |

## Kendi hatalarım
Ö2'de beyin sapı alıntısının özette bulunacağını varsaydım; Stein 2020 özette cümle yok, yön var. Alıntıyı "doğrulandı" yazmak yerine "yön teyitli, birebir cümle doğrulanamadı" diye kaydettim. Ayrıca pmid.ps1 ilk denemede API timeout ile "BULUNAMADI" bastı — bunu veri yokluğu sanıp devam edebilirdim; yeniden deneyip 4/4 doğruladım.
