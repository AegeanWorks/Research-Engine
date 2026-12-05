# Tur 548 — Pürin/ürik asit aracılı hipotalamik leptın direnci, XO inhibitörleri ve CT.gov kayıt taraması (İddia 2114–2118)

`#ürik-asit` `#pürin-degradasyonu` `#allopurinol` `#CT.gov` `#K12e`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t548.md`](../scratch/k13-t548.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** Aktif hedef «hypothalamus, fructose, polyol pathway, leptin etc.» — ledger'da ürik asit yalnızca popülasyon/seküler (20/21/29/100) ve H03 beyin yanıtı (1094) bağlamında; **fruktoz→ATP/pürin→ürik asit→hipotalamus/leptin aracılığı ve XO inhibitörleri hiç denetlenmemişti**. Ayrıca CT.gov'da CNS-fruktoz+leptin+iştah üçlüsü ilk kez taranıyor.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2114–2118 (5) | 0 | 0 — **CT.gov'da da CNS/leptin/iştah üçlüsü 0 kayıt** | 0 (Ö1/Ö2/Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Ürik asit aracılı hipotalamik leptin direnci | **Doğru:** PMID **34552272** — MSG → AMP deaminaz 2/pürin degradasyonu → **hipotalamik inflamasyon + santral leptın direnci** → obezite; **allopurinol** ile blokaj | ✅ **Tuttu** |
| **Ö2** | XO inhibitörleri fruktoz obezitesini geri çevirir | **Doğru (kemirici):** PMID **31683330** — allopurinol/benzbromaron fruktoz kaynaklı obezite-hipertansiyonu **önledi/iyileştirdi** | ✅ **Tuttu** |
| **Ö3** | CT.gov'da üçlü kayıt yok | **Doğru:** `fructose AND (leptin OR CSF OR hypothalamus OR appetite)` → **0 çalışma**; leptin+obezite → 20 çalışma ama fruktoz/CNS yok | ✅ **Tuttu** |

## §2 — Pürin degradasyonu → hipotalamik inflamasyon + santral leptın direnci (PMID 34552272, 2021)

*«Umami-induced obesity and metabolic syndrome is mediated by nucleotide degradation and uric acid generation.»*

- **MSG (monosodyum glutamat)** erkek farelerde **AMP deaminaz 2** ve pürin degradasyonu yoluyla **obezite, hipotalamik inflamasyon ve santral leptın direnci** indükledi.
- AMP deaminaz 2'nin hepatosit + nöronlarda delesyonu MSG metabolik sendromundan **korudu**; inosin monofosfat takviyesi bu korumayı aştı — **allopurinol ile bloke edildi** (→ ürik asit aracılı).
- Yazarların açık çerçevesi: *«umami foods … engaging the **same purine nucleotide degradation pathway that is also activated by fructose and salt consumption**»* — tatlı/tuzlu/umami üç tadın aynı mekanizmayla obeziteye yolu.

⚠ **Kritik model ayrımı:** deneysel ajan **MSG/umami**, fruktoz **değil**; fruktoz bağlantısı **yazarların mekanizma aktarımı** (paylaşılan pürin yolu). Bu, «fruktoz → ürik asit → hipotalamik leptın direnci» hükmünü **doğrudan fruktoz müdahalesiyle** kanıtlamaz — T543 Lanaspa 2018 (tuz→hipotalamik AR/KHK→fruktoz→leptın direnci) ile **tamamlayıcı** ama ayrı kayıt (K12g).

## §3 — Fruktoz + ürat düşürücü tedavi (kemirici)

- **PMID 31683330 (2021):** yüksek-fruktoz diyetiyle obezite-hipertansiyon rat modeli; **allopurinol** ve **benzbromaron** (ürikozürik) serum ürik asidini düşürdü; **adipoz RAS aşırı aktivasyonu, adipoz inflamasyon ve obezite-hipertansiyon gelişimi önlendi**; 6 haftalık tedavi mevcut obezite-hipertansiyonu **iyileştirdi**. ⚠ Kemirici; sonlanım adipoz RAS/inflamasyon kan basıncı — **iştah/hipotalamik leptın ölçülmedi**.
- **PMID 34869524 (2021):** 9 hafta %10 fruktoz diyeti, erişkin dişi ve erkek sıçan; plazma **ürik asit ↑**, PPARγ ↑, küçük adiposit populasyonu, **adipoz insülin direnci** (PTP1B ↑, IRS1 inhibitör fosforilasyon ↑, Akt ↓) — **obezite gelişmeden**; yalnızca **dişilerde**. ⚠ Cinsiyete özgü, hipotalamus yok.

## §4 — ATP/pürin tüketimi mekanizması ve insan akut osmolalite kolu

- **PMID 42675041 (2026):** fruktoz+glukoz birlikte → **F1P birikimi + ATP tüketimi** → pürin/pirimidin havuzlarının tükenmesi → **PERK-eIF2S1-ATF4-CHOP** entegre stres yanıtı → mitokondriyal disfonksiyon. ⚠ **Berrak hücreli renal hücre karsinomu** hücreleri — mekanizma plausibility, obezite/iştah değil.
- **PMID 38750219 (2024):** **44 sağlıklı insan**, tuzlu çorba veya %100 elma suyu (fruktoz) → serum ozmolalitesi **~4 mOsm/L** artış (75 dk zirve); serum ürik asit, kortizol, FGF21, aldosteron, PRA ölçüldü. ⚠ **Akut**, obezite/leptin/iştah sonlanımı yok — VA osmolalite koluna komşu (46/65/67-69).

## §5 — CT.gov kayıt taraması (ilk kez)

CT.gov API v2, 2026-11-21:
- `AREA[InterventionName]fructose AND AREA[OutcomeMeasureTitle](leptin OR appetite OR hypothalamus)` → **0 çalışma**.
- `AREA[OutcomeMeasureTitle](leptin) AND AREA[ConditionSearch]obesity` → **20 çalışma** (bariatrik cerrahi, naltrekson/bupropion, metformin vb.) — **hiçbiri fruktoz müdahalesi veya CNS/fruktoz sonlanımı değil**.

⚠ Kayıt düzeyinde de **insan CNS-fruktoz+leptin+iştah üçlüsü boşluğu** doğrulandı (2106/2112 ile uyumlu). 0-hit kanal doğrulaması yapıldı.

## §6 — Hüküm ve kalibrasyon

- **Mekanizma kemiricide güçlü:** pürin degradasyonu/ürik asit → hipotalamik inflamasyon + santral leptın direnci (34552272, MSG modeli + yazar aktarımı), fruktoz obezitesinin ürat düşürücüyle geri çevirmesi (31683330), obezitesiz adipoz etki (34869524), ATP/pürin tüketimi → ER stresi (42675041).
- **İnsan kolu hâlâ akut/dolaylı:** 44 kişide osmolalite+ürik asit+stres hormonları (38750219); **leptin/iştah/kilo veya CNS fruktoz ölçen insan müdahalesi yok**, CT.gov'da 0 kayıt.
- **Popülasyon nötrlüğü korunur:** serum ürik asit sabit BMI'de düz (20/29) → mekanizma plausibility ile popülasyon seküler sinyali **ayrı sınıflar**; biri diğerini geçersiz kılmaz ama «ürik asit obezite salgınını açıklar» hükmü de yazılamaz.
- **K12e/K12g:** MSG→fruktoz aktarımı yazar mekanizması olarak kaydedildi, deneysel kanıt gibi değil; sıçan ürat düşürücü sonucu insan önerisi değil. §A.4: ajan/doz önerisi YOK.
- Diğer borçlar (VA-44, LEPTOB, 740, T495, SINTER, VA-159) değişmedi.

## §7 — Ders

«Aynı mekanizma» iddiası (paylaşılan pürin yolu) ile «aynı ajanın nedensel etkisi» ayrıdır: MSG modelinde allopurinol blokajı gerçek ama fruktoz bu çalışmada test edilmedi; fruktoz→obezite ayrı bir çalışmada (31683330) ürat düşürücüyle geri çevrildi — iki kanıt birbirini **destekler** ama **öğütmez** (K12g). Kayıt taraması, literatür 0-hitini bağımsız bir kaynakla (CT.gov) doğruladı.
