# Tur 596 — Hipotalamik pentoz fosfat yolağı (G6PD/NADPH): fruktoz kesişimi boş (İddia 2352–2356)

`#G6PD` `#PPP` `#NADPH` `#poliol-redoks-karsiligi` `#bosluk` `#kompartman-disi`

**Tarih:** 2026-11-22
**K13 ÖN-KAYIT:** [`scratch/k13-t596.md`](../scratch/k13-t596.md) — **arama ÖNCESİ yazıldı** (disiplin korundu).
**Kapsam:** Poliol yolağı ilk enzimi (aldose redüktaz) **NADPH tüketir**; PPP (G6PD/6PGD) **NADPH üretir** — doğal redoks karşılığı. Ledger'da `pentoz`/`pentose`/`g6pd`/`6-fosfoglukonat` **0 atıf** — katman hiç aranmadı.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK (bitki ekstresi/inhibitör yalnızca kaynak künyesinde geçer).

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2352–2356 (5) | 4 (2352/2353/2354/2356) | 0 — **insan CNS+leptin+iştah üçlüsü açık (T578/T588)** | 0 (Ö1/Ö2 boşluk, Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Hipotalamik PPP/G6PD | **Boşluk:** başlık **2 hit** ikisi de alakasız/ledger'da; geniş 970 hit derleme/metabolomik | ✅ **Tuttu (boşluk)** |
| **Ö2** | G6PD manipülasyonu | **Boşluk:** sorgu HTTP 500 → kısa sözdizimiyle yeniden denendi; karaciğer/gastrik kanser kompartmanları, hipotalamus yok | ✅ **Tuttu (boşluk)** |
| **Ö3** | İnsan üçlüsü | **Doğru:** T578/T588 açık | ✅ **Tuttu** |

## §2 — Kanallar ve komşular

- `TITLE_ABS:fructose AND TITLE_ABS:hypothalamus AND TITLE_ABS:(G6PD OR "pentose phosphate" OR NADPH)` → **2 hit**: **20200810** (diyabetik testis NADPH oksidaz, stronsiyum — **zaten ledger'da**, hipotalamus/PPP yok) ve **6142867** (1984, ventromedial hipotalamik lezyon → **karaciğer** glikolitik/glukoneojenik enzimler — **zaten ledger'da**, PPP/G6PD/fruktoz maruziyeti yok).
- `fructose AND (G6PD OR "pentose phosphate") AND (...)` → **HTTP 500** — **veri yokluğu sayılmadı**; kısa sözdizimi (`fructose G6PD hypothalamus` 130, `fructose pentose phosphate brain` 4660, `TITLE:G6PD AND ABSTRACT:fructose` 3) ile geçerli kanallar alındı: **29069580** nikotinamid → sıçan **karaciğer** steatozu/G6PD, **38184549** gastric kanser G6PD/PFKFB3 — **hipotalamus yok**.
- Komşular:
  - **41828608** (2026, yeni): obez sıçanda plazma+beyin metabolomik — **PPP modülasyonu** (Melissa officinalis, HFHSD); **beyin geneli**, hipotalamus-spesifik değil, G6PD ölçülmedi, leptin/iştah yok. D2/E2.
  - **42658300** (2026, yeni): kültüre primer sıçan **astrositleri** fruktoz tüketiyor (Km 2.8 ± 0.9 mM), ATP'yi korumada glukozla benzer — **hipotalamus yok, PPP/G6PD ölçülmedi**, D2/E2 in vitro.
- ⚠ **Boşluk kayıtları**, olumsuz sonuç değil (K12f); ⚠ **poliol (NADPH-tüketici) ile PPP (NADPH-üretici) bulguları birleştirilip redoks zinciri kurulmadı** (K12g); karaciğer/astrosit→hipotalamus YASAK (K12e).

## §3 — Hüküm ve kalibrasyon

- **Ö1/Ö2 boşluk:** fruktoz→hipotalamik PPP/G6PD birincil ölçümü yok; en yakın kanıtlar beyin geneli metabolomik ve kültür astrosit fruktoz tüketimi.
- **Ö3 doğru:** T578 iki kaynakla, T588 CT.gov derin taramayla açık; PPP katmanı eklenince de açık.
- **K12e/K12f/K12g:** hayvan/in vitro→insan YASAK; ifade≠fonksiyon; 500/503≠0-hit; derleme≠birincil.
- H03/Z4 korundu; diğer borçlar değişmedi. §A.4: öneri YOK.

## §4 — Ders

Bu tur, mekanistik olarak en «yakın» görünen katmanlardan biriydi: poliol yolağı NADPH tüketir, PPP NADPH üretir — **biyokimyasal komşuluk, literatürde ölçüm komşuluğu anlamına gelmiyor**. T583 BHB/HCAR2, T590 TRPM5, T591 GLUT8, T592 ChREBP'ten sonra aynı desenin bir örneği daha. Ayrıca HTTP 500 yanıtı, T586'dan beri uygulanan kural gereği **veri yokluğu sayılmadı**; kısa sözdizimiyle kanal doğrulandı. Mekanizma iddiası üretilmedi; merkezi köprü açık kaldı.
