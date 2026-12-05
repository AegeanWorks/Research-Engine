# T690 — Ç-13 kapanışı: BHB "endojen HDAC inhibitörü" etiketinin sonu

#BHB #HDAC #butirat #hidroksibutilasyon #C13 #Tur26

| Yeni iddia | Şerh düşülen | Kapanan çelişki | Öz-düzeltme |
|---|---|---|---|
| 2812, 2813, 2814 (D1/E2 + D9) | Ç-13 (açık çelişki satırı), Tur 26 §6 madde 2 | **Ç-13 KAPANDI** · açık çelişki 46→45 | 0 (Ö4 "kısmen": tam metin erişilemedi) |

## K13 kartının sonucu
Ö1 **tuttu** — Shimazu 2013 PMID 23223453, özette "endogenous and specific inhibitor of class I HDACs" + fare dokularında asetilasyon artışı. Ö2 **tuttu** — Chriett 2019 PMID 30679586, birebir alıntı: *"a characteristic we could not identify in R-β-hydroxybutyrate in vivo nor in vitro"*. Ö3 **tuttu** — Edwards 2014 (C. elegans, PMID 25127866) BHB-HDACi yönünde, ama tür farkı. Ö4 **kısmen** — protokol farkları uzlaştırıyor; Ç-13'ün istediği Shimazu tam metni Europe PMC 500 ile erişilemedi, IC50 karşılaştırması yapılamadı. En çok yanlış çıkmasını beklediğim Ö4 gerçekten tam tutmadı.

## Arama kaydı (Europe PMC REST; 2026-12-05)
- `AUTH:"Shimazu T" AND TITLE_ABS:"hydroxybutyrate" AND JOURNAL:"Science"` → 1 (PMID 23223453); `EXT_ID:30679586` → 1; `BHB + HDAC inhibitor + 2012-2014` → 1 (Edwards 2014).
- `PMC3735349/fullTextXML` → **HTTP 500 (iki deneme)** → tam metin okunamadı; "IC50 düşük mM" özet düzeyinde doğrulanamadı, K12f gereği **"okunamadı" yazıldı, "yok" değil**.
- K5 aleyhte ayrı geçiş: `BHB + HDAC + inhibition` → 2 (Fanconi anemia hücreleri 37237966; miyotüb RNA-seq 34407998); `β-hydroxybutyrylation + obesity` → **0 hit** (başarılı sorgu) → obezite sonlanımı açık.
- K12b: 3 PMID → 3 bulundu, 0 geri çekilme.

## Ne değişti
- Ç-13 Kural 7 ile şerhlendi: geçici yasak cümlesi ~~geçici~~ → **kalıcı yasak** ("BHB endojen sınıf I HDACi" bu projede kullanılmaz).
- Mekanizma ayrımı kaydedildi: BHB'nin epigenetik etkisi **β-hidroksibütirilasyon** (acylation EKLEME), HDAC **bloklaması** değil; Chriett'te endotelde hafif pro-inflamatuar yön.
- Açık çelişki 46→45.

## Açılan borçlar
| Ç-13b | Shimazu 2013 tam metin IC50/protokol detayı erişilebilir olursa karşılaştırma tamamlanır; β-hidroksibütirilasyonun obezite sonlanımı var mı (0 hit) | 2812, 2814 |

## Kendi hatalarım
Ç-13'ün çözüm sütunundaki "Shimazu tam metnini oku" adımını atlamak yerine denedim; API 500 döndü. Bunu "makalede IC50 yok" sanmak K12f ihlali olurdu — erişilemedi olarak kaydettim ve kapanışı özet düzeyinde tuttum.
