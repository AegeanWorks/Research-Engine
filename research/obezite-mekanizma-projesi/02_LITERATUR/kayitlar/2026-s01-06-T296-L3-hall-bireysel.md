# S01.6 T296-L3 HALL-BİREYSEL ARAMA — Europe PMC (2026-11-04)

**Tur:** 296-L3 · **Soru:** S01.6 Hall-modelinin bireysel-düzey kestirim kanıtı var mı (Fig) ya da grup-ortalama tavanı mı geçerli
**Plan:** VA-194 ölçüm seti (Flint-VAS state-bataryası + SQ + içsel-disinhibisyon trait + Hall-model bireysel k; T278/Ç-68, iddia 1124)
**Kural:** adayların figür/tam-metnine bakılır, abstract-başlığı yetmez; yazar cümlesi iddia sayılır, veri sayılmaz. Ulaşılamayan tam-metinler Fig-borcu listelenir, sayı uydurulmaz.
**Şablon:** `99_SABLONLAR/calisma-kaydi.md` okundu (VERİ-sayıları olmadan kayıt tamamlanmaz ilkesi bu taramaya uygulandı: sayı Fig/Tab/metinden, abstract'tan değil; sayı yoksa kayıt taslak/açılmaz).

## TAM SORGU (tek dize, aynen)

```
TITLE_ABS:(Hall) AND TITLE_ABS:(energy expenditure OR adaptive thermogenesis) AND TITLE_ABS:(individual OR validation)
```

## ÇAĞRI

- **Endpoint:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(Hall)%20AND%20TITLE_ABS:(energy%20expenditure%20OR%20adaptive%20thermogenesis)%20AND%20TITLE_ABS:(individual%20OR%20validation)%20AND%20FIRST_PDATE:[2000-01-01%20TO%202026-12-31]&format=json&pageSize=25&resultType=core`
- **Tarih:** 2026-11-04
- **Filtre:** `FIRST_PDATE:[2000-01-01 TO 2026-12-31]` (≈ 2000–2026)
- **hitCount:** **1** (resultType=core, ilk dilim pageSize=25 çekildi)
- **Not:** Bu dosyada YALNIZCA yukarıdaki tek dize çalıştırıldı (T296-L3). Başka dize, yazar-arama (`AUTH:"Hall"`) veya atıf-taraması bu dosyada ÇALIŞTIRILMADI. Bu tarama iddia-defterine iddia YAZMAZ.

## SIRALAMA İLKESİ (S01.6 / VA-194)

Modelin bireysel-düzey kestirim kanıtı taşıyanlar (bireysel k fiti, bireysel EE/geri-bildirim Fig'i, skor↔k eşleşmesi) üstte; grup-ortalama fitler tavan-notuyla ayrı; abstract-only kayıtlar hariç (kural). Aleyhte-bulgular ayrı başlıkta toplanır (aşağıda).

## ADAYLAR (1, tamamı)

### R1. 1st ASEAN Conference on Medical Sciences bildirileri (konu-dışı; kayıt açılmadı)

- **Başlık:** 1st Asean Conference on Medical Sciences 18th–21th May 2001 Held at the Renaissance Hotel Kota Bharu, Kelantan, Malaysia.
- **Yazarlar / yıl / dergi:** Ressang A vd. (çok-yazarlı bildiri derlemesi) / 2001 / Malays J Med Sci
- **DOI / PMID:** DOI yok / PMID yok · **PMCID:** PMC3413650 (inEPMC=Y, inPMC=Y, hasReferences=N)
- **Tam metne erişildi mi:** konu-dışı olduğu için tam-metin Fig-okuması YAPILMADI (özet-düzeyi eleme yeterli; kayıt taslak bile açılmadı)
- **Supplement okundu mu:** hayır (konu-dışı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T296-L3

#### Arama kapsamı (R1)
- **Neden yakalandı:** `TITLE_ABS:(Hall)` terimi bu konferans-bildiri kaydını döndürdü; başlık/özet düzeyi sarkom-kemoterapi-cerrahi bildirileridir (dönen özet: ekstremite malign kemik tümörlerinde ampütasyon vs ekstremite-koruyucu cerrahi + adjuvan kemoterapi, 1970'lerde %20 → 2000'lerde ~%70 sağkalım anlatısı).
- **S01.6 ile ilgisi:** YOK (enerji harcaması / adaptif termojenez / bireysel validasyon içeriği yok; Hall-model yazarıyla ilişki yok).
- **Fig durumu:** Fig YOK (bakılmadı — konu-dışı eleme, kural gereği kayıt açılmadı).
- **Hüküm:** HARİÇ (kural gereği kayıt açılmadı; VERİ tablosu YAZILMADI).

### Hariç (kural gereği, kayıt açılmadı)
- R1 (yukarıda): konu-dışı konferans bildirileri; S01.6 dışı.

## FİGÜR-SEVİYESİ MİNİ-EKSTRAKSİYON

- **Yazılmadı.** Bu dizenin döndürdüğü tek aday konu-dışıdır; Fig/Tab sayısı YOKTUR, sayı uydurulmadı.
- **Grup-ortalama tavanı (mevcut yerel kayıt, yeniden doğrulanmadı — bu taramanın bulgusu değil):** Hall 2024 plato-modeli yerel kaydı (`2024-hall-plato-modeli.md`, PMID 38644683, 2026-11-03 doğrulamalı) grup-ortalama fitleri taşır; bireysel k + öznel skor eşleşmesi YOKTUR (o kaydın VERİDEN ÇIKARDIĞIMIZ bölümü). Bu T296-L3 taraması o kayda yeni sayı EKLEMEZ.

## ALEYHTE-BULGULAR (ayrı başlık)

1. **Bireysel-düzey kestirim kanıtı YOK (bu dizeyle):** `TITLE_ABS:(Hall) AND TITLE_ABS:(energy expenditure OR adaptive thermogenesis) AND TITLE_ABS:(individual OR validation)` dizisi 2000–2026 filtresinde on-topic SIFIR kayıt döndürdü (hitCount=1, tekil sonuç konu-dışı). Yani modelin bireysel-düzey kestirimine dair Fig-kanıt bu taramada BULUNAMADI — yokluk-hükmü tavanı korunur, bireysel-k iddiası ÜRETİLEMEZ.
2. **Arama-tasarım tavanı (yöntemsel aleyhte):** `TITLE_ABS` başlık+özet arar, yazar aramaz; Hall-yazarlı kayıtlar (örn. Hall 2024 plato-modeli) bu dizeyle YAKALANAMAZ. Bu, dizenin bireysel-kanıt YOKLUĞUNU değil, dizenin yazar-körlüğünü gösterir — "bireysel kanıt yoktur" genel hükmü bu tek dizeyle KURULAMAZ, yalnızca "bu dizeyle erişilemedi" denir (aşırı-okuma yasak).
3. **Grup-ortalama tavanı (aleyhte-yön):** Eldeki tek doğrulanmış Hall-mekaniği grup-ortalamadır (yerel kayıt); bireysel plato zamanlaması ve öznel skor↔k eşleşmesi ölçülmedi. VA-194'ün "bireysel k + skor eşleşmesi yok" açığı bu taramayla KAPANMADI.

## FİG-BORCU

- **Bu taramadan doğan Fig-borcu:** YOK (ulaşılamayan on-topic tam-metin yok; tek aday konu-dışı).
- **VA-194'ün devreden borçları (aynı duruyor, bu dosyada kapatılmadı):** Niemeier 2007 tam metni (PMID 17925475) + Drapeau 2007 tam metni (PMID 17045700) + Flint 2000 tam metni (PMID 10702749). Sayı yazılmadı (tam metinler okunmadı).

## SONUÇ (S01.6'ya geçiş)

- **Bireysel-düzey kestirim Fig'i var mı:** HAYIR (bu dizeyle) → VA-194 açık kalır.
- **Grup-ortalama tavanı mı geçerli:** EVET (mevcut yerel kayıt düzeyinde; bu tarama değiştirmedi).
- **Sonraki:** VA-194 yazar-tabanlı (`AUTH`) ve atıf-taraması ayrı turda; bu dosya T296-L3 tek-dize taramasıdır, iddia-defterine iddia YAZILMADI.
