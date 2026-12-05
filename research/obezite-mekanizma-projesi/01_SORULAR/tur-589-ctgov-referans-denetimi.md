# Tur 589 — CT.gov `referencesModule` denetimi: 3/5 kayıtta DERIVED yayın, NCT03247114 çıkarımı düzeltiliyor (İddia 2317–2321)

`#CTgov` `#referencesModule` `#DERIVED` `#oz-duzeltme` `#sonuc-erisilebilirligi`

**Tarih:** 2026-11-22
**K13 ÖN-KAYIT:** [`scratch/k13-t589.md`](../scratch/k13-t589.md) — **arama ÖNCESİ yazıldı** (disiplin korundu).
**Kapsam:** T588'de 5 kilit kaydın `hasResults: False` olduğu kaydedildi; **`referencesModule` alanı okunmamıştı** — T589 bu alanı denetler.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2317–2321 (5) | 4 (2317/2318/2319/2321) | 0 — **üçlü hâlâ açık** | **1 (T588 iddia 2313'teki «29806553 bu kaydın yayını değil» çıkarımı düzeltiliyor)** |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | 3/5 kayıtta referans olabilir | **Doğru:** NCT03247114→29806553, NCT02946983→32558624, NCT01713023→31365624 (**hepsi `type: DERIVED`**); NCT00651001 ve NCT02902224 → **0 referans** | ✅ **Tuttu** |
| **Ö2** | Üçlü kapanmıyor | **Doğru:** referanslar bileşen yayınları; üçlü tek çalışmada yok | ✅ **Tuttu** |
| **Ö3** | T588 hükmü korunuyor | **Doğru:** sonuç erişilebilirliği netleşti ama köprü açık | ✅ **Tuttu** |

## §2 — Referans tablosu

| Kayıt | hasResults | referencesModule | Sonuç erişilebilirliği |
|---|---|---|---|
| **NCT03247114** (hipotalamik fMRI) | False | **1 DERIVED: PMID 29806553** | ⚠ Kayıt bu yayını kendi listeliyor; **ama yayın glukoz-only (n=25), hipotalamus/fruktoz geçmiyor** → hipotalamik fruktoz sonucu abstract'te **rapor edilmedi** |
| NCT00651001 (leptin) | False | **0** | Sonuç/yayın yok |
| NCT02946983 | False | 1 DERIVED: PMID 32558624 | Yayın var (hipotalamus dahil beyin aktivitesi) |
| NCT02902224 | False | **0** | Sonuç/yayın yok |
| NCT01713023 | False | 1 DERIVED: PMID 31365624 | Yayın var (T1DM metabolik, iştah sonucu raporlanmadı) |

## §3 — Öz-düzeltme: T588 iddia 2313

T588'de şunu yazmıştım: *«29806553 — glukoz-only, n=25, hipotalamus geçmiyor → bu kaydın yayını DEĞİL»*. **Bu çıkarım yanlıştı:** CT.gov `referencesModule` alanı 29806553'ü **NCT03247114'ün DERIVED referansı olarak açıkça listeliyor**. Doğru hüküm:
- ✅ Kayıt ↔ yayın bağlantısı **gerçek** (registry tarafından kurulmuş).
- ⚠ **Ama** yayının abstract'i glukoz içici, n=25 ve hipotalamus/fruktoz içermiyor → **kaydın birincil sonlanımı olan «hipotalamik fruktoz yanıtı» bu yayında rapor edilmemiş** (farklı altküme, farklı analiz veya yayınlanmamış sonuç olabilir — belirlenemedi).
- Dolayısıyla T588'in «doğrudan yayın bulunamadı» hükmü **korunuyor**, gerekçe **düzeltiliyor**: yayın var ama içerik uyuşmuyor.

## §4 — Hüküm ve kalibrasyon

- **Ö1 doğru, Ö2/Ö3 doğru:** 3/5 kayıtta DERIVED referans var; ikisinde hiç referans yok; **hiçbiri fruktoz+hipotalamus+leptin/iştah üçlüsünü tek çalışmada raporlamıyor**.
- **K12f:** `hasResults: False` ≠ sonuç yok (kayıt sonuç bölümü postalanmamış); referans varlığı ≠ ilgili sonlanımın raporlandığı; DERIVED otomatik eşleştirme olabilir.
- **K12g:** 3 ayrı kaydın referansları birleştirilip üçlü kanıt üretilmedi.
- H03/Z4 korundu; §A.4: öneri YOK.

## §5 — Ders

Bir kaydın «yayını yok» hükmünü verirken yalnızca Europe PMC NCT-sorgusuna güvenmek eksikti — **CT.gov'un kendi `referencesModule` alanı daha yetkili bir kayıt↔yayın bağlantısı sunuyor**. Burada bağlantı vardı ama yayın içeriği kaydın birincil sonlanımını karşılamıyordu: **referans varlığı ile sonlanım raporlanması ayrı şeyler**. Öz-düzeltme, T588'in sonucunu değiştirmedi; gerekçesini hassaslaştırdı.
