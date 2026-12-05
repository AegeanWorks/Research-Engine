# Tur 492 — NCT03974139 (LEPTOB) denetimi: T491 tasarımı zaten kayıtlı, SONUÇ YOK (İddia 1929–1931)

`#VA-44` `#registry-denetim` `#LEPTOB` `#metformin` `#sonuç-yok`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t492.md`](../scratch/k13-t492.md) — arama/okuma ÖNCESİ kaydedildi.
**Kapsam:** T491'de açılan borç — NCT03974139'un durumu ve sonucu.

> ⚠ **§A.4:** Bu tur yalnızca **kayıt denetimidir**. Metformin doz şeması kayıtta mevcuttur; projeye **alınmaz**, özneye önerilmez, doz/protokol yazılmaz.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 1929–1931 (3) | 1928 / VA-44 (tasarım "yeni" değil) | NCT03974139 denetim borcu kapandı | 0 (Ö1/Ö2 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | resultsSection yok | API v2 **`hasResults: false`**; `resultsSection` alanı hiç yok | ✅ **Tuttu** |
| **Ö2** | Yayın yok | Europe PMC `NCT03974139 OR (metformin AND CSF AND leptin)` → **0 hit** | ✅ **Tuttu** |
| **Ö3** | 2019 kayıt, 2020'den sonra güncellenmemiş | **Kısmen:** first posted **2019-06-04**, son güncelleme **2023-10-31**; `statusVerifiedDate 2023-10`; ama `lastKnownStatus: **RECRUITING**`, yani "veri toplama bitti, sonuç girilmemiş" **değil**, "son güncelleme 2023'te kalmış" | ⚠ **Kısmen** |

## §2 — Kayıt alanları (ClinicalTrials.gov API v2, doğrudan okuma, 2026-11-21)

| Alan | Değer |
|---|---|
| NCT / akronim / org | **NCT03974139** · **LEPTOB** · RC-P0054 · Lille Catholic University + Centre Hospitalier Arras |
| Başlık | *"Study of the Communication of the Hypothalamus With the Periphery: Impact of Metformin on Leptin Transport in the Cerebrospinal Fluid of Obese Patients. A Monocentric Prospective Study"* |
| Durum | **UNKNOWN** · `lastKnownStatus: RECRUITING` · `statusVerifiedDate: 2023-10` |
| Tarihler | first submitted 2019-05-28 · **first posted 2019-06-04** · başlangıç **2020-07-03 (actual)** · birincil tamamlanma **2024-06-15 (estimated)** · çalışma tamamlanma **2024-09-30 (estimated)** · **son güncelleme 2023-10-31** |
| Tasarım | INTERVENTIONAL · Phase 2 · **SINGLE_GROUP** · BASIC_SCIENCE · masking NONE · **enrollment 31 (estimated)** |
| **Birincil sonlanım** | **"cerebrospinal fluid /plasma leptin ratio" — 3 ay** → **T491'de yazdığımız tasarımla AYNI ölçüm** |
| İkincil sonlanımlar | BOS/plazma glukoz, GLP-1, insulin, ghrelin oranları; BOS+plazma AgRP/POMC/NPY; çözünür leptin reseptörü; hipotalamik MRS (ADC, NAA, kreatin, kolin, glutamin/glutamat, **GABA**); ağırlık, abdominal çevre, yağ yüzdesi, yağsız kütle, indirekt kalorimetri; TFEQ/DEBQ |
| Katılımcı | 18-40 yaş, BMI>30, **tip 2 diyabet yok**; LP ve MRI kontrendikasyonu dışlayıcı |
| **Sonuç** | **`hasResults: false`** · IPD paylaşımı UNDECIDED |
| Yayın | Europe PMC'de **0** sonuç (NCT kimliği veya metformin+BOS+leptin sorgusu) |

## §3 — Hüküm

1. **T491'de "yeni tasarım" olarak yazdığımız ölçüm aslında 2019'da kaydedilmiş**: aynı hastada BOS/plazma leptini oranı, müdahale öncesi/sonrası. Bu, tasarımın **uygulanabilirliğini ve bilimsel meşruiyetini güçlendirir**, ama **yeniliğini ortadan kaldırır** (1929).
2. **Sonuç yok**: ne kayıtta resultsSection ne yayın. Tahmini tamamlanma tarihi (2024-09) geçmiş olmasına rağmen kayıt 2023-10'dan beri güncellenmemiş ve durum **UNKNOWN**. Dolayısıyla VA-44 **açık kalır**, ama gerekçe dördüncü kez daralır: *"ölçüm imkânsız" → "sonlanım seçilmedi" → "oran tasarımı gerekli" → **"tasarım kayıtlı, sonuç bekleniyor"*** (1930).
3. **Metformin kolu TG mekanizmasını izole etmez**: kayıttaki müdahale metformindir; projenin T480 hattında metforminin hipotalamik/GDF15 ve glukoz-düşüşü paradoksu zaten ayrı bir eksendir. Metforminin serum TG üzerindeki etkisi değişkendir; bu çalışmanın sonucu gelse bile **TG→KBB-taşıma** hükmünü doğrudan test etmez. Fibrat kolu (ve yağ-kütlesi stabilitesi koşulu) hâlâ boş (1917, 1928, 1931).
4. **Kayıt, projenin hipotalamik GABA/PNN hattıyla da örtüşüyor**: ikincil sonlanımlarda hipotalamik **GABA** MRS ve AgRP/POMC/NPY ölçümü var (T474-T477 hattı). Sonuç yayınlanırsa bu hat için de insan verisi olabilir → ayrı bir takip borcu.

## §4 — Ne değişti

- **VA-44** satırı (`veri-aciklari.md`): NCT03974139 denetim sonucu işlendi; tasarımın kayıtlı olduğu ve sonuç beklandiği şerhi eklendi.
- **İddia 1928**: "tasarım yeni" iması → "emsali kayıtlı" olarak düzeltildi (Kural 7 şerhi).
- **İddia 1929–1931** eklendi.
- Türetilmiş dosyalar yenilendi.

## §5 — Açılan borçlar / kendi hatalarım

| Borç | Durum |
|---|---|
| VA-44 | ⛔ açık — kayıtlı tasarımın sonucu yok; fibrat kolu hiç yok |
| NCT03974139 sonuç takibi | 🔍 **açık** — 2026 sonrası resultsSection veya yayın çıkabilir; periyodik denetim gerekir |
| LEPTOB ikincil sonlanımları (hipotalamik GABA, AgRP/POMC) | 🔍 yeni takip borcu — projenin T474-T477 hattıyla kesişir |

**Kendi hatalarım:** T491'de tasarımı "yeni/olgunlaştırılmış" olarak sundum; kayıt taramasını yalnızca *fibrat* terimiyle yapmışım. Metformin emsalini bulmuş ama **kaydın birincil sonlanımını okumamışım** — okusaydım T491'de "bu tasarım zaten kayıtlı" diyecektim. Bu, T490'daki model ikamesi hatasının bir tekrarı değil ama aynı kategoriye yakın bir **kapsam daraltması** (K12g benzeri): dar sorgu → eksik bağlam. Kaydedildi.
