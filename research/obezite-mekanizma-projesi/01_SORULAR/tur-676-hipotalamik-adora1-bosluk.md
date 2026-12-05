# Tur 676 — ADORA1 (A1 adenozin reseptörü): fruktoz+hipotalamus kesişimi boş (İddia 2752–2756)

`#ADORA1` `#A1-reseptör` `#adenozin` `#purinergik` `#bosluk` `#kayitli-komsu`

**Tarih:** 2026-11-22
**K13 ÖN-KAYIT:** [`scratch/k13-t676.md`](../scratch/k13-t676.md) — **arama ÖNCESİ yazıldı** (disiplin korundu; T625–T675 dersiyle anahtarlar küçük harfe normalize edildi).
**Kapsam:** Ledger'da `ADORA1`/`A1 reseptör`/`adenosine receptor` **0 atıf** — reseptör katmanı yeni. **`adenozin` 7 atıf ve iddia 1869** (tanisit TSPO-KO→ATP→Cx43→adenozin→AgRP/NPY **A1R**→pERK↓) kayıtlı — A1R bu kayıtta **fonksiyonel olarak yer alıyor** ama ADORA1 bağımsız katman olarak ölçülmedi; üst sinyal tekrar mekanizma üretilmedi (K12g).

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK (adenozin analogları kaynak künyesi).

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2752–2756 (5) | 4 (2752/2753/2755/2756) | 0 — **insan CNS+leptin+iştah üçlüsü açık (T578/T588)** | 0 (Ö1/Ö2 boşluk, Ö3 doğru; A1R kayıtlı sinyalde fonksiyonel ama ölçülmedi) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Hipotalamik ADORA1 | **Boşluk:** başlık **0 hit**; geniş 54 hit nütri-epigenetik/şeker/derleme | ✅ **Tuttu (boşluk)** |
| **Ö2** | ADORA1 manipülasyonu | **Boşluk:** 128 hit (odaklı 306) A1R agonist/antagonist (hipotermi/hibernasyon); fruktoz+hipotalamus+leptin yok | ✅ **Tuttu (boşluk)** |
| **Ö3** | İnsan üçlüsü | **Doğru:** T578/T588 açık | ✅ **Tuttu** |

## §2 — Kanallar ve komşular

- `TITLE_ABS:fructose AND TITLE_ABS:hypothalamus AND TITLE_ABS:("adenosine A1 receptor" OR ADORA1 OR "A1 receptor")` → **0 hit** (başarılı sorgu); geniş 54 hit: çok-doku transkriptom/beyin-bağırsak-karaciğer (41655378), nütri-epigenetik/obezite (41318373), serbest şeker derlemesi (36839247), GPCR hepatosit (33076386) — **fruktoz+hipotalamus+ADORA1 ölçümü yok**.
- Manipülasyon → 128 hit; odaklı `ADORA1 AND hypothalamus AND (leptin OR appetite OR obesity OR glucose OR feeding)` → 306: hipotalamik fonksiyon/metabolik hastalık derlemesi (40452923), **40316705 (zaten kayıtlı)**, PVN-LC VGlut2 devresi (41366139), **42660457 (pankreas ADORA1)** — **fruktoz yüklemeli hipotalamik ADORA1 + leptin/iştah sonlanımı yok**. ⚠ 128/306 hit «çok hit = kanıt var» hatası yapılmadı (K12g).
- **40316705 / iddia 1869** (zaten kayıtlı, D2/E2): tanisit TSPO-KO → hücre içi ATP↑ → **Cx43 hemikanal** salımı → ektonükleotidaz → adenozin → komşu AgRP/NPY nöronlarında **A1R** → pERK↓ → Agrp/Npy↓, anoreksijenik. ✅ **doğru kompartman+iştah, A1R fonksiyonel**. ⚠ **ADORA1 bağımsız ölçülmedi/manipüle edilmedi**, fruktoz/leptin yok; mevcut kayıt korundu, ADORA1 katmanına aktarılmadı (K12g).
- **42660457** (yeni, D2/E2): **pankreas adacıklarında ADORA1 ifadesi↑** → insulin sekresyon kusuru (insan + fare). ✅ ADORA1 ölçüldü. ⚠ **Pankreas/periferik kompartman**, hipotalamus/fruktoz/iştah yok (K12e/K12g).
- **40452923** (yeni, D3/E3 derleme): hipotalamus ve metabolik hastalıklar — glukoz/yağ doğrudan etkileri, obezite/diyabet. ✅ komşu. ⚠ **ADORA1/fruktoz/leptin/iştah ölçülmedi**, derleme tavanı (K12g).
- **41836163** (yeni, D2/E2): enerji içecekleri (kafein/şeker) → sıçanlarda metabolik sendrom, **leptin ölçüldü** — ⚠ **ADORA1 ölçülmedi**, hipotalamus/fruktoz (direkt) yok; kafein kaynak künyesi (§A.4).
- ⚠ Boşluk kayıtları, olumsuz sonuç değil (K12f). ⚠ Cx43/PANX1/adenozin katmanları aktarılmaz (K12g — ayrı katmanlar).

## §3 — Hüküm ve kalibrasyon

- **Ö1/Ö2 boşluk:** fruktoz→hipotalamik ADORA1 ölçümü/manipülasyonu yok; komşular ADORA1'i bağımsız ölçmedi ya da yanlış kompartmanda.
- **Kritik kalibrasyon:** A1R kayıtlı tanisit→AgRP/NPY anoreksijenik sinyalinde **fonksiyonel** — ama bu adenozin/TSPO katmanı, ADORA1 katmanı değil; aktarım yapılmadı (K12g).
- **Ö3 doğru:** insan fruktoz+hipotalamik ADORA1+leptin/iştah üçlüsü yok (T578/T588).
- **K12e/K12f/K12g:** pankreas→hipotalamus YASAK; ifade≠fonksiyon; Cx43/PANX1 ayrı; kayıtlı sinyal tekrar üretilmedi.
- H03/Z4 korundu; diğer borçlar değişmedi. §A.4: öneri YOK.

## §4 — Ders

ADORA1 ledger'a yeni; A1R kayıtlı hipotalamik iştah sinyalinde yer alsa da **fruktozla birlikte ADORA1 ölçen/manipüle eden birincil yok**. Ders: reseptörün bir sinyalde fonksiyonel olması, o reseptör katmanının fruktoz ekseninde kanıtlandığı anlamına gelmez (K12g). Merkezi köprü açık kaldı.
