# Tur 513 — iPSC-AgRP hücre kaynağının atıf grafiği: E_GABA ölçümü hâlâ yok (İddia 1995–1997)

`#VA-44` `#iPSC` `#AgRP` `#atıf-grafiği` `#ölçüm-ikamesi`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t513.md`](../scratch/k13-t513.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** T495'in hücre kaynağı **Wang 2015** (PMID 25555215, JCI 2015; insan ESC/iPSC → SHH + NOTCH inhibisyonu → >%90 POMC/NPY/AgRP) üzerinden **ileri atıf grafiği** — T504'ün başlık/özet aramasından farklı, daha duyarlı kanal.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi yok.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 1995–1997 (3) | 0 | 0 — T495 tasarım borcu açık | 1 (Ö2 yanlış) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | E_GABA/klor/patch ölçümü yok | **Doğru:** 133 atıfın başlık+özet taramasında **patch-clamp = 0** (insan iPSC-AgRP için), **reversal = 0**, **chloride = 0**, **KCC2/NKCC1 = 0**; tek elektrofizyoloji kaydı **fare** transplantasyon çalışması | ✅ **Tuttu** |
| **Ö2** | Atıf 20-100, protokol ağırlıklı | **YANLIŞ:** OpenAlex **133**, S2 **125**, Europe PMC **105**, Crossref **16** → tahmin aralığın üstünde | ❌ **Yanlış** |
| **Ö3** | Takip çalışmaları var | **Doğru:** 2018 süper-obez iPSC, 2022 NPFF, 2023 protokol, 2026 ölçeklenebilir diferansiyasyon — fakat **hiçbiri E_GABA ölçmüyor** | ✅ **Tuttu** |

⚠ Crossref için ilk denemede yanlış DOI (10.1038/nm.3631) kullanıldı; doğru DOI **10.1172/jci79220** → 16. Yanlış DOI'dan gelen 8 sayısı kullanılmadı (K12g: kimlik doğrulaması).

## §2 — Yeni yöntem-komşu kayıtlar

| Kayıt | Yıl | Ölçüm | 740/E_GABA ile ilgi |
|---|---|---|---|
| **PMID 35328681** — NPFF Decreases Activity of Human Arcuate NPY Neurons (hNSC model) | 2022 | **sitotoplazmik kalsiyum salınımı hızı** (cAMP↓ → Ca²⁺ osc↓) | ⚠ İnsan ARC NPY nöronunda **fonksiyonel** ölçüm — ama **kalsiyum**, klor ters potansiyeli değil |
| **PMID 29681516** — Super-Obese Patient-Derived iPSC Hypothalamic Neurons | 2018 | transkriptom + grelin/leptin yanıtı + solunum fonksiyonu | ⚠ BMI≥50 donörlerden iHTN; fetal kimlik; **elektrofizyoloji yok** |
| **PMID 37272700** — Differentiation, Transcriptomic Profiling, and Calcium Imaging of Human Hypothalamic Neurons | 2023 | protokol: transkriptom + **kalsiyum görüntüleme** (sinaptik blokerlerle) | ⚠ İnsan hipotalamik nöron için yöntem emsali, **patch-clamp/E_GABA yok** |

Bunlar T495'in **hücre kaynağı ve kültür/maturasyon** adımlarını destekleyen gerçek insan modelleridir; fakat **ölçüm katmanı farklıdır**.

## §3 — Hüküm

- **T495 tasarım borcu açık kalır:** Wang 2015'i izleyen 133 çalışmanın hiçbiri bu iPSC-AgRP hücrelerinde GABA ters potansiyeli / hücre içi klor / KCC2-NKCC1 ölçmemiş. T504'ün başlık/özet hükmü atıf grafiğiyle de doğrulandı.
- **Beşinci ölçüm-ikamesi kaydı:** MRS-GABA (T493) → firing-rate (T502) → devre çıktısı (T503) → IPSC amplitüdü (T504) → **kalsiyum salınımı (bu tur)**. Hepsi «nöron aktivitesi» ile ilgili ama E_GABA'dan farklı yapılar; kanıt aktarımı yapılmadı.
- **İzleme rotası:** Wang 2015 atıf grafiğinde `patch-clamp`/`reversal potential`/`chloride` anahtarlarının periyodik taranması — yeni bir ölçüm çalışması çıkarsa burada görünür.
- Diğer borçlar (VA-44, LEPTOB, 740, SINTER, VA-159) değişmedi.

## §4 — Kalibrasyon

Ö1/Ö3 doğru, Ö2 yanlış (133 > 100). Ayrıca bir yanlış DOI kullanıldı ve fark edilip düzeltildi — T505/T506'daki kimlik doğrulama dersinin tekrarı. Ders: atıf grafikleri büyük ve gürültülü olabilir; anahtar kelime taramasını **başlık + özet** üzerinde yapmak ve eşleşmeleri tek tek kapsam denetiminden geçirmek gerekir (`mea` = "mean" yan eşleşmesi gibi).
