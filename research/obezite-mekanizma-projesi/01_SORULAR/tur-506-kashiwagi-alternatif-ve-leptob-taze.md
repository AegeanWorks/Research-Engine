# Tur 506 — Kashiwagi alternatif kimlik avı + LEPTOB taze durumu (İddia 1974–1976)

`#VA-153` `#LEPTOB` `#NCT03974139` `#kimlik-denetimi` `#K12g`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t506.md`](../scratch/k13-t506.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** (A) T505'te askıda kalan «Kashiwagi 2004 TIMP-3/sülfatlı-GAG» atfı için alternatif yazar/başlık varyantları; (B) NCT03974139'un CT.gov v2 doğrudan kayıt okuması.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi yok.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 1974–1976 (3) | **889** (TIMP-3 kolu yeniden şerhlendi) | **VA-153 substansiyel kapandı** | 0 (Ö1/Ö2/Ö3 tuttu) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Kashiwagi 2004 bulunamayacak | **Doğru:** 5 varyant sorgunun hiçbiri 2004 Kashiwagi/GAG kaydı dönmedi. `AUTH:"Kashiwagi" AND glycosaminoglycan` → 3 hit (2016 EXT2, **2003 Gendron/Kashiwagi**, 1999 apoE); `AUTH:"Kashiwagi M" AND 2003-2005` → 34 hit, TIMP-3 ile ilgili tek kayıt **PMID 16079149** (2005, reaktif bölge mutasyonları — GAG değil) | ✅ **Tuttu** |
| **Ö2** | Desteklenmiyor | **Doğru — ama önemli ayrıntı:** en yakın kayıt **PMID 14675751** (Gendron/**Kashiwagi** 2003) yalnızca GAG **salınımı inhibisyonu** değil, aynı zamanda **retinoik asit** ile uyarılmış explantları kullanıyor → «Kashiwagi 2004» **yıl hatası + yanlış PMID** ile bu 2003 makalesi olabilir. Ayrıca **PMID 25176127** (Troeberg 2014) özette açıkça «**TIMP-3 binds to sulfated ECM glycosaminoglycans**» diyor → öz hüküm destekleniyor, ama **başka yazar/yıl** | ✅ **Tuttu (kısmi destek)** |
| **Ö3** | LEPTOB değişmedi | **Doğru:** CT.gov v2 doğrudan kayıt okuması → `overallStatus: UNKNOWN`, `hasResults: false`, `lastUpdate: 2023-10-31`, `studyFirst: 2019-06-04`, `primaryCompletion: 2024-06-15 ESTIMATED` (≈2,5 yıl gecikmiş); Europe PMC `NCT03974139 OR "LEPTOB"` → 15 hit, **tamamı yanlış eşleşme** (leptospiroz PCR, "transport" gibi) | ✅ **Tuttu** |

## §2 — Kashiwagi bulmacasının çözümü (iki ayrı kayıt)

| Alt-hüküm | Kaynak | Derece |
|---|---|---|
| RA → aggrecanase → GAG salınımı; N-TIMP-3 bunu doz bağımlı frenler | **PMID 14675751** — Gendron C, **Kashiwagi M**, Hughes C, Caterson B, Nagase H (2003, *FEBS Lett*), DOI 10.1016/s0014-5793(03)01295-x. Özet: «N-TIMP-3… inhibits glycosaminoglycan release from bovine nasal and porcine articular cartilage explants stimulated with IL-1α **or retinoic acid** in a dose-dependent manner» | **D1/E2** |
| TIMP-3'ün sülfatlı GAG'lara **direkt bağlanması** ve sülfasyon deseninin trafiği/afiniteyi kontrolü | **PMID 25176127** — Troeberg L ve ark. (2014, *Chem Biol*), DOI 10.1016/j.chembiol.2014.07.014. Özet: «**TIMP-3 binds to sulfated ECM glycosaminoglycans**… heparan sulfate and **chondroitin sulfate E** selectively regulate postsecretory trafficking… sulfation pattern was crucial» | **D1/E2** |

⚠ **K12g uyarısı:** «Kashiwagi 2004» künyesi ve yanlış PMID 15280384 **hâlâ doğrulanmış değil**; yazılmaz. En olası açıklama **14675751'in yıl hatası** (2003→2004) + PMID kaymasıdır, fakat bu bir *çıkarım*, kesin kimlik değildir. CSE ≠ tam olarak C4S/C6S → sülfasyon-desen ayrımı korunur.

## §3 — Hüküm

- **İddia 889'un öz hükmü artık iki hakemli birincil kaynakla destekleniyor** → TIMP-3 kolu için `D3/E3 + kanıtlı askıda` statüsü **D1/E2'ye yükselir**. Spesifik «Kashiwagi 2004» atıf dizgesi ise **doğrulanmadan kalır**, ledger'da şerh olarak durur.
- **VA-153 substansiyel olarak kapandı:** 4 yanlış PMID'in 3'ü T505'te kurtarıldı; 4.'sü (Kashiwagi) için öz mekanizma T506'da ayrı kaynaklarla doğrulandı. Yalnızca *orijinal künye dizgesi* kurtarılamadı — bu, bilimsel hükmü değil, atıf bütünlüğünü ilgilendirir.
- **LEPTOB açık kalır:** sonuç yok, yayın yok, kayıt 2023'ten beri güncellenmemiş. T499 ile aynı hüküm, bu kez doğrudan API alan okumasıyla (`hasResults:false`, `resultsFirstPostDate` yok) desteklendi.
- Diğer borçlar (VA-44, SINTER, 740, T495) bu turda değişmedi.

## §4 — Ne değişti

- **İddia 889** kaynak sütununa T506 şerhi eklendi (T505 şerhi korundu).
- **İddia 1974–1976** eklendi; türetilmiş dosyalar yenilendi.

## §5 — Kalibrasyon

Ö1/Ö2/Ö3 doğru. Ö2'de ilk görünümde «destek yok» sanılan en yakın kayıt (14675751), tam okunduğunda **retinoik asit** içerdiği için iddianın RA kolunu da taşıyordu — ders: «farklı hüküm» demeden önce özeti tam oku (T505'teki Bluteau OA daraltmasıyla aynı kategori). Kashiwagi 2004 için «yok» hükmü verilmedi; K12g korundu.
