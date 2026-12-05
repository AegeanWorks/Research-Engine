# VA150 — Son çelişki düğümü (fruktoz) ve yeni ölçüm geçerliliği; matris v86

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; çelişki kuralı artık kapsamını tüketti.

## 1. Son düğüm

`mek:fruktoz` (4 pozitif + 4 absans tipi, 24 kenar) denetlendi. Absans kenarlarının dökümü:

| Kategori | Sayı | Anlamı |
|---|---|---|
| Katman boşluk kaydı | 7 | AKR1B10/DGAT/FOXA2/GLS/TFE3/TMAO/seipin — fruktoz yokluğu değil, kanal boşluğu |
| `PARTIAL_MEASUREMENT` | 6 | Dolaylı şeker maruziyeti, doğrudan fruktoz kolu değil |
| `REGISTERED_NO_RESULTS` | 5 | Kayıt–dergi yeri artefaktı (VA145) |
| İddia boşluğu + `NEAR_MISS` | 3 | Kaynağa özgü absanslar |

**24 kenarın tamamı korundu.** Düğüm düzeyinde "fruktoz ölçülmedi" iddiası yanlış; her kenar farklı bir kaydın kapsamını anlatıyor.

## 2. Yeni geçerlilik koşulu

**PMID 42092443** — karbon izotop oranı (δ¹³C) yöntemi, eklenmiş şeker alımı biyomarkeri olarak önerilmesine rağmen **özgül değil**: toplam C4 karbonunu ölçüyor, mısır besili et ve mısır ürünlerini şekerle karıştırıyor; karıştırıcıları düzeltmek için self-report kullanmak yöntemin nesnellik iddiasını zayıflatıyor.

Yani "fruktoz alımı ölçüldü" ifadesi bile yönteme bağlı. Bu, serinin **yedinci gizli geçerlilik koşulu** (ROI, zaman penceresi, alt-örneklem, sinyal kaynağı, bariyer, numune işleme + **biyomarker özgüllüğü**).

**PMID 43016920** ayrıca bir "dual-input/dual-timescale" çerçeve sunuyor: *diyet alımı* ile *etkin hepatik maruziyet* ve *akut yanıt* ile *kronik sonuç* ayrımı — aralarındaki bağlantıların bir kısmı **doğrulanmamış** olarak açıkça işaretlenmiş. Bu, gap-record'un tam da göstermek istediği ayrımın literatürdeki karşılığı.

## 3. İki keşif kuralının sonu

- **Düşük-derece kuralı** VA143'te durdu (min derece 5).
- **Çelişki-çifti kuralı** bu turla birlikte tüm bayraklı düğümleri işledi: VA144 MRS, VA145 CBF, VA146 POMC, VA147 iştah, VA148 hipotalamus, VA149 leptin, VA150 fruktoz.

Yedi uygulamanın bilançosu: 2 gerçek yorum hatası düzeltildi, 4 yanlış pozitif teşhis edildi, 1 meşru kısmi ölçüm korundu. **Hiçbiri fenomenin yokluğuyla ilgili değildi; hepsi kaynak kaydının kapsamıyla ilgiliydi.** Yeni bir kural gerekirse aday: "en yüksek dereceli düğümün en zayıf/zaman-bağımlı kenarı" veya "doğrulanmamış relational çiftler".

## 4. Graf ve matris v86

| Ölçü | VA149 | VA150 |
|---|---|---|
| Kenar | 801 | **809** (+8) |
| Düğüm | 407 | **411** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 38378.7 > iştah 16678.9 > leptin 15893.6 > hipotalamus 15778.7 > POMC-AgRP 11239.4 > iddia2263 7087.2.

## 5. Dürüst kısıt

- Dört yeni kaydın üçü derleme; biri yöntem kritiği.
- §A.4 korundu; ledger'a yazılmadı.

## 6. VA44 → VA150 zinciri

VA44–VA149 → **VA150: son çelişki düğümü işlendi, 24 absans kenarı korundu; δ¹³C biyomarker özgüllüğü yeni geçerlilik koşulu olarak eklendi; 809 kenar/411 düğüm; matris v86**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va150_fruktoz_son.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
