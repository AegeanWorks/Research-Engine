# Tur 556 — Fruktoz → hipotalamik ER stresi: eksik halka (İddia 2154–2157)

`#ER-stres` `#UPR` `#leptin-direnci` `#4-PBA` `#bosluk`

**Tarih:** 2026-11-21
**K13 ÖN-KAYIT:** [`scratch/k13-t556.md`](../scratch/k13-t556.md) — **arama ÖNCESİ yazıldı** (disiplin korundu).
**Kapsam:** Aktif hedef «hypothalamus, fructose, polyol pathway, leptin etc.» — ER stresi ledger'da karaciğer/kanser ve dolaylı hipotalamik proteomikte var; **fruktoz→hipotalamik UPR→leptin direnci zinciri hiç denetlenmemişti**.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK (4-PBA/TUDCA yalnızca kaynak künyesinde geçer).

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2154–2157 (4) | 0 | 0 — **fruktoz→hipotalamik ER stresi halkası test edilmemiş** | 0 (Ö1/Ö2 boşluk kısmi, Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Fruktoz hipotalamik UPR'yi tetikler | **Doğru (boşluk):** `fructose + hypothalamus + ER stress/IRE1/PERK/CHOP` → **0 hit** | ✅ **Tuttu (boşluk)** |
| **Ö2** | ER stresi leptın direncine aracılık eder | **Kısmen:** ER stresi→leptin direnci literatürü güçlü (36 hit) ama tetikleyiciler **palmitat, maternal obezite, demir, DIO** — **fruktoz yok** | ⚠ **Kısmen** |
| **Ö3** | İnsan kanıtı yok | **Doğru:** insan fruktoz+hipotalamik ER stresi+iştah RKÇ'si çıkmadı | ✅ **Tuttu** |

## §2 — Eksik halka: fruktoz → hipotalamik ER stresi 0 hit

- `TITLE_ABS:fructose AND TITLE_ABS:hypothalamus AND TITLE_ABS:("ER stress" OR IRE1 OR PERK OR CHOP OR "unfolded protein response")` → **0 hit**.
- `TITLE_ABS:fructose AND TITLE_ABS:(ER stress/IRE1/PERK/CHOP) AND TITLE_ABS:(leptin OR obesity OR food intake OR hypothalamus)` → 30 hit ama **karaciğer/böbrek/kanser** odaklı; 37230214 (T550, KHK-C→karaciğer ER stresi) zaten kayıtlı.
- `BODY:"fructose" AND BODY:"hypothalamic ER stress"` → 14 hit ama derleme/inter-organ; birincil fruktoz→hipotalamik UPR çalışması **yok**.

⚠ **«Fruktoz hipotalamik ER stresi üzerinden leptın direnci yapar» hükmü yazılamaz** — zincirin ilk halkası hiç ölçülmemiş (K12f). Bu bir **boşluk kaydı**, olumsuz sonuç değil.

## §3 — Mevcut olan alt zincir: ER stresi ↔ hipotalamik leptın direnci

- **PMID 40436122 (2025):** DIO sıçanlarda **Fufang Zhenzhu TiaoZhi** (ana aktif bileşen **berberin**), 6 hafta → kilo/yağ ↓, hipotalamik ER yapısı iyileşti, **ATF6/eIF2α/GRP78/IRE1α/PERK/XBP1 ↓**, p-IRE1α/sXBP1 baskılandı; leptın direnci belirteçleri **PTP1B/SOCS3 ↓**, LepRb/p-STAT3 ↑; otofaji (Beclin1/Atg7) ↑. ⚠ Tetikleyici **DIO**, fruktoz değil; berberin T544/T547/T553'teki aynı madde (farklı sonlanım, birleştirilmedi — K12g).
- **PMID 31600939 (2019):** **Palmitat** → TLR4/NF-κB → ER stresi → hipotalamik nöron/mikroglia leptın direnci (SOCS3 ↑, STAT3/LepR ↓); *Ecklonia cava* florotanninleri (özellikle PPB) bunu geri çevirdi. ⚠ **Palmitat**, fruktoz değil.
- **PMID 32163401 (2020):** maternal obezite → yenidoğan hipotalamusunda ER stres genleri ↑ + leptin direnci; **TUDCA** metabolik/nörogelişimsel kusurları ve leptın direncini düzeltti. ⚠ Maternal obezite, fruktoz değil.
- **PMID 38460132 (2024):** hipotalamik **AgRP nöronlarında demir yükü** → obezite; deferoksamin/Tfrc delesyonu → insülin/leptin duyarlılığı ↑, oksidatif stres/**ER stresi**/NF-κB/SOCS3 ↓. ⚠ Demir, fruktoz değil; T541 AgRP koluna komşu.

⚠ Ortak desen: **ER stresi→leptin direnci mekanizması gerçek ama tetikleyici hiçbirinde fruktoz değil** — fruktozu bu zincire bağlamak için kanıt yok.

## §4 — Fruktoza en yakın komşu ( ama izole edilmemiş)

**PMID 36063978 (2022):** doğumdan genç erişkinliğe **yüksek-yağ + yüksek-fruktoz diyeti (HFHFD)** sıçan yavruları; hipotalamik **leptin, MDA, BIP, CHOP** düzeyleri ve oksidatif/ER stres belirteçleri değişti; **4-PBA** (ER stresi inhibitörü) 10 günlük müdahale. ⚠ **Karma diyet (yağ+fruktoz)** ve gelişimsel dönem → fruktoz tek başına izole edilmedi; 4-PBA ledger'da başka bağlamlarda zaten var (4 kayıt), burada yeni kompartman.

## §5 — Hüküm ve kalibrasyon

- **Eksik halka netleşti (2154):** fruktoz→hipotalamik ER stresi doğrudan çalışması yok.
- **Alt zincir sağlam ama farklı girdilerle (2155):** ER stresi→leptin direnci palmitat/DIO/maternal obezite/demir modellerinde nedensel (TUDCA/4-PBA/berberin ile geri çevirme); fruktoz bu literatürde tetikleyici olarak yer almıyor.
- **En yakın komşu karma diyet (2156):** HFHFD gelişimsel modelinde hipotalamik BIP/CHOP ölçüldü ama fruktoz izole edilmedi.
- **İnsan köprüsü yok:** insan fruktoz+hipotalamik ER stresi+iştah RKÇ'si çıkmadı (2157); CNS+leptin+iştah üçlüsü borcu (2106/2112/2118) değişmedi.
- **K12e/K12f/K12g:** karaciğer/kanser ER stresi ≠ hipotalamik; farklı tetikleyiciler birleştirilmedi; boşluk ≠ olumsuz sonuç. H03/Z4 korundu.
- Diğer borçlar değişmedi. §A.4: öneri YOK.

## §6 — Ders

Ön-kayıt doğru çalıştı: Ö1 «tetikleniyor olabilir» tahmini **0 hit** ile karşılandı → mekanizma iddiası üretilmedi. Ö2'nin «ER stresi→leptin direnci literatürü güçlü ama fruktoz-a özgü kanıt sınırlı» tahmini birebir doğru çıktı: downstream makinerya var, upstream bağlantı yok. Bu, önceki turlardaki «mekanizma plausibility ≠ klinik sonlanım» dersinin bir başka varyantı: burada eksik olan klinik sonlanım değil, **mekanizmanın kendisinin ilk halkası**.
