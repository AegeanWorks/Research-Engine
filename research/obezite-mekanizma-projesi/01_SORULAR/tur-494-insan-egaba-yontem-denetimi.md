# Tur 494 — T493 borcu denetimi: insan E_GABA ölçümü VAR, ama AgRP nöronuna hiç uygulanmadı (İddia 1936–1939)

`#E_GABA` `#iPSC` `#AgRP` `#KCC2` `#yontem-denetimi` `#K5`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t494.md`](../scratch/k13-t494.md) — arama ÖNCESİ kaydedildi.

> ⚠ §A.4: yöntem/kaynak denetimidir; özneye özel ajan/doz/protokol önerisi YOK.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 1936–1939 (4) | 740, 1935 (borç daraltıldı) | T493'ün "insan E_GABA yöntemi yok" borcu **kısmen kapandı** | 1 (Ö1 fazla geniş kurulmuş) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | İnsan AgRP E_GABA ölçümü yok | **Doğru** ama fazla geniş: insan **AgRP** ölçümü yok; insan **doku/iPSC E_GABA** ölçümü **var** (Bakouh 2025, Gaeta 2024, Scalise 2022) | ⚠ **Kısmen** |
| **Ö2** | Korgan 2021 hâlâ ön-baskı | DOI+başlık sorgusu → **1 kayıt: PPR350265**, `pubType: Preprint`, bioRxiv 2021, 5 yıl sonra dergi yayını **yok** | ✅ **Tuttu** |
| **Ö3 (K5)** | İnsan iPSC/organoidde KCC2/NKCC1 var, AgRP-spesifik değil | **Güçlü doğrulama:** insan iPSC nöronlarında NKCC1/KCC2 oranı (PMID 35625812), insan beyin organoidinde KCC2 ↓ (PPR1297569), insan MCD dokusunda KCC2 Thr906 fosforilasyonu (PMID 39106285) — hiçbiri AgRP değil | ✅ **Tuttu** |

## §2 — Arama kaydı

| # | Sorgu | Hit | Hüküm |
|---|---|---|---|
| Q1 | `(AgRP OR agouti-related) AND (iPSC OR induced pluripotent OR organoid)` | **7** | İnsan iPSC hipotalamik-nöron platformları var; **E_GABA ölçümü yok** |
| Q2 | `"reversal potential" AND GABA AND (human OR iPSC OR patient)` | 64 | İnsan dokuda/iPSC'de E_GABA ölçümleri var — **AgRP yok** |
| Q3 | `DOI:10.1101/2021.05.31.446473 OR TITLE:"High-fat diet induced loss of GABAergic inhibition"` | **1** | Yalnızca **PPR350265** (ön-baskı) → iddia 740 korunur |
| Q4 (K5) | `(KCC2 OR NKCC1) AND (human iPSC OR human neuron OR organoid)` | **10** | İnsan KCC2/NKCC1 çalışmaları var, hiçbiri AgRP/obezite değil |

## §3 — Belirleyici kayıtlar

1. **PMID 39106285** — Bakouh N ve ark., *Brain* 2025;148(2):549-563, doi:10.1093/brain/awae262. **35 çocuk** (25 MTORopati + 10 kontrol), ilaç dirençli epilepsi cerrahisi. Özetten: *"CCC expression was regulated by the **WNK1/SPAK-OSR1** kinases through direct phosphorylation of **Thr906 on KCC2**, which was reversed by WNK1 and SPAK antagonists ... Interactions ... could be reversed by ... **rapamycin**, leading to a dephosphorylation of CCCs and recovery of the KCC2/NKCC1 ratio. The functional effect ... validated by the restoration of the depolarizing shift in the **equilibrium potential for GABA**, measured after incorporation of MCD membranes into **X. laevis oocytes** ... a re-establishment of normal Cl⁻ reversal potential."* → ★ **İnsan dokuda WNK1→SPAK/OSR1→KCC2 Thr906 motoru ve E_GABA'sı doğrudan ölçüldü**; rapamisin geri çevirdi. Bu, iddia 722/729'un **moleküler kolunu insan düzeyinde** destekler (AgRP kolu hariç) ve rapamisin hattıyla (403/443) kesişir | **D1/E1** (insan cerrahi doku + Xenopus elektrofizyoloji)
2. **PMID 38535283** — Gaeta A ve ark., *Membranes* 2024;14(3):64. İnsan ilaç-dirençli temporal lob epilepsisi **subikulum sinaptozomları**, iki elektrot voltage clamp: *"we recorded a **depolarized GABA reversal potential** in synaptosomes samples from the human epileptic subicula of TLE patients"* → ikinci insan E_GABA yöntemi | **D1/E1**
3. **PMID 35625812** — Scalise S ve ark., *Biomedicines* 2022;10(5):1075. **İnsan iPSC**-türetilmiş nöronlar (SCN1A ateşli nöbet), yüksek **NKCC1/KCC2 oranı**, membranlar **Xenopus oositlerine** enjekte edilip GABA akımları kaydedildi → iPSC + Xenopus yolu tescilli | **D1/E1**
4. **PMID 25555215** — Wang L ve ark., *JCI* 2015;125(2):796-808. İnsan ESC/iPSC'den **>90% POMC/NPY/AgRP** hipotalamik-benzeri nöronlar; p-AKT/p-STAT3 yanıtları → **AgRP hücre kaynağı var**, ama klor/E_GABA ölçülmedi | **D1/E1** (yöntem)
5. **PMID 28434791** — Yamada-Goto 2017 (*Neuropeptides*): insan iPSC nöronlarında AgRP, MC3R/MC4R mRNA'sı, cAMP yanıtı → aynı şekilde **E_GABA yok** | **D1/E1**
6. **PPR1297569** (2026 ön-baskı) — insan beyin organoidinde glioblastoma invazyonu **SLC12A5/KCC2 ↓** ve GABAerjik disfonksiyon → organoid KCC2 modeli var, AgRP yok.

## §4 — Hüküm

- **Borç daraldı:** T493'te "insan E_GABA ölçüm kolu yok" demiştik; doğru hükm şu: **yöntem var ve insan doku/iPSC'sinde çalışıyor, fakat AgRP nöronuna hiç uygulanmadı.** Köprü: insan hipotalamik-iPSC AgRP hücreleri (Wang 2015) + insan doku E_GABA protokolü (Bakouh 2025 / Scalise 2022, membran→Xenopus) — araştırma düzeyinde bir ölçüm yolu, **klinik protokol değil** (§A.4).
- **İddia 740 korunur:** Korgan 2021 5 yıl sonra hâlâ ön-baskı; AgRP kolu D3/E3. Moleküler kol (722/729) Bakouh 2025 ile insan dokuda **D1/E1** düzeyinde desteklendi — ama bu **AgRP'de değil**, kortikal MCD dokusunda.
- **K5 kaydı:** hiçbir insan iPSC/organoid çalışması AgRP klorunu ölçmedi; dolayısıyla "insan AgRP E_GABA" hükmü verilemez (K12f).

## §5 — Ne değişti

- **İddia 1935** şerhi: "yöntem yok" → "yöntem var, AgRP'ye uygulanmadı" (Kural 7).
- **İddia 1936–1939** eklendi; türetilmiş dosyalar yenilendi.

## §6 — Açılan borçlar / kendi hatalarım

| Borç | Durum |
|---|---|
| VA-44 | ⛔ açık (bu tur etkilemedi) |
| NCT03974139 sonuçları | ⛔ hâlâ yok |
| **İnsan iPSC-AgRP → E_GABA ölçümü** | 🔍 **daralmış borç** — yöntem mevcut, uygulama yok; araştırma tasarımı düzeyinde kayıt (T495 adayı) |
| Rapamisin × KCC2 Thr906 insan doğrulaması | ✅ eklendi (Bakouh 2025) — projenin rapamisin hattıyla çapraz bağ |

**Kendi hatalarım:** Ö1'i "insan E_GABA yöntemi hiç yok" anlamında kurmuşum; Ö3'ü zaten "var ama AgRP değil" diye tahmin etmişim — yani kendi Ö1 ve Ö3'üm çelişiyordu. Alan-kısıtlı sorgu Ö1'i dar tuttu; geniş Q2 64 hit verdi. Kalibrasyon: **ön-kayıt içi tutarlılık kontrolü yapılmamış**, bu turda düzeltildi ve kaydedildi.
