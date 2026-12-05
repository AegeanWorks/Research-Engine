# Tur 511 — SINTER ileri atıf grafiği: sonuç yayını yok (İddia 1989–1991)

`#SINTER` `#atıf-grafiği` `#OpenAlex` `#Crossref` `#Semantic-Scholar`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t511.md`](../scratch/k13-t511.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** SINTER sonuç borcuna **yeni açı** — tasarım makalesinin (PMID 42360635) **ileri atıf grafiği** ve yazar ekseni; T496/T497/T501/T508'de kullanılmadı.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi yok.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 1989–1991 (3) | 0 | 0 — SINTER açık kalır | 0 (Ö1/Ö2/Ö3 tuttu) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Atıf grafiğinde sonuç yayını yok | **Doğru:** dört bağımsız veritabanı da **0 atıf** bildirdi (aşağıya bakınız) | ✅ **Tuttu** |
| **Ö2** | Atıflar derleme/yöntem kategorisi | **Koşullu:** atıf hiç yok, kategori dağılımı oluşmadı | ✅ **Koşullu** |
| **Ö3** | Aynı grubun takip yayını yok | **Doğru:** birinci yazar Kirsty Huininga'nın 2026'da **tek** çalışması var (tasarım makalesi); son yazar Jeroen van Rooij'un 23 çalışmasının hiçbiri SINTER sonucu değil | ✅ **Tuttu** |

## §2 — Dört veritabanı, tek hüküm

| Veritabanı | Sorgu | Sonuç |
|---|---|---|
| **OpenAlex** | `cites:W7166155532` | **0** (`cited_by_count: 0`) |
| **Europe PMC** | `/MED/42360635/citations` | **`hitCount: 0`** |
| **Crossref** | `is-referenced-by-count` (DOI 10.1007/s10654-026-01419-w) | **0** (kayıt oluşturulma 2026-06-26) |
| **Semantic Scholar** | `citationCount` + `/citations` | **0** / boş liste |

⚠ Dört kaynağın aynı 0'ı vermesi, tek kaynağın 0'ından çok daha güçlü bir negatif kanıttır. ⚠ Makale yalnızca ~5 aylık olduğu için 0 atıf **beklenen** bir durum; bu, «sonuç yayını yok» hükmünü destekler ama «hiçbir zaman olmayacak» anlamına gelmez (K12f).

## §3 — Yazar ekseni

- **Kirsty Huininga** (OpenAlex A5119519276): 2026'dan itibaren **1** eser — yalnızca SINTER tasarım makalesi.
- **Jeroen van Rooij** (A5021938845): 2026'da **23** eser; BMD/FRAX meta-analizleri, çocukluk kemik yoğunluğu, PRS, gut mikrobiyomu vb. — **SINTER sonuç makalesi yok**.
- Tek ilginç komşu: SSRN ön-baskısı *«Recent BMI acceleration identifies limits of metabolic plasticity and ectopic fat deposition»* (10.2139/ssrn.6541759) — fakat özet açıkça **UK Biobank (n=123.836)** verisini kullanıyor, SINTER değil → **kanıt aktarımı yapılmadı**, ayrı kayıt.

## §4 — Hüküm

- **SINTER lean/fat mass sonuçları hâlâ yayınlanmadı.** Bu tur, sonuç makalesinin tasarım makalesine atıf vermiş olabileceği olasılığını kapattı.
- **Yeni izleme rotası:** dört atıf veritabanında periyodik `cited_by_count` kontrolü — bir sonuç makalesi çıkarsa büyük olasılıkla tasarım makalesine atıf verecek.
- Diğer borçlar (VA-44, LEPTOB, 740, T495, VA-159) değişmedi.

## §5 — Kalibrasyon

Ö1/Ö3 doğru, Ö2 koşullu. Ders: bir negatif hükmü **birden fazla bağımsız veritabanıyla** doğrulamak, tek kaynağın 0'ına güvenmekten çok daha sağlamdır (T510'daki alan-doğrulama dersinin tamamlayıcısı). Ayrıca yazar ekseninde çıkan UK Biobank ön-baskısı «ilginç ama başka kohort» diye ayrıldı — T503/T507'deki kanıt-aktarımı disiplininin devamı.
