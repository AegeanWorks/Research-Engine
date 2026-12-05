# Tur 526 — EudraCT doğrudan erişim denemesi: WAF engeli, WHO ICTRP'de karşılık yok (İddia 2034–2036)

`#LEPTOB` `#EudraCT` `#WHO-ICTRP` `#WAF` `#K12g`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t526.md`](../scratch/k13-t526.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** T525'te EudraCT **2017-000082-72** yalnızca arama indeksinden okunmuştu; bu tur **doğrudan yapılandırılmış erişimi** ve yeni kimliklerle çapraz kayıt aramasını denedi.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK — ilaç adı yalnızca kaynak künyesinde geçer.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2034–2036 (3) | 0 | 0 — LEPTOB açık kalır | 0 (Ö1/Ö2/Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Doğrudan erişim yok | **Doğru:** EU CTR'nin 5 uç noktası (`/rest/download/full`, `/rest/download/summary`, `/results`, `/FR`, `/rest/search`) **200 + «Request Rejected» WAF sayfası** döndürdü (244 bayt) | ✅ **Tuttu** |
| **Ö2** | Sonuç alanı dolu değil | **Doğru ama dolaylı:** doğrudan kayıt okunamadı → T525'in indeks tabanlı «**No results available**» hükmü **değişmeden korundu**; yeni birincil veri yok | ✅ **Tuttu** |
| **Ö3** | Yeni kişi/kurum bilgisi yok | **Doğru:** WHO ICTRP `TrialID=2017-000082-72` ve `TrialID=RC-P0054` sorguları **boş şablon** döndürdü (`leptin`/`metformin`/EudraCT sayısı **0** geçiş) → çapraz kayıt yok | ✅ **Tuttu** |

## §2 — Hüküm

- **LEPTOB açık kalır.** Bu turda yeni bilimsel veri **eklenmedi**; katkı, T525'in dolaylı okumasının **doğrudan alternatifi olmadığını** belgelemektir.
- **Kanal durumu:** EU CTR WAF'i hem HTML sayfaları hem REST/XML export uçlarını engelliyor → EudraCT kaydına birincil erişim bu ajandan mümkün değil. WHO ICTRP, EudraCT kimliğini indekslemiyor (yalnızca NCT03974139 CT.gov aynası mevcuttu — T514).
- **İzleme rotaları korunur:** `RC-P0054`, `2017-000082-72`, CT.gov `derivedSection` ve FR tez deposu (T519/T522).
- Diğer borçlar (VA-44, 740, T495, SINTER, VA-159) değişmedi.

## §3 — Kalibrasyon

Ders: bir kayıt sisteminin **bulunması** (arama indeksiyle) ile **okunabilmesi** (doğrudan API) ayrı şeyler — T522'de HAL Anubis, T520'da Zenodo, T515'te Cloudflare, burada EU CTR WAF. Bu dördüncü WAF/bot engeli, negatif hükmün yalnızca **kanal doğrulandığında** yazılabileceği kuralını pekiştiriyor (K12g).
