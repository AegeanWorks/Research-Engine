# Tur 534 — iPSC-AgRP E_GABA tez katmanı: veri yok (İddia 2058–2060)

`#VA-44` `#iPSC` `#AgRP` `#dissertation` `#K12e`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t534.md`](../scratch/k13-t534.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** T495'in ölçüm boşluğuna **dissertation/tez katmanı** ilk kez uygulandı — T504 (başlık/özet), T513 (atıf grafiği), T521 (kongre özetleri) sonrası dördüncü kaynak sınıfı.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2058–2060 (3) | 0 | 0 — T495 açık kalır | 0 (Ö1/Ö2/Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | iPSC-AgRP E_GABA tezi yok | **Doğru:** `type:dissertation,title.search:AgRP` → **0**, `pluripotent GABA` → **0**, `AgRP electrophysiology` → **0**; 63 iPSC-nöron + 96 hipotalamik-nöron tezinin özet taramasında **iPSC×AgRP×GABA/reversal üçlüsü yok** | ✅ **Tuttu** |
| **Ö2** | Sayısal E_GABA yok | **Doğru:** hiçbir tezde AgRP + reversal potansiyeli (mV) birlikte görünmedi | ✅ **Tuttu** |
| **Ö3** | Kanal doğrulanabilir | **Doğru:** `iPSC neurons` → **63**, `hypothalamic neurons` → **96**, `AgRP` (genel) → **2.816** tez → OpenAlex dissertation alanı çalışıyor | ✅ **Tuttu** |

## §2 — Komşu tezler (kanıt değil)

| Tez | Yıl | İçerik | Kapsam sınırı |
|---|---|---|---|
| *Modeling SCN1A Epilepsy with Dual Isogenic Pairs of Human iPSC-derived Neurons* | 2019 | insan iPSC nöron + **GABA** | **epilepsi** modeli, AgRP/hipotalamus değil |
| *Modeling Rett syndrome with iPSCs-derived neurons* | 2018 | iPSC + GABA | nörogelişimsel hastalık |
| *Characterisation of developmental cues in early postnatal AgRP neurons* | 2020 | AgRP nöron gelişimi | **fare**, iPSC değil |
| *Effects of Insulin Resistance on Leptin Modulation of Hypothalamic Neurons* | 2013 | leptin + hipotalamik nöron | **fare**, iPSC değil |

⚠ Bunlar **komşu düğümler** — insan iPSC+GABA var ama AgRP yok; AgRP var ama iPSC yok. **K12e gereği kanıt aktarımı yapılmadı.**

## §3 — Hüküm

- **T495 tasarım borcu açık kalır:** dört kaynak sınıfı (dergi/özet, atıf grafiği, kongre özeti, tez) de insan iPSC-AgRP E_GABA ölçümü bulamadı.
- **Yeni izleme rotası:** OpenAlex `search=AgRP` + `filter=type:dissertation` periyodik taraması.
- Diğer borçlar (VA-44, LEPTOB, 740, SINTER, VA-159) değişmedi.

## §4 — Ne değişti

- **İddia 2058–2060** eklendi; türetilmiş dosyalar yenilendi.

## §5 — Kalibrasyon

Ders: bir kaynak sınıfında **komşu düğümlerin** varlığı (insan iPSC+GABA; fare AgRP) hedef bileşimin (insan iPSC+AgRP+GABA) varlığını göstermez — T516 PPARα/OEA, T521 GABA_A α3, T532 adiponektin/PPAR derslerinin tez versiyonu. Kanal doğrulaması (63/96/2816) olmasaydı 0 hit yanlış negatif olabilirdi.
