# Tur 512 — Korgan 2021 ön-baskısının atıf grafiği: dergi versiyonu yok, ama yeni bir K5 karşı-kayıt (İddia 1992–1994)

`#Korgan2021` `#atıf-grafiği` `#K5` `#E_GABA` `#tonik-inhibisyon`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t512.md`](../scratch/k13-t512.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** İddia 740'ın tek dayanağı olan ön-baskıya yeni açı: **ileri atıf grafiği** (4 veritabanı) + tez/laboratuvar izi.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi yok.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 1992–1994 (3) | **740** (karşı-kayıt şerhi eklendi) | 0 — 740 D3/E3 kalır | 2 (Ö2/Ö3 yanlış) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Dergi versiyonu yok | **Doğru:** Crossref `type: posted-content`, `relation: {}`, `created: 2021-05-31`; OpenAlex `type: preprint`; S2 `venue: bioRxiv` → **hakemli versiyon yok**. Atıf grafiğinde de aynı çalışmanın dergi kaydı görünmüyor | ✅ **Tuttu** |
| **Ö2** | Atıflar derleme ağırlıklı, <20 | **YANLIŞ:** atıf sayıları **10** (OpenAlex), **8** (Crossref), **5** (S2), **1** (EPMC) — ama çoğu **birincil deneysel makale**, derleme değil | ❌ **Yanlış** |
| **Ö3** | Tez/kongre izi yok | **YANLIŞ:** **2 doktora tezi** atıf veriyor: `10.22215/etd/2022-15414` (2022, *Behavioural and Neurological Effects of Fructose Cessation and Reexposure*) ve `10.22215/etd/2024-16241` (2024, *Comparative effects of common dietary sugars…*) — Brock University ETD | ❌ **Yanlış** |

## §2 — Atıf grafiğindeki kayıtlar

| Kayıt | Yıl | Tür | 740 ile ilgi |
|---|---|---|---|
| Crème de la Créature (Front Behav Neurosci) | 2021 | makale | derleme |
| **High sucrose consumption decouples…** (PMID 36725979) | 2023 | makale | **bilinen kardeş çalışma** (T500) |
| Neural adaption in midbrain GABAergic cells (PMID 37910621) | 2023 | makale | **vlPAG**, ARC/AgRP değil |
| **Unaltered Tonic Inhibition in the ARC of DIO Mice (PMID 35786638)** | 2022 | makale | ⚠ **YENİ K5 KARŞI-KAYIT** — aşağıya bakın |
| Glial adaptations to HFD in MBH | 2025 | derleme | ilgili |
| PQBP1 / cognitive impairment (PPR1032439) | 2025-26 | makale/ön-baskı | dolaylı |
| Acute elevated dietary fat… AgRP projections (PMID 39209992) | 2024 | makale | ⚠ 48-saat akut HFD, projeksiyon değişmemiş |
| 2× Brock ETD tezi | 2022/2024 | dissertation | tez katmanı; içerik denetlenmedi |
| Aging reveals divergent responses (PPR1123462) | 2025 | ön-baskı | T502'de zaten kayıtlı |

## §3 — Yeni K5 karşı-kayıt: PMID 35786638

**Sa M, Lee JM, Park MG, … Yoon BE, Lee CJ. (2022) *Experimental Neurobiology*, DOI 10.5607/en22014.** Kronik HFD'de ARC astrositlerinde MAOB ve hücresel GABA **artıyor**, astrosit hipertrofisi oluyor; fakat **tonik GABA seviyesi whole-cell patch-clamp ile DEĞİŞMEMİŞ**. GABA_A α5 (GABRA5) ifadesi ve GAT1 aracılı GABA temizlenmesi artmış → homeostatik kompansasyonla tonik inhibisyon korunuyor.

⚠ **Katı kapsam sınırı:** bu çalışma **tonik inhibisyon** (ambient GABA, astrositik MAOB, GAT1) ölçüyor; **reversal potential = 0, chloride = 0, KCC2 = 0, NKCC1 = 0, phasic/IPSC = 0** ve **AgRP-spesifik ölçüm yok**. Dolayısıyla 740'ın *«HFD → KCC2/NKCC1 ile E_GABA depolarizasyonu → AgRP'de GABAerjik inhibisyon kaybı»* hükmünü **çürütmez** — fakat «ARC'de HFD GABAerjik inhibisyonu azaltır» biçimindeki **genellemeye karşı** yayınlanmış bir karşı-sinyaldir ve T503'ün başlık/özet avında kaçmıştır. T503'teki topiramate kaydı (PMID 41039657) «komşu/uyarı» iken bu kayıt **aynı beyin bölgesi, aynı yöntem sınıfı (patch-clamp)** olduğu için daha güçlü bir K5 kaydıdır — yine de doğrudan karşı kanıt değil.

## §4 — Hüküm

- **İddia 740 D3/E3 kalır** (ön-baskı, Crossref `relation: {}`), fakat kaynak sütununa artık **tarih damgalı K5 karşı-kayıt şerhi** eklenir: «ARC tonik inhibisyonu kronik HFD'de korunuyor (PMID 35786638) — E_GABA mekanizmasını test etmez, genel inhibisyon-kaybı hükmünü sınırlar».
- **Ö2 ve Ö3 yanlıştı:** atıflar derleme değil **birincil makale** ağırlıklı; ve **iki doktora tezi** mevcut. Her ikisi de ön-kayıt hatası olarak kaydedildi.
- Diğer borçlar (VA-44, LEPTOB, T495, SINTER, VA-159) değişmedi.

## §5 — Kalibrasyon

İlk kez bir turda iki ön-kayıt yanlış çıktı (Ö2/Ö3) — fakat Ö1 (asıl hüküm: dergi versiyonu yok) doğru kaldı. Ders: atıf grafikleri yalnızca «yayınlandı mı?» sorusunu değil, **kaçırılmış karşı-kanıtı** da taşır; T503'ün replikasyon avı başlık/özet tabanlıydı ve aynı bölgede patch-clamp yapan bir karşı-kaydı bulamamıştı. Kapsam sınırını korumak (tonik ≠ fazik ≠ E_GABA) kanıt aktarımı hatasını önledi.
