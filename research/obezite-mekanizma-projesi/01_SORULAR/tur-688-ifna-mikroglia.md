# T688 — VA-58: IFN-α insan hipotalamik mikroglia özgüllüğünün kaynak teyidi

#IFN-alpha #TSPO #mikroglia #kinurenin #VA-58 #K12f #hucre-tipi

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2806, 2807, 2808 (D2/E2 + D9) | 709 ("hipotalamik mikroglialarda"), 755 (VA-58 kimliksiz), 2802 (VA-58 açık) | **VA-58 KAPANDI** · T184'ün dört borcu tamamlandı | 0 (Ö1/Ö3 tuttu, Ö2 kısmen, Ö4 teyitsiz bırakıldı) |

## K13 kartının sonucu
Ö1 **tuttu** — Nettis 2020 gerçek, 7 kişi, fp-düzeltmeli p=0,91. Ö2 **kısmen** — odaklı başlık sorgusu 0 hit, ama CSF/TSPO-hipotalamus sorguları API 502/timeout ile tamamlanamadı; K12f gereği "yok" değil "erişilemedi" yazıldı. Ö3 **tuttu** — periferik kinürenine meta-analizi N=315. Ö4 **teyitsiz** — hayvan birincili bu turda bulunamadı, kayıtlı komşu aktarılmadı. "En çok yanlış çıkmasını beklediğim" Ö2 shortoldu; taban-oran tahmini (VA-58'de kimlik yok) doğrulandı.

## Arama kaydı (Europe PMC REST; 2026-12-05)
- `AUTH:"Nettis N" AND TITLE_ABS:"TSPO"` → **0 hit** (yanlış baş harf; doğrusu Nettis MA, `EXT_ID:32152285` ile bulundu — K12g dersi).
- `TITLE_ABS:"interferon" AND TITLE_ABS:"TSPO" AND TITLE_ABS:"PET"` → 10; `TITLE_ABS:"interferon-alpha" AND TITLE_ABS:"kynurenine" AND TITLE_ABS:"patients"` → 20; `TITLE_ABS:"interferon-alpha" AND TITLE_ABS:"hypothalamus" AND TITLE_ABS:"microglia"` → **0 hit** (başarılı sorgu).
- K5 aleyhte ayrı geçiş: `TSPO AND hypothalamus AND PET` → 571 başlık (çoğu derleme/toplam PET), `interferon-alpha AND hypothalamic AND microglia` → 2394 geniş hit; **IFN-α sonrası hipotalamus-özel insan ölçümü yok**. CSF sorgusu 502 → erişilemedi.
- K12b: 3 PMID için geri-çekilme taraması → ilk denemede API 502, yeniden denemede **3 bulundu / 0 geri çekilme**.

## Ne değişti
- defter 709, 755, 2802 Kural 7 ile şerhlendi; "hipotalamik mikroglialarda" hücre-tipi atfı geri alındı.
- VA-58 kapatıldı: T184'ün dört borcu (VA-56/57/58/59) tamamlandı.

## Açılan borçlar
| VA-58b | BOS/postmortem/hipotalamus-özel TSPO-PET verisi gelirse hücre-tipi özgüllüğü yeniden değerlendirilir | 2806, 2807, 2808 |

## Kendi hatalarım
İlk PMID doğrulaması Europe PMC 502 döndüğünde aracın "BULUNAMADI" çıktısını veri yokluğu sanabilirdim; yeniden denedim ve 3/3 doğrulandı. Ayrıca yazar adını "Nettis N" aradım (0 hit) — doğrusu "Nettis MA" (K12g: türetilmiş niteliği arama anahtarı sanmak).
