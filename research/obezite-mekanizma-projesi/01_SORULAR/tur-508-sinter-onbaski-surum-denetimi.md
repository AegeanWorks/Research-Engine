# Tur 508 — SINTER ön-baskı sürüm denetimi: gizli sonuç sürümü YOK (İddia 1980–1982)

`#SINTER` `#Research-Square` `#surum-denetimi` `#VA-157`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t508.md`](../scratch/k13-t508.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** VA-157/SINTER sonuç borcuna **yeni bir açıdan** yaklaşım — T496 (tasarım), T497 (tam metin), T501 (dergi/CT.gov tazeliği) sonrası **hiç sorgulanmamış ön-baskı sürüm geçmişi**.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi yok.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 1980–1982 (3) | 0 | 0 — «yeni sürümde sonuç var mı?» kolu kapatıldı | 1 (platform hatası yakalandı) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Yeni sürüm yok | **Doğru:** Research Square v1 sayfası açıkça **«You are reading this latest preprint version»** ve **«Version 1 posted 5 [Aralık 2025]»** diyor; `/v2` ve `/v3` → `Resource not found` | ✅ **Tuttu** |
| **Ö2** | Yeni sürüm olsa bile sayı yok | **Koşullu doğru:** yeni sürüm hiç yok; v1 ise T497'de tam metinden doğrulandığı üzere **yalnızca tasarım** (lean/fat mass *planlanmış*, sonuç yok) | ✅ **Koşullu** |
| **Ö3** | Başka kanalda sonuç yok | **Doğru:** v1 sayfası «Status: Published → Journal Publication published **26 Haz 2026**, *European Journal of Epidemiology*» diyor; bu, T501'in bulduğu **tasarım makalesinin kendisi** (PMID 42360635), sonuç değil | ✅ **Tuttu** |

## §2 — Yöntem hatası ve düzeltmesi (kalibrasyon)

İlk denemede bioRxiv sürüm API'si (`api.biorxiv.org/details/biorxiv/10.21203/rs.3.rs-8238983/v1`) **404** döndü. Sebep: SINTER ön-baskısı **bioRxiv'de değil, Research Square'da** (DOI öneki `10.21203/rs.3.rs-...`). Platformu doğrulayıp Research Square üzerinden okuyunca v1 bulundu. ⚠ 404'ü «ön-baskı yok» olarak yorumlamak **yanlış negatif** olurdu (K12g: arama aracı/kanalı doğrulanmadan yok hükmü verilmez). Bu, T501'deki dar-sorgu yanıltıcısının farklı bir varyantıdır.

## §3 — Doğrudan kayıt kanıtı (Research Square v1 sayfası)

- Başlık: *The SINTER study: A Recall-by-Genotype design with multidimensional musculoskeletal phenotyping across internal-medicine outpatient clinics*
- **«Version 1 posted 5 [Dec 2025]» · «You are reading this latest preprint version»**
- **«Status: Published — Journal Publication published 26 Jun, 2026 — Read the published version in European Journal of Epidemiology»**
- Hakem süreci zaman çizelgesi: First submitted 29 Kas 2025 → Editor assigned 03 Ara 2025 → Reviewers invited 03 Ara 2025 → Editor invited 08 Ara 2025 → Reviewers agreed 30 Oca 2026 → yayın 26 Haz 2026.
- `/v2` ve `/v3` → `https://www.researchsquare.com/error?message=Resource%20not%20found`.

## §4 — Hüküm

- **SINTER sonuç borcu açık kalır**, fakat artık bir olasılık daha dışlandı: **daha yeni bir ön-baskı sürümünde gizli sonuç yok**. T497'nin «tasarımda lean/fat mass var, veri yok» ve T501'in «dergi/CT.gov sonuç yok» hükümleri değişmedi.
- **Yeni izleme rotası:** Research Square v1 sayfasındaki «Status: Published» bağlantısı ve Eur J Epidemiol DOI'si → ileride sonuç makalesi çıkarsa buradan görünür. Kayıt olarak eklendi.
- Diğer borçlar (VA-44, LEPTOB, 740, T495, VA-159) değişmedi.

## §5 — Kalibrasyon

Ö1/Ö3 doğru, Ö2 koşullu doğru; ayrıca Ö1'in ilk denemesinde **platform hatası** yapıldı ve düzeltildi. Ders: bir ön-baskı için sürüm sorgusu yapmadan önce **hangi platformda** olduğu DOI önekinden doğrulanmalı (`10.1101` bioRxiv/medRxiv, `10.21203` Research Square). Üçüncü ardışık turda «kanal/etiket/varsayım» doğrulaması öne çıktı (T505 künye, T506 özet, T507 endikasyon-fenotip, T508 platform).
