# Tur 520 — SINTER veri deposu izi: dataset yok, kanalların bir kısmı erişilemez (İddia 2016–2018)

`#SINTER` `#DataCite` `#Zenodo` `#OSF` `#K12g`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t520.md`](../scratch/k13-t520.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** SINTER sonuç borcuna **yeni kaynak sınıfı**: araştırma veri depoları (DataCite DOI'leri, Zenodo, OSF). T496/T497/T501/T508/T511/T515'te taranmamıştı.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi yok.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2016–2018 (3) | 0 | 0 — SINTER açık kalır | 0 (Ö1/Ö2/Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | SINTER veri seti yok | **Doğru:** DataCite `query=SINTER recall-by-genotype` → **0**, `Huininga SINTER` → **0**, `Huininga` → **0**, PMID `42360635` → **0**; OpenAlex dataset araması sonuç üretmedi | ✅ **Tuttu** |
| **Ö2** | DXA/lean mass verisi yok | **Doğru:** hiçbir depo kaydı bulunamadı, dolayısıyla veri denetimi yapılamadı | ✅ **Koşullu** |
| **Ö3** | API erişilebilir | **Kısmen:** DataCite `200 JSON` ve bilinen terimle doğrulandı (`metformin` → **9.725**); **Zenodo 403** (traffic restriction), **OSF 404**, OpenAlex dataset filtresi **429** (rate limit) → bu üç kanal **doğrulanamadı** | ✅ **Tuttu** |

## §2 — Kanal doğrulaması (K12g)

- **DataCite:** `metformin` sorgusu 9.725 kayıt döndürdü → API çalışıyor. SINTER/Huininga/PMID sorgularının 0 dönmesi **gerçek negatif** olarak kaydedilebilir.
- **Zenodo:** `403 Forbidden — unusual traffic` → kanal kapalı, **«veri yok» hükmü verilmedi**.
- **OSF:** `/v2/search/` → **404** → kanal doğrulanamadı, hüküm verilmedi.
- **OpenAlex `type:dataset`** → **429 Too Many Requests** → kanal doğrulanamadı; genel arama (`search=SINTER recall-by-genotype dataset`) yalnızca tasarım makalesini ve alakasız kayıtları döndürdü.

## §3 — Hüküm

- **SINTER lean/fat mass sonuçları hâlâ yayınlanmadı.** Bu tur, veri deposu kanalını da (kısmen) kapattı: DataCite'ta SINTER adıyla/PMID ile/Huininga adıyla **hiçbir dataset DOI'si yok**. Zenodo/OSF/OpenAlex-dataset kanalları erişilemediği için onlar hakkında «yok» hükmü **yazılmadı**.
- **Yeni izleme rotası:** DataCite'ta periyodik `query=SINTER` kontrolü; bir depo kaydı çıkarsa tasarım makalesinin PMID/DOI'siyle çapraz doğrulanacak.
- Diğer borçlar (VA-44, LEPTOB, 740, T495, VA-159) değişmedi.

## §4 — Ne değişti

- **İddia 2016–2018** eklendi; türetilmiş dosyalar yenilendi.

## §5 — Kalibrasyon

Ö1/Ö2/Ö3 doğru. Ders: bir API'nin 0 dönüşü ancak **o API bilinen bir terimle doğrulandıktan sonra** negatif kanıt sayılır (DataCite burada doğrulandı); 403/404/429 ise hiçbir zaman «veri yok» anlamına gelmez (T510 alan hatası, T514 CTIS şeması, T515 Cloudflare 403 derslerinin veri-deposu versiyonu). SINTER için artık altı keşif kanalı dışlandı: dergi/registry, ön-baskı sürümü, atıf grafiği, tez/lab sitesi, kongre özeti, veri deposu.
