# Tur 532 — CTIS fibrat/PPARα taraması: BOS leptini sonlanımı yok (İddia 2052–2054)

`#VA-44` `#EU-CTIS` `#fibrate` `#PPAR` `#K12e`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t532.md`](../scratch/k13-t532.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** T530'da CTIS arama kanalı kalibre edilmişti; metformin/leptin/BOS aranmış, **fibrat/PPARα aranmamıştı** — bu tur VA-44 için o boşluğu kapatıyor.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK — ilaç adları yalnızca kaynak künyesinde geçer.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2052–2054 (3) | 0 | 0 — VA-44 açık kalır | 0 (Ö1/Ö2/Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Fibrat+BOS/leptin kaydı yok | **Doğru:** `fibrate` **0**, `fenofibrate` **3**, `gemfibrozil` **3**, `bezafibrate` **5**, `PPAR` **2**, `peroxisome proliferator` **0**, `hypertriglyceridemia` **14**, `adipokine` **0** — hiçbirinde `cerebrospinal` / `leptin` / `blood brain` / `hypothalamus` eşleşmesi **yok** | ✅ **Tuttu** |
| **Ö2** | Sonuç alanı dolu değil | **Doğru:** ilgili fibrat kaydı yok → sonuç denetimi yapılamadı | ✅ **Tuttu** |
| **Ö3** | Leptin ikincil sonlanımı komşu kanıt | **Kısmen:** tek PPAR-adjacent kayıtta **adiponektin** var, **leptin 0** | ⚠ **Kısmen** |

Fibrat kayıtlarının içerikleri: fenofibrate — lipid/kardiyovasküler ve onkolojik DDI çalışmaları; gemfibrozil — ilaç-ilaç etkileşim (DDI) çalışmaları; bezafibrate — uzun dönem güvenlik uzatma ve ek tedavi denemeleri.

## §2 — Tek PPAR-komşu kayıt (kanıt değil)

**EUCT 2025-520869-52-00** — *«The effects of vitamin D on bone, muscle and adipose tissue: a randomized double-blind phase IV study»*; status Authorised, publishDate 2026-03-28, **`results: {}` boş**. Tam kayıtta: `adiponectin` **6**, `PPAR` **2**, `adipose` **5**, fakat **`leptin` 0, `cerebrospinal` 0, `body composition` 0**. → VA-44'ün ne BOS ne serum leptin Kolunu destekler; **K12e gereği kanıt aktarımı yapılmadı**, komşu kayıt olarak bırakıldı.

## §3 — Hüküm

- **VA-44 açık kalır:** insan fibrat tedavisi altında BOS leptini / BOS:serum oranı kaydı CTIS'te de yok. T488 (dergi), T510/T516 (tam metin/mekanizma), T527 (Fransız tezler), T528 (Rodrigues atıf grafiği), T532 (CTIS) — beş bağımsız kanal aynı yönde.
- **Yeni izleme rotası:** CTIS `containAll: fibrate/fenofibrate/PPAR` periyodik taraması (kalibre şema T530'da kayıtlı).
- Diğer borçlar (LEPTOB, 740, T495, SINTER, VA-159) değişmedi.

## §4 — Ne değişti

- **İddia 2052–2054** eklendi; türetilmiş dosyalar yenilendi.

## §5 — Kalibrasyon

Ö1/Ö2 doğru, Ö3 kısmen. Ders: bir kayıtta **komşu adipokin** (adiponektin) ve **PPAR** geçmesi, hedef molekülün (leptin) ölçüldüğünü **göstermez** — T516 PPARα/OEA ve T521 GABA_A α3 derslerinin kayıt versiyonu. Tam kayıt `retrieve` ile okunmadan bu ayrım yapılamazdı.
