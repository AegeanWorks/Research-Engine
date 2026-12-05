# Tur 644 — Hipotalamik asetil-KoA karboksilaz (ACC): Ö1 DOĞRU — fruktoz+hipotalamus+ACC aynı çalışmalarda (İddia 2592–2596)

`#ACC` `#ACACA` `#malonil-KoA` `#Ö1-doğru` `#kısmi-köprü` `#iştah`

**Tarih:** 2026-11-22
**K13 ÖN-KAYIT:** [`scratch/k13-t644.md`](../scratch/k13-t644.md) — **arama ÖNCESİ yazıldı** (disiplin korundu; T625–T643 dersiyle anahtarlar küçük harfe normalize edildi).
**Kapsam:** Ledger'da `ACC1`/`ACC2`/`acetyl-CoA carboxylase` **0 atıf** — katman yeni. `malonyl` 3 / `CPT1` 4 atıf var ama ACC ayrı enzim (K12g). **22585831 zaten ledger'da (3 atıf)** — yeni iddia olarak tekrar edilmedi.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK (fruktoz çözeltisi kaynak künyesi).

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2592–2596 (5) | 4 (2593/2594/2595/2596) | **Ö1 POZİTİF: fruktoz+hipotalamus+ACC+iştah aynı çalışmada** | 0 (Ö1 doğru, Ö2 kısmi, Ö3 doğru) |

## §1 — K13 sonucu (Ö1 İKİNCİ KEZ POZİTİF)

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | ZAYIF (%45) | **DOĞRU:** 29366380 (20% fruktoz 8 hafta → hipotalamik **ACC proteini↑**) ve 19265677 (fruktoz→beyin ACC/malonil-KoA→yem↑); başlık 5 hit | ✅ **Tuttu (Ö1 pozitif)** |
| **Ö2** | ZAYIF (%40) | **Kısmi:** ACC/malonil-KoA→iştah mekanizması (19265677), AMPK→ACC fosfo (22585831 zaten kayıtlı); doğrudan ACC manipülasyonu+fruktoz+leptin yok | ✅ **Tuttu (kısmi)** |
| **Ö3** | HAYIR (%80) | **Doğru:** T578/T588 açık; hiçbir çalışma leptin ölçmedi | ✅ **Tuttu** |

## §2 — Kanallar ve birincil kanıt

- `TITLE_ABS:fructose AND TITLE_ABS:hypothalamus AND TITLE_ABS:("acetyl-CoA carboxylase" OR ACACA OR ACACB)` → **5 hit**: **29366380**, **19265677**, **22585831 (zaten kayıtlı)**, 29453986 (SOAT1 KO, 4 atıf), 6142867 (1984 VMH, 4 atıf) — gerçek fruktoz+hipotalamus+ACC ölçümü **var**.
- **29366380** (2019, **yeni**, **D2/E2, Wistar sıçan**): %20 saflaştırılmış fruktoz içme suyu 8 hafta → **hipotalamik ACC proteini↑** (133.93±5.58 vs 100±0), **NFκB↑** (125.5 vs 100), **FAS↓** (85.9 vs 100), **SREBP-1c mRNA↑** (4.08 vs 1.13); **ACC mRNA değişmedi** (protein düzeyi regülasyon); yem alımı↓, glisemi↑ (146 vs 102), trigliserit↑ (192 vs 132). ✅ **maruziyet×kompartman×molekül+iştah sonlanımı aynı çalışmada**. ⚠ **Leptin ölçülmedi**, insan değil; hayvan→insan YASAK (K12e).
- **19265677** (2009, **yeni**, mekanistik derleme/sentez): beyinde malonil-KoA enerji dengesini izler; glukoz→AMPK↓→**ACC aktivitesi↑→malonil-KoA↑→yem alımı↓**; **fruktoz glikolizin hız kısıtlayıcı basamağını atlayıp hızlı ATP ürettiği için bu yolu tersine çevirir → yem alımı↑**. ✅ ACC/malonil-KoA basamağı doğrudan iştah mekanizması. ⚠ Derleme düzeyi (D3/E3), leptin ölçülmedi; «fruktoz→yem↑» genel mekanizma iddiası, bu audit'deki spesifik hipotalamik ölçüm değil (K12f).
- **22585831** (**zaten ledger'da 3 atıf**, D2/E2): ip/icv fruktoz → hipotalamik **AMPK + ACC fosforilasyonu↑** → hepatik PEPCK/glukoneogenez↑, kortikosteron aracılı; AMPK inhibisyonu (compound C / siRNA) hipotalamik etkiyi baskılıyor; LH/PVN/ARC. ✅ doğru kompartman. ⚠ **Zaten kayıtlı — yeni mekanizma iddiası üretilmedi**; iştah/leptin sonlanımı yok.
- ⚠ K12e/K12f/K12g: hayvan→insan YASAK; derleme≠birincil; malonil-KoA/CPT1/SCD1/FASN aktarılmaz; 22585831 tekrar edilmedi.

## §3 — Hüküm ve kalibrasyon

- **Ö1 POZİTİF:** fruktoz maruziyeti + hipotalamik ACC ölçümü **birincilde** var (29366380) — T637 LXR'den sonra ikinci kısmi köprü.
- **Ö2 kısmi:** ACC→malonil-KoA→iştah mekanizması literatürde (19265677), fruktoz+ACC fosforilasyonu zaten kayıtlı (22585831); **doğrudan ACC manipülasyonu + fruktoz + leptin** üçlüsü yok.
- **Ö3 doğru:** insan fruktoz+hipotalamik ACC+leptin/iştah üçlüsü yok (T578/T588).
- H03/Z4 korundu; diğer borçlar değişmedi. §A.4: öneri YOK.

## §4 — Ders

ACC katmanı ledger'da yoktu ama literatürde **fruktoz+hipotalamus+ACC+iştah aynı çalışmada** ölçülmüş (29366380), hatta AMPK→ACC→glukoneogenez zinciri de zaten kayıtlı (22585831). Önceki turların «boşluk» beklentisi burada **gerçek bir birincille karşılandı**. Yine de **leptin ölçülmedi** ve insan veri yok — kısmi köprü, merkezi üçlü açık. Zaten kayıtlı 22585831 yeni iddia olarak tekrar edilmedi (K12g).
