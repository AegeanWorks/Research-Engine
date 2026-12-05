# Tur 514 — LEPTOB uluslararası kayıt çapraz-sorgusu: WHO ICTRP aynası, EU CTIS kanalı doğrulanamadı (İddia 1998–2000)

`#LEPTOB` `#WHO-ICTRP` `#EU-CTIS` `#K12g` `#kayıt-çelişkisi`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t514.md`](../scratch/k13-t514.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** T509'da ISRCTN API 404 dönmüş, yalnızca CT.gov aynaları bulunmuştu. **WHO ICTRP ve EU CTIS ilk kez sorgulandı.**

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK — ilaç adı yalnızca kaynak künyesinde geçer.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 1998–2000 (3) | 0 | 0 — LEPTOB açık kalır | 0 (Ö1/Ö3 doğru, Ö2 belirsiz) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Bağımsız WHO kaydı yok | **Doğru:** WHO ICTRP `Trial2.aspx?TrialID=NCT03974139` → kayıt **var ama CT.gov aynası** («Register: ClinicalTrials.gov, Last refreshed on: **13 November 2023**»). Bağımsız kayıt bulunamadı; ICTRP arama arayüzü `TrialList.aspx` **geçici olarak kullanılamıyor** → bu kanalda arama yapılamadı (K12g) | ✅ **Tuttu** |
| **Ö2** | EU CTIS'te karşılık yok | **Belirsiz:** `/ctis-public-api/search` POST'a `200 application/json` dönüyor ama **boş sorgu da dahil tüm sorgular 0 kayıt** → istek şeması yanlış/kanal doğrulanmadı. «Yok» hükmü **verilmedi** | ⚠ **Belirsiz** |
| **Ö3** | Arayüzler erişilemez olabilir | **Doğru:** WHO arama sayfası hata veriyor; WHO doğrudan kayıt sayfası ve CTIS API erişilebilir ama CTIS sorgu şeması doğrulanamadı | ✅ **Tuttu** |

## §2 — WHO ICTRP kaydından yeni birincil alanlar

- **Register:** ClinicalTrials.gov · **Last refreshed on: 13 November 2023** → kayıt 2023'ten beri tazelenmemiş (T506'daki CT.gov son güncelleme 2023-10-31 ile uyumlu).
- **Main ID:** NCT03974139 · **Date of registration:** 28/05/2019 · **Primary sponsor:** Lille Catholic University · **Secondary:** Centre Hospitalier Arras.
- **Public title:** «Impact of Metformin on Leptin Transport in Cerebrospinal Fluid of Obese Patients — **LEPTOB**».
- **Recruitment status: «Recruiting»** — ⚠ **CT.gov'da `UNKNOWN` (T506) iken WHO aynasında `Recruiting`** → iki kayıt sistemi arasında **durum çelişkisi**; her ikisi de 2023 verisini yansıtıyor.
- **Phase 2**, tek grup, açık etiketli, **Basic Science**, Fransa, hedef **n=31**, ilk kayıt 3 Temmuz 2020.
- **Results available: boş**; `Date Posted`, `Date of completion`, `Date of first publication`, `Results summary`, `Baseline characteristics`, `Outcome measures` — **tamamı boş**.

## §3 — Hüküm

- **LEPTOB açık kalır.** WHO ICTRP aynası sonuç alanlarının tamamen boş olduğunu bir kez daha doğruluyor; bu, T499/T506/T509'dan sonra **dördüncü bağımsız kanal** oldu (hepsi CT.gov kaynağına dayansa da farklı arayüzler).
- **Yeni kayıt: durum çelişkisi** — CT.gov `UNKNOWN` vs WHO ICTRP `Recruiting`. Bu, sponsorun 2023'ten beri güncelleme girmediğini ve iki sistemin farklı donmuş durumları gösterdiğini düşündürüyor; **«çalışma tamamlandı» ya da «yapılmadı» hükmü verilmez** (K12f).
- **EU CTIS hakkında hüküm yok** — kanal doğrulanmadı; K12g gereği boş sonuç kanıt olarak yazılmadı.
- Diğer borçlar (VA-44, 740, T495, SINTER, VA-159) değişmedi.

## §4 — Ne değişti

- **İddia 1998–2000** eklendi; türetilmiş dosyalar yenilendi.

## §5 — Kalibrasyon

Ö1/Ö3 doğru, Ö2 belirsiz. Ders: bir API `200 + application/json` döndüğü halde **boş sorgu bile 0 kayıt veriyorsa**, bu «veri yok» değil «istek şeması yanlış» işaretidir — T510'daki `FULL_TEXT:` alan hatasının registry versiyonu. Kanal doğrulanmadan negatif hüküm yazılmadı.
