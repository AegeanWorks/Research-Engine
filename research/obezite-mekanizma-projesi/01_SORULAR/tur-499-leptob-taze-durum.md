# Tur 499 — NCT03974139 / LEPTOB taze durum denetimi: değişiklik YOK (İddia 1953–1955)

`#VA-44` `#LEPTOB` `#registry-denetim` `#null-sonuç`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t499.md`](../scratch/k13-t499.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** T492'de açılan «NCT03974139 sonuç takibi» borcunun taze kontrolü.

> §A.4: kayıt denetimidir; ajan/doz/protokol önerisi yok.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 1953–1955 (3) | 0 | 0 — **negatif izleme sonucu kaydedildi** | 0 (Ö1/Ö2 tuttu) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Kayıt değişmedi/results yok | **`hasResults: false`**, `resultsSection` yok, `lastUpdatePostDate: 2023-10-31` — T492 ile birebir aynı | ✅ **Tuttu** |
| **Ö2** | Yayın yok | Europe PMC `NCT03974139 OR (metformin AND CSF AND leptin)` → **0 hit** | ✅ **Tuttu** |
| **Ö3** | Askıda/tamamlanmış olabilir | **`lastKnownStatus: RECRUITING`**, `statusVerifiedDate: 2023-10` → «tamamlandı ama yazılmadı» doğrulanmadı; tahmini tamamlanma 2024-06/09 geçtiği için kayıt **bayat** | ⚠ **Belirsiz kaldı** |

## §2 — API v2 doğrudan alanlar (2026-11-21)

| Alan | Değer |
|---|---|
| NCT / akronim | **NCT03974139** · LEPTOB · RC-P0054 |
| Başlık | *Impact of Metformin on Leptin Transport in Cerebrospinal Fluid of Obese Patients* |
| `overallStatus` | **UNKNOWN** |
| `lastKnownStatus` | **RECRUITING** |
| `statusVerifiedDate` | **2023-10** |
| `lastUpdatePostDate` | **2023-10-31** |
| `primaryCompletionDate` | **2024-06-15 (ESTIMATED)** |
| `hasResults` / `resultsSection` | **false** / yok |
| Europe PMC yayın | **0 hit** |

## §3 — Hüküm

- **VA-44 açık kalır.** T492'deki «sonuç bekleniyor» şerhi **T499'da da aynen geçerli**; bu, projenin epistemolojisine uygun bir **negatif izleme çıktısıdır** (aranan ama bulunamayan veri = sonuç).
- Kayıt 2023-10'dan beri güncellenmemiş olmasına karşın tahmini tamamlanma tarihleri geçmiş → **bayat registry**; bundan «çalışma yapılmadı» veya «sonuç kötü» hükmü **çıkarılamaz** (K12f).
- **İzleme kararı:** LEPTOB durumu yalnızca periyodik taze sorgularla takip edilecek; yeni bir tur açmadan önce aynı API alanları kontrol edilecek (bugün 2. kez yapıldı: T492, T499).

## §4 — Ne değişti

- **İddia 1953–1955** eklendi; türetilmiş dosyalar yenilendi.
- Diğer borçlar (740 ön-baskı, T495 tasarım, SINTER sonuçları, VA-157 prevalans) bu turda **etkilenmedi**.

## §5 — Kendi hatalarım / kalibrasyon

Bu turda yanlış genelleme yapılmadı; Ö1 ve Ö2 tutarlı biçimde doğru çıktı. Ö3'ün belirsiz kalması, «UNKNOWN» durumunun **tek başına kanıt olmadığı** kuralını bir kez daha gösterdi. Tekrar eden bir desen yok — T498'den sonra ilk temiz tur.
