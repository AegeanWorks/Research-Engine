# Tur 540 — LEPTOB PI'si yayın profilinde sonuç yok (İddia 2076–2078)

`#LEPTOB` `#yazar-profili` `#OpenAlex` `#kimlik-belirsizliği` `#K12g`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t540.md`](../scratch/k13-t540.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** T509'da yazar+konu aranmıştı, T519/T522'de tezi, T525/T526/T530'da kayıtları — **PI'nin yayın profili hiç taranmamıştı**. Bir sonuç makalesi NCT numarası taşımadan yayınlanmış olabilir.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK — ilaç adı yalnızca kaynak künyesinde geçer.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2076–2078 (3) | 0 | 0 — LEPTOB açık kalır | 0 (Ö1/Ö2/Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | PI yayınında sonuç yok | **Doğru:** Europe PMC `AUTH:"Florent V"` → **13** kayıt; `AND leptin` / `AND metformin` / `AND "cerebrospinal fluid"` → **0 / 0 / 0** | ✅ **Tuttu** |
| **Ö2** | BOS/serum sayısı yok | **Doğru:** hiçbir yayında insan BOS/serum leptini oranı yok | ✅ **Tuttu** |
| **Ö3** | Yeni kimlik yok | **Doğru:** OpenAlex'ta 5 ayrı «Florent» yazar varlığı (42/21/3/2/2 eser); hiçbirinin başlığında leptin/metformin/cerebrospinal **yok** | ✅ **Tuttu** |

## §2 — Yazar kimliği sorunu

Europe PMC `AUTH:"Florent V"` kayıtları **karışık**: ilgili olanlar hipotalamik MRI/anoreksi (PMID 32129746, 31484186), bariatrik cerrahi SIBO (38300481), SARS-CoV-2 GnRH/tanisit (PPR418987, PPR173914); **ilgisiz olanlar** trafik kuralı uyumu (34273624), CLT bina dinamiği (PPR868941), akciğer kanseri hormonal maruziyet (42989504). → Aynı ad farklı araştırmacıları kapsıyor; kurum (Lille) ve konu (hipotalamus/bariatrik cerrahi) birlikte doğrulanmalı (K12g).

OpenAlex 5 ayrı yazar kimliği sunuyor (A5037928109: 42 eser; A5129545388: 21; diğerleri 3/2/2) — **kimlik birleştirilmedi**, her biri ayrı tarandı.

## §3 — Hüküm

- **LEPTOB açık kalır:** PI'nin yayın profilinde metformin+BOS leptini sonucu yok; akademik veritabanı aramaları (T499/T509), kayıtlar (T506/T514/T522/T525/T526/T530) ve tezler (T519/T522) ile aynı yönde.
- **Yeni yöntemsel kayıt:** yazar-adı aramalarında **kimlik belirsizliği** — «Florent V» en az iki farklı alandan araştırmacıyı kapsıyor; tek başına yazar adı kanıt değil.
- Diğer borçlar (VA-44, 740, T495, SINTER, VA-159) değişmedi.

## §4 — Ne değişti

- **İddia 2076–2078** eklendi; türetilmiş dosyalar yenilendi.

## §5 — Kalibrasyon

Ders: bir PI adıyla arama yaparken **kurum + konu** çapraz doğrulaması şart; aksi halde ilgisiz çalışmalar sonuç sanılabilir. OpenAlex'ın aynı ad için birden fazla yazar varlığı sunması bu sorunu büyütüyor — kimlikleri birleştirmeden ayrı ayrı taramak doğru davranıştı (K12g).
