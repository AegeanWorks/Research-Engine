# Tur 525 — LEPTOB: CT.gov derivedSection + yeni EudraCT kimliği (İddia 2031–2033)

`#LEPTOB` `#EudraCT` `#CT.gov` `#derivedSection` `#RC-P0054`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t525.md`](../scratch/k13-t525.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** T506 CT.gov kaydını yalnızca `protocolSection` düzeyinde okumuştu; **`derivedSection`/`documentSection`/`resultsSection` ve kurum protokol kimliği hiç incelenmemişti.**

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK — ilaç adı yalnızca kaynak künyesinde geçer.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2031–2033 (3) | 0 | 0 — LEPTOB açık kalır | 0 (Ö1/Ö2/Ö3 doğru) |

## §1 — CT.gov tam kayıt alanları

- Üst düzey anahtarlar: `protocolSection`, **`derivedSection`**, `hasResults` — **`resultsSection` alanı hiç yok** (Ö2 doğru).
- `derivedSection` yalnızca `miscInfoModule` (`versionHolder: 2026-11-20`) ve `interventionBrowseModule` içeriyor — **`bibliographyModule` / `miscCitation` yok** → bağlantılı yayın **yok** (Ö1 doğru).
- `documentSection` **boş**.
- **Yeni kimlik: kurum protokol numarası `RC-P0054`** (daha önce kaydedilmemişti).
- `lastUpdateSubmitDate: 2023-10-30`; ikincil kayıt kimliği (`secondaryIdInfo`) **yok** (Ö3 doğru).

## §2 — RC-P0054 izi: EudraCT 2017-000082-72

`RC-P0054` Europe PMC'de 0 hit; fakat web aramasında **EU Clinical Trials Register** kaydına götürdü:

| Alan | Değer |
|---|---|
| **EudraCT numarası** | **2017-000082-72** |
| Sponsor protokol no | RC-P0054 |
| Başlangıç tarihi | 2019-01-03 |
| Country / durum | **FR (Ongoing)** |
| **Trial results** | **(No results available)** |

⚠ `clinicaltrialsregister.eu` doğrudan URL'leri WAF tarafından «Request Rejected» ile engellendi → veriler **arama motoru indeksinden** okundu; bu nedenle «sonuç yok» hükmü **dolaylı** ama birden fazla bağımsız indeks sayfasında aynı değer doğrulandı. T514'te EU CTIS API şeması doğrulanamamıştı; **eski EudraCT kaydı o boşluğu dolduruyor**.

## §3 — Hüküm

- **LEPTOB açık kalır** — ama artık sonuçsuzluk **beş kayıt katmanında** belgelenmiş: CT.gov (hasResults:false), WHO ICTRP aynası (boş sonuç alanları), EU CTIS (şema belirsiz), **EudraCT 2017-000082-72 (No results available)**, ve yayın/doku aramaları (0).
- **İki yeni izleme kimliği kaydedildi:** `RC-P0054` (kurum protokolü) ve `2017-000082-72` (EudraCT) — gelecekte sonuç yayını bu kimliklerle de aranabilir.
- Diğer borçlar (VA-44, 740, T495, SINTER, VA-159) değişmedi.

## §4 — Ne değişti

- **İddia 2031–2033** eklendi; türetilmiş dosyalar yenilendi.

## §5 — Kalibrasyon

Ö1/Ö2/Ö3 doğru. Ders: bir kaydın **yalnızca protocolSection'ını** okumak, içinde saklı kimlikleri (`orgStudyId`) kaçırmak anlamına gelir — T523'te JATS XML'in özeti aşması gibi, burada da **bir katman derine inmek** yeni bir kayıt sistemi açtı. WAF engeli nedeniyle doğrudan birincil kayıt okunamadı; indeks tabanlı okuma açıkça nitelendirildi (K12g).
