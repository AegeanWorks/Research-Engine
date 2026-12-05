# Tur 529 — VA-159: EU CTIS `retrieve` kanalı doğrulandı, Faz 3 sonuç alanı boş (İddia 2043–2045)

`#VA-159` `#EU-CTIS` `#NCT06366464` `#HBS-101-CL-312` `#K12g`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t529.md`](../scratch/k13-t529.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** T507 Faz 3'ü yalnızca CT.gov protocol/outcome düzeyinde okumuştu; T514'te EU CTIS API şeması **doğrulanamamıştı**. Yeni protokol kimliği (`HBS-101-CL-312`) ile **doğru CTIS retrieve uç noktası** bulundu ve ilk kez okundu.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK — ilaç adı yalnızca kaynak künyesinde geçer.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2043–2045 (3) | 0 | 0 — VA-159 açık kalır | 0 (Ö1/Ö2/Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | CT.gov resultsSection yok | **Doğru:** `hasResults: false`, `resultsSection` alanı yok; **EU CTIS `results: {}` boş** | ✅ **Tuttu** |
| **Ö2** | Bağlantılı yayın yok | **Doğru:** `derivedSection` yalnızca misc/condition/intervention browse modülleri; `bibliographyModule` yok; `documentSection` boş | ✅ **Tuttu** |
| **Ö3** | Yeni kurum kimliği var | **Doğru:** **`orgStudyId: HBS-101-CL-312`**; ayrıca EU CTIS **EUCT 2023-508307-21-00** ve `secondaryIdentifyingNumbers.nctNumber = NCT06366464` → çapraz kimlik doğrulandı | ✅ **Tuttu** |

## §2 — Yeni birincil kayıt: EU CTIS 2023-508307-21-00

`ctis-public-api/retrieve/2023-508307-21-00` → **200, 220.030 bayt JSON** (T514'te arama uç noktası şeması yanlıştı; `retrieve/{EUCT}` doğru biçim).
- **ctStatus:** Authorised · **ctPublicStatusCode:** 5 · **decisionDate:** 2025-02-10 · **startDateEU:** 2025-03-19 · **publishDate:** **2026-10-15** · **global/estimated end date:** **2027-03-12**.
- **Kısa başlık:** HBS-101-CL-312 · sponsor **Harmony Biosciences** · AB'de **67 özne** (toplam kayıt 134) · ülkeler arasında Avustralya vb.
- **Ana amaç:** EDS şiddeti; **ikincil amaç #4:** hiperfaji şiddeti; **HQ-CT + FSZQ** sonlanımı **`isPrimary: false`**.
- ⚠ Kaydın tamamında **`body weight` / `weight` ifadesi GEÇMİYOR** → VA-159'un yazılı kriteri (kilo birincil sonlanımı) karşılanmadı.
- **Kayıt gerekçesi:** Faz 3, FDA için EDS endikasyonunu destekleyecek **registrational trial**; Faz 2'nin «positive signal» verdiği ifade ediliyor (sponsor çerçevesi, bağımsız hüküm değil).
- **`removedCountries: [Czechia]`** (derivedSection) — operasyonel ayrıntı.

## §3 — Hüküm

- **VA-159 açık kalır** ve artık bir üst sınır var: Faz 3'ün öngörülen bitişi **Mart 2027** → sonuçların bu tarihten önce yayınlanması beklenmez. T518'deki Faz 2 tam-metin sinyali (HQ-CT −3.1, keşifsel) korunur.
- **Kanal başarısı:** T514'te doğrulanamayan EU CTIS, bu tur **doğru uç nokta** (`retrieve/{EUCT}`) ile doğrulandı → gelecek turlarda diğer EUCT kayıtları için yeniden kullanılabilir bir yöntem.
- **İzleme rotaları:** CTIS `retrieve/2023-508307-21-00`, CT.gov `resultsSection`, `HBS-101-CL-312`.
- Diğer borçlar (VA-44, LEPTOB, 740, T495, SINTER) değişmedi.

## §4 — Ne değişti

- **İddia 2043–2045** eklendi; türetilmiş dosyalar yenilendi.

## §5 — Kalibrasyon

Ö1/Ö2/Ö3 doğru. Ders: bir API'nin **arama** uç noktası yanlış şemayla çalışmazken **retrieve** uç noktası doğrudan kimlikle çalışabilir — T514'te «kanal belirsiz» bırakılan EU CTIS, doğru kimlik (web aramasıyla bulunan EUCT numarası) ve doğru uç nokta ile erişilebilirdi. Negatif hükümü kanal doğrulanmadan yazmamak doğruydu (K12g); şimdi kanal doğrulandı.
