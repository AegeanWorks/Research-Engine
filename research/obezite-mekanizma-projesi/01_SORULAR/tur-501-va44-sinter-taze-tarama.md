# Tur 501 — VA-44 ve SINTER taze yayın taraması: yeni kanıt yok (İddia 1959–1961)

`#VA-44` `#SINTER` `#taze-tarama` `#negatif-izleme`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t501.md`](../scratch/k13-t501.md) — arama ÖNCESİ kaydedildi.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi yok.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 1959–1961 (3) | 0 | 0 — **negatif taze tarama kaydedildi** | 0 (Ö1/Ö2/Ö3 tuttu) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | İnsan fibrat+BOS leptini oranı yayını yok | **Doğru:** T488'in **aynı OR sorgusu** `(gemfibrozil OR fenofibrate OR fibrate) AND CSF AND leptin` → **1 hit**, yine yalnızca PMID 28990588 (Banks 2018; **BOS trigliseridi**, BOS leptini değil) | ✅ **Tuttu** |
| **Ö2** | SINTER vücut kompozisyonu sonucu yok | **Doğru:** `EXT_ID:42360635 AND 2026-06-26+` → yalnızca **tasarım makalesinin kendisi**; `SINTER/Recall-by-Genotype AND fat/lean/body composition AND 2026-06+` → **0 hit** | ✅ **Tuttu** |
| **Ö3** | Registry'de yeni kayıt/sonuç yok | **Doğru:** CT.gov `fenofibrate AND leptin` → **2** kayıt (NCT01099176, NCT00745407; BOS sonlanımı yok, T491 ile aynı); `SINTER` → **0 kayıt** | ✅ **Tuttu** |

## §2 — Yöntem notu (yanlış negatiften kaçınma)

İlk sorgu `TITLE_ABS:fibrate AND CSF AND leptin` **0 hit** döndü — fakat bu, T488'in 1 hit'lik sonucuyla çelişiyordu. Sebep: Europe PMC alan eşlemesinde `fibrate` tek başına `gemfibrozil`'i kapsamıyor. **Aynı OR sorgusu yeniden çalıştırıldı ve 1 hit doğrulandı.** Bu, dar terimle yapılan 0 hit'in «kanıt yok» olarak yorumlanmaması gerektiğinin bir örneğidir; kaydedildi.

## §3 — Hüküm

- **VA-44 açık kalır:** ne yayımlanmış ne kayıtlı fibrat+BOS-leptini-oranı çalışması var. İnsan serum leptininin fibrat altında azaldığı (T489) ile santral taşımanın ölçülmediği ayrı hükümler korunur.
- **SINTER açık kalır:** lean/fat mass ölçümü **tasarımda var** (T497) ama **sonuç yayını yok**. CT.gov'da SINTER kaydı olmadığı için izleme yayın üzerinden yapılmalı.
- **K5 taraması:** `body composition AND mastocytosis AND DXA` → 0 hit; T496'daki «mastositozda DXA yalnızca kemik, yağ kütlesi bildiren kohort yok» hükmü korunur (SINTER istisnası tasarım düzeyinde).

## §4 — Ne değişti

- **İddia 1959–1961** eklendi; türetilmiş dosyalar yenilendi.
- Diğer borçlar (LEPTOB hasResults:false, 740 D3/E3, T495 tasarımı) bu turda değişmedi.

## §5 — Kalibrasyon

Üç ön-kayıt da doğru çıktı; T498, T499, T500'den sonra dördüncü temiz tur. Teknik ders: bir negatif hüküm vermeden önce **bir önceki turun birebir sorgusunu** tekrar çalıştırmak gerekir — daraltılmış sorgunun 0 hit'i yanıltıcı olabilir (bkz. K12g: türetilmiş arama anahtarı).
