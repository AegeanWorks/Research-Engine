# Tur 546 — Poliol yolunun eksik ikinci basamağı (SORD) + CNS fruktoz taşıyıcısı (GLUT5/SLC2A5) (İddia 2103–2107)

`#sorbitol-dehidrogenaz` `#SLC2A5` `#GLUT5` `#CNS-fruktoz` `#K12e`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t546.md`](../scratch/k13-t546.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** Aktif hedef «hypothalamus, fructose, polyol pathway, leptin etc.» — T541-545 AR ve KHK kollarını denetledi; **eksik basamaklar**: poliol yolunun 2. enzimi **SORD/SDH** (ledger'da 0) ve CNS fruktoz taşıyıcısı **SLC2A5/GLUT5** (0/1).

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK — madde adları yalnızca kaynak künyesinde geçer.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2103–2107 (5) | 0 | 0 — **insan CNS-fruktoz/leptin/iştah köprüsü açık** | 1 (Ö1 kısmen: SORD CNS'de var ama hipotalamik leptin verisi yok) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | SORD hipotalamik fruktoz/leptinde rol | **Kısmen:** SORD geni **rat neokorteksinde ifade ediliyor** (25708447); SORD CNS hastalıklarında gerçek hedef (37014713 nöropati, 40973819 CRC) — ama **hipotalamik SORD→leptin/obezite çalışması yok** | ⚠ **Kısmen** |
| **Ö2** | CNS GLUT5 var, iştah bağlantısı sınırlı | **Doğru:** rat neokorteks/nerve terminalinde fruktoz alımı + oksidatif metabolizma (25708447); mikroglial Slc2a5 inme (41205649), PCNSL SLC2A5 (42360090) — **hiçbiri iştah/leptin/kilo ölçmedi** | ✅ **Tuttu** |
| **Ö3** | İnsan CNS fruktoz + leptin + iştah aynı çalışmada yok | **Doğru:** `fructose AND cerebrospinal fluid AND leptin` → **0 hit** | ✅ **Tuttu** |

## §2 — Rat CNS'sinde fruktoz işlenmesi: KHK zayıf, GLUT5 sınırlayıcı, AR+SORD var (PMID 25708447, 2015)

*«Uptake and metabolism of fructose by rat neocortical cells in vivo and by isolated nerve terminals in vitro.»*

- Rat neokorteksine **[(14)C]fruktoz** enjeksiyonu → **[(14)C]labeled alanin, glutamat, aspartat, GABA, glutamin** oluşumu (oksidatif metabolizma).
- İzole neokortikal **sinir uçlarında** (nerve terminals) [(14)C]fruktoz → glutamat/GABA/aspartat → **fruktozun sinir uçlarına alımı ve oksidatif metabolizması**.
- **Heksokinaz 1** yüksek ifade (fruktozu glikolize sokuyor); **KHK (ketohexokinase) zayıf ifade**.
- **Glut5 ifadesi, nöronal glukoz taşıyıcısı Glut3'ün yalnızca %4'ü** → plazma zarı boyunca taşıma, hücre dışı fruktozun uzaklaştırılmasında **sınırlayıcı faktör**.
- **Aldose redüktaz ve sorbitol dehidrogenaz genleri rat neokorteksinde ifade ediliyor** → poliol yolu beynin kendisinde mevcut.

⚠ **Kritik nüans (T541'e karşı denge):** beyin fruktoz işlenmesi **KHK baskın değil** — KHK zayıf, GLUT5 düşük kapasite, AR/SORD mevcut. Bu, «santral KHK→fruktoz→obezite» anlatısını basitleştiren bir bulgu değil, **karmaşıklaştıran** bir bulgudur. ⚠ Sıçan; iştah/leptin/kilo sonlanımı **yok**.

## §3 — CNS fruktoz metabolizması hastalık bağlamında gerçek ama iştah bağlamında yok

- **PMID 41205649 (2026):** mikroglial **Slc2a5 (Glut5)** silinmesi **akut iskemik inme** hasarını azalttı; PKM2 aracılı nöroprotektif mikroglia farklılaşması. ⚠ Sonlanım **inme hasarı**, iştah değil.
- **PMID 42360090 (2026):** primer CNS lenfomasında (PCNSL) düşük CSF glukozu → **SLC2A5-aracılı fruktoz metabolizması** artışı; inhibisyonu tümör büyümesini baskıladı. ⚠ Sonlanım **tümör**, iştah değil.
- **Preprint PPR1349521 (2026):** «Dietary fructose promotes anxiety through impairment of microglia physiology» — ⚠ **preprint** (D3/E3 tavanı) ve sonlanım **anksiyete**, iştah/obezite değil; T541 mikroglia koluna komşu ama davranış farklı.

## §4 — SORD: poliol yolunun eksik ikinci basamağı

Poliol yolu: **glukoz --(AR)--> sorbitol --(SORD/SDH)--> fruktoz**. T541-545 yalnızca AR ve KHK'ya baktı; **SORD hiç denetlenmemişti**.

- **PMID 37014713 (2023):** **SORD eksikliği** en sık autosomal resesif hereditary nöropati; SORD kaybı → sorbitol birikimi → dejeneratif nöropati. *Drosophila* modelinde beyinde sinaptik dejenerasyon, ATP ↓, ROS ↑; CNS-penetran AR inhibitörü **AT-007 (govorestat)** sorbitol'ü düşürüp sinaptik dejenerasyonu iyileştirdi. ⚠ Sonlanım **nöropati**, obezite değil; AR inhibitörü yukarı basamağı hedefliyor.
- **PMID 40973819 (2025):** şekerli içeceklerdeki glukoz+fruktoz, **SORD'un ters reaksiyonu**yla NAD⁺/NADH oranını değiştirip kolorektal kanser metastazını artırdı. ⚠ Sonlanım **kanser**, obezite değil.

⚠ **SORD'un obezite/leptin/hipotalamus literatürü bu aramada çıkmadı** → Ö1 yalnızca kısmen doğru: SORD CNS'de var ve ilaç hedefi, ama **hipotalamik SORD→iştah/leptin kanıtı yok**.

## §5 — Hüküm ve kalıcı borç

- **Ö3 kesinleşti:** insan BOS/CNS fruktoz + leptin + iştah **aynı çalışmada hiç ölçülmedi** (`fructose AND CSF AND leptin` → 0). Bu, T541-545 boyunca tekrar tekrar doğrulanan **somut borç**.
- **CNS fruktoz metabolizması gerçek ama yanlıq kompartman/yolanımda:** sinir uçları (25708447), mikroglia/inme (41205649), tümör (42360090) — **hiçbiri ARC/POMC/AgRP iştah devresine veya leptine bağlanmadı**.
- **SORD eklendi ama obezite kolu yok:** poliol yolunun 2. basamağı artık kayıtlı (2105); nöropati/kanser kaynaklı, D2/E2 + D3/E3 tavanı.
- **T541 anlatısı dengelendi:** beyinde KHK zayıf, GLUT5 %4, transport sınırlayıcı (2103) → «santral KHK inhibitörü obezite tedavisi» varsayımı mekanistik olarak da zayıf; T542'de zaten kilo null bulunmuştu.
- Diğer borçlar (VA-44, LEPTOB, 740, T495, SINTER, VA-159) değişmedi.

## §6 — Ne değişti / kalibrasyon

- **İddia 2103–2107** eklendi; türetilmiş dosyalar yenilendi.
- Ders: bir yolağın **varlığını** göstermek (AR/SORD neokortekte, GLUT5 mikroglialarda) ile o yolağın **davranış/obezite sonlanımını** göstermek ayrıdır. Beyin fruktoz işlenmesi belgelenmiş ama **düşük kapasiteli ve hastalık bağlamlı**; KHK baskın değil. K13 Ö1 «SORD var ama seyrek» tahmini doğru çıktı, Ö3 «insan köprüsü yok» yine tuttu. K12e/K12f aktarımı yapılmadı.
