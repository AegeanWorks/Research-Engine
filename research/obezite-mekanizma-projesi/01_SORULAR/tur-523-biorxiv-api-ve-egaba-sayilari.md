# Tur 523 — bioRxiv yerel API'si + JATS XML: dergi yayını yok, E_GABA sayıları ortaya çıktı (İddia 2025–2027)

`#Korgan2021` `#bioRxiv` `#JATS` `#E_GABA` `#sayisal-veri`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t523.md`](../scratch/k13-t523.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** T500/T502 (Europe PMC), T512 (atıf grafikleri), T517 (SfN özeti) sonrası **bioRxiv'in kendi API'si ve JATS XML tam metni** ilk kez sorgulandı.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2025–2027 (3) | **740** (sayısal veri + platform doğrulaması) | 0 — 740 D3/E3 kalır | 1 (T517 «iç gerilim» çerçevesi düzeltiliyor) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | `journal-ref` dolu değil | **Doğru:** bioRxiv API kaydı **yalnızca v1**, **`published: "NA"`**, `journal-ref` alanı yok → dergi yayını **yok**; Crossref `relation: {}` (T512) ile uyumlu | ✅ **Tuttu** |
| **Ö2** | Tek sürüm | **Doğru:** `collection` dizisinde **1** kayıt (version "1", type "new results", 31 May 2021) | ✅ **Tuttu** |
| **Ö3** | API erişilebilir | **Doğru:** `200`, tam kayıt + **JATS XML tam metin URL'si** döndü | ✅ **Tuttu** |

Yeni künye: **sorumlu yazar Kristen M.S. O'Connell (The Jackson Laboratory)**; ortak yazar Kaczorowski (Univ. of Michigan); lisans `cc_by_nc_nd`; kategori neuroscience.

## §2 — JATS XML'den sayısal E_GABA verileri (T498'in figür düzeyi sınırı aşıldı)

Yöntem: **gramicidin perforated patch** (konvansiyonel whole-cell hücre içi Cl⁻'yi bozduğu için kullanıldı — T495 tasarımının birebir kaynakta doğrulanması).

| Koşul | E_GABA (mV) | p |
|---|---|---|
| NCD fed | **−47.09 ± 3.6** | referans |
| NCD fast | −51.01 ± 3.6 | adj. p = 0.9 |
| HFD 2 gün | −44.4 ± 5.2 | adj. p = 0.96 |
| **HFD 8 hafta** | **−29.4 ± 2.4** | **adj. p = 0.0003** vs NCD fed |

→ ~**17.7 mV** depolarizan kayma, yalnızca uzun süreli HFD'de; kısa HFD ve açlıkta yok.
⚠ Yazarlar açıkça: **KCC2 elektrönötr taşıyıcı olduğu için doğrudan elektrofizyolojik ölçülemiyor** → fonksiyon **dolaylı olarak E_GABA ile** değerlendirildi. Bu, «KCC2 kanıtı»nın dolaylılık derecesini netleştirir.

Ek veri (mIPSC amplitüdü, erkek): NCD fed 25.4 ± 1.1 pA → HFD fed **31.61 ± 3.3 pA** (adj. p = 0.01); dişilerde HFD fed 23.7 ± 1.7 (p = 0.22), HFD fast **36.9 ± 1.9** (p = 3.1×10⁻⁶).

## §3 — T517 çerçevesinin düzeltilmesi

T517'de «ön-baskı başlığı *loss of GABAergic inhibition* diyor, SfN 2023 özeti *GABA nörotransmisyonu arttı* diyor — iç gerilim» demiştim. **Bu yanlış çerçevelemeydi:** ön-baskının kendi özeti zaten iki cümleyi birlikte içeriyor — *«paradoxical increase in inhibitory input accompanied by a loss of GABA-mediated inhibition due to a depolarizing shift…»*. Yani gerçek bir çelişki yok, yalnızca sıkıştırılmış anlatım. Bumetanide ve KCC2 gen terapisi ise ön-baskıda **hiç geçmiyor** (JATS'ta `bumetanide` = 0) → T517'nin müdahale verisi gerçekten **yeni**.

## §4 — Hüküm

- **İddia 740 D3/E3 kalır** — bioRxiv `published: "NA"` ile dergi versiyonu olmadığı bir kez daha **birincil platformdan** doğrulandı; kongre özeti ve sayısal veri hakem denetimi sağlamıyor.
- **Ama kanıt niteliği yükseldi:** artık figür düzeyinde nitel atıf değil, **p-değerli sayısal E_GABA verisi** ve yöntem kısıtı (KCC2 dolaylı) kayıtlı.
- Diğer borçlar (VA-44, LEPTOB, T495, SINTER, VA-159) değişmedi.

## §5 — Kalibrasyon

Ö1/Ö2/Ö3 doğru; T517'nin «iç gerilim» yorumu düzeltilerek kaydedildi. Ders: özeti okurken iki farklı ifadeyi çelişki sanmak yerine **tam metne** bakmak gerekir — T518 (tam metin), T521 (PDF), T522 (engel) derslerinin bioRxiv versiyonu.
