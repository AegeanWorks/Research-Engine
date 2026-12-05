# Tur 578 — Merkezi borç bağımsız doğrulandı: CNS/BOS fruktoz + leptın/iştah/kilo AYNI çalışmada YOK (İddia 2262–2266)

`#merkezi-borç` `#üçlü` `#CT.gov` `#kanal-doğrulaması` `#null`

**Tarih:** 2026-11-22
**K13 ÖN-KAYIT:** [`scratch/k13-t578.md`](../scratch/k13-t578.md) — **arama ÖNCESİ yazıldı** (disiplin korundu).
**Kapsam:** Reviewer yönergesi — CNS/CSF fruktozu leptın, iştah veya kilo ile **aynı insan öznelerinde** ölçen birincil çalışma var mı? T577 borcu daraltmış ama kapatmamıştı (2260/2261).

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2262–2266 (5) | 0 | 0 — **üçlü hâlâ açık; bağımsız kaynaklarla doğrulandı** | 0 (Ö1/Ö2/Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | CNS/BOS fruktoz + leptın aynı çalışma | **Doğru:** 5 sorguda leptın + fruktoz + BOS/MRS birlikte ölçen **birincil insan çalışması yok** | ✅ **Tuttu** |
| **Ö2** | + iştah/kilo | **Doğru:** iştah (28216550) ve BOS fruktoz (26035307) ayrı çalışmalar | ✅ **Tuttu** |
| **Ö3** | CT.gov kaydı | **Doğru:** doğrudan sorgular **0**; geniş sorgu 4 kayıt, hiçbiri üçlüyü ölçmüyor | ✅ **Tuttu** |

## §2 — Europe PMC: birincil üçlü çalışma yok

Beş odaklı sorgu çalıştırıldı:
- `fructose AND "cerebrospinal fluid" AND leptin` → 456 hit — **tamamı derleme veya farklı konu** (bariyer sinyali 41254897, adipokine cross-talk 42564630, mikroglia fruktoz 42519336, leptin terapisi 41104579 vb.).
- `fructose AND "brain fructose" AND (leptin OR appetite OR weight)` → 39 hit — derleme + T575 gut-brain (42269609), T541/Alzheimer modelleri; **birincil insan üçlüsü yok**.
- `fructose AND "1H-MRS" AND (leptin OR appetite OR body weight)` → 207 hit — MASLD/SGLT2/GLP-1/semaglutide çalışmaları; **CNS fruktoz + leptın/iştah birlikte yok**.
- `"cerebrospinal fluid" AND fructose AND (appetite OR food intake OR body weight) AND human` → 1001 hit — derleme/gut-brain/infarktas; **T577 BOS kromatografisi (26035307) ile iştah aynı çalışmada değil**.
- `fructose AND MRS AND brain AND (leptin OR appetite)` → 552 hit — derleme/beslenme/MASLD; **yok**.

**Kanal doğrulaması:** 456/39/207/1001/552 hit olmasına karşın hiçbiri aranan sonlanım kombinasyonunu taşımıyor — **literatür bolluğu ≠ ilgili birincil kanıt** (K12g). En yakın görünen kayıt **41104579 (2026)** doğrulandı: **diet-induced obez farelerde** leptin tedavisi + kilo, **insan değil, CNS fruktoz ölçümü yok** → hariç.

## §3 — CT.gov: bağımsız kayıt taraması

- `AREA[InterventionName]fructose AND AREA[OutcomeMeasureTitle](leptin OR appetite OR weight)` → **0 kayıt**.
- `fructose AND cerebrospinal fluid AND leptin` → **0 kayıt**.
- `fructose AND brain AND (leptin OR appetite) AND insulin` → **4 kayıt**, hepsi hariç:
  - NCT04674033 — gebelik diyeti + **bebek boy/kilo** (infant growth), CNS fruktoz yok.
  - NCT07476989 — karbonhidrat + **karaciğer glikojeni**, CNS/iştah yok.
  - NCT04434027 — **anne sütü şekeri + bebek büyümesi**, CNS fruktoz yok.
  - NCT01808846 — obez gençlerde **glukoz yutma sonrası serebral kan akışı** (1045 hattı), leptın/CNS fruktoz ölçümü yok.

⚠ CT.gov sonuçları Europe PMC'i **bağımsız olarak** doğruluyor: kayıtlı bir insan fruktoz müdahalesinde CNS fruktoz + leptın/iştah/kilo birlikte yok (K12g).

## §4 — Hüküm ve kalibrasyon

- **Ö1/Ö2/Ö3 doğru:** merkezi borç **iki bağımsız kaynakla** (Europe PMC + CT.gov) doğrulandı — CNS/BOS fruktoz ölçümü var (2257/2258), leptın ve iştah ölçümleri var (2253/2254), ama **aynı öznelerde/protokolde birlikte yok**.
- **T577 güncellemesi korundu:** 2106/2112/2118 dili «ölçüm var, üçlü test edilmemiş» — bu tur bu ifadenin doğruluğunu pekiştirdi.
- **Ayrı çalışmaların birleştirilmesi YASAK** (K12g): BOS fruktoz (26035307) + iştah VAS (28216550) + GLP-1/leptın (30938760) ayrı protokoller → tek bir «insanda fruktoz CNS üzerinden iştahı değiştirir» hükmü çıkmaz.
- **H03/Z4** negatif popülasyon hükmü korundu; §A.4 öneri YOK. Diğer borçlar değişmedi.

## §5 — Ders

Bu tur bir **yokluk kanıtının nasıl güçlendirileceğini** gösterdi: tek bir 0-hit sorgu yerine beş farklı Europe PMC sorgusu + üç CT.gov sorgusu, her biri kanal doğrulamasıyla; en yakın aday (41104579) açılıp fare olduğu için hariç tutuldu; CT.gov'un 4 geniş hit'i tek tek incelenip sonlanım uyuşmazlığı nedeniyle dışlandı. Sonuç: merkezi borç kapanmadı ama **artık iki bağımsız kayıt kaynağıyla belgelenmiş durumda** — bu, gelecek bir çalışmanın tam olarak ne ölçmesi gerektiğini netleştiriyor.
