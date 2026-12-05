# Tur 510 — VA-44 yazar-ekseni, tam metin ve kayıt-izi: yeni insan fibrat+BOS leptini çalışması yok (İddia 1986–1988)

`#VA-44` `#yazar-ekseni` `#tam-metin` `#K12g` `#alan-duzeltmesi`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t510.md`](../scratch/k13-t510.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** T488/T501 (başlık+özet) ve T509 (emsal) sonrası VA-44'e **üç yeni kanal**: yazar ekseni, tam metin katmanı, kayıt sistemleri.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK — ilaç adları yalnızca kaynak künyesinde geçer.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 1986–1988 (3) | 0 | 0 — VA-44 açık kalır | 1 (alan adı hatası yakalandı) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Yeni insan çalışması yok | **Doğru:** `AUTH:"Banks WA" AND (gemfibrozil OR fenofibrate OR fibrate)` → **3 hit**, üçü de ledger'da mevcut: PMID **28990588** (2018), **18276751** (2008), **15111494** (2004). `Banks WA AND CSF AND leptin` → 7 hit, hepsi fare/diğer konu | ✅ **Tuttu** |
| **Ö2** | Tam metinde gömülü çalışma yok | **Doğru — ama kanal önce bozuktu:** ilk `FULL_TEXT:` sorguları 0 hit verdi; kontrol sorgusu `FULL_TEXT:"leptin"` bile **0 hit** döndü → alan **indekslenmemiş**. Doğru alan `BODY:` bulundu (`BODY:"leptin"` → 105.113 hit). Yeniden arama: `BODY:"gemfibrozil" AND BODY:CSF AND BODY:leptin` → 34, `BODY:fibrate AND …` → 23 hit; **tamamı derleme/kongre özeti**, tek birincil aday yine bilinen PMID 28990588 | ✅ **Tuttu (kanal düzeltildi)** |
| **Ö3** | Kayıtta protokol yok | **Doğru:** CT.gov `fibrate AND CSF AND leptin` → **0**, `gemfibrozil AND leptin` → **0**, `fenofibrate AND leptin` → **2** (NCT01099176, NCT00745407; BOS sonlanımı yok — T491 ile aynı) | ✅ **Tuttu** |

## §2 — Alan adı hatası ve düzeltmesi (kalibrasyon)

Europe PMC arama API'sinde **`FULL_TEXT:` alanı indekslenmemiştir** — `FULL_TEXT:"leptin"` bile 0 döndürüyor. Buna dayanarak «tam metinde fibrat+BOS leptini geçmiyor» hükmü verilmek üzereydi; bu **yanlış negatif** olurdu (K12g). Kontrol sorgularıyla doğru alan `BODY:` tespit edildi (`BODY:"leptin"` → 105.113, `BODY:"cerebrospinal fluid"` → 1 hit alt kümede çalışıyor). Daraltılmış `BODY:` sorguları da aynı sonucu verdi: `BODY:"CSF leptin" AND BODY:gemfibrozil` → 2 (ikisi derleme), `BODY:"leptin ratio" AND BODY:fibrate` → 3 (MASALA kohortu, PPARα fare, poster özeti), `BODY:"leptin transport" AND BODY:gemfibrozil` → 13 (derlemeler + bilinen Banks 2018).

⚠ **Yeni bir derlemede gömülü birincil veri ihtimali tamamen dışlanamaz** — tam metin anahtar-kelime eşleşmesi gürültülüdür; fakat bağımsız bir insan fibrat+BOS leptini çalışması bu üç kanalda da görünmedi.

## §3 — Hüküm

- **VA-44 açık kalır:** insan fibrat tedavisi altında BOS leptini / BOS:serum oranı ölçen bir çalışma hâlâ yok. T491'in tasarım hükmü (oran ölçülebilir, T509'da Rodrigues 2002 ile daha da pekişti) korunur; eksik olan **spesifik fibrat koludur**.
- Banks 2004 (PMID 15111494) ve Banks 2018 (PMID 28990588) yazar ekseninde tekrar doğrulandı; T498'in «fare figürü» sınırı geçerli.
- Diğer borçlar (LEPTOB, 740, T495, SINTER, VA-159) değişmedi.

## §4 — Ne değişti

- **İddia 1986–1988** eklendi; türetilmiş dosyalar yenilendi.

## §5 — Kalibrasyon

Ö1/Ö2/Ö3 doğru, fakat Ö2 ilk denemede **alan adı hatası** nedeniyle yanlış negatif üretecekti; düzeltildi. Ders: bir arama alanı boş döndüğünde, önce **o alanın bilinen bir terimle çalışıp çalışmadığını** kontrol et (T501 dar-sorgu, T508 platform, T509 ledger-kontrol derslerinin dördüncü varyantı). Bu turda yeni bir bilimsel kaynak eklenmedi — katkı, bir kanalın güvenilmezliğinin belgelenmesidir.
