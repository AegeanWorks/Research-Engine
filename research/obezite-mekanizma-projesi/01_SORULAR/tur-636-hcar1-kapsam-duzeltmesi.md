# Tur 636 — HCAR1/GPR81: ön-kayıt kapsam hatası ve düzeltmesi (İddia 2552–2556)

`#HCAR1` `#GPR81` `#kapsam-duzeltmesi` `#iddia-1872` `#oz-duzeltme` `#tarama-hatasi`

**Tarih:** 2026-11-22
**K13 ÖN-KAYIT:** [`scratch/k13-t636.md`](../scratch/k13-t636.md) — **arama ÖNCESİ yazıldı** (disiplin korundu).
**Kapsam:** Ön-kayıtta `GPR81`/`HCAR1` 0 atıf yazılmıştı. **Arama sonrası kontrol bunun yanlış olduğunu gösterdi:** ledger'da `HCAR1` **22 atıf** (iddia 1872, 1906, 2182 vb.); `GPR81` gerçekten 0 ama **HCAR1 = aynı reseptör** (GPR81, HCAR1'in eski adı). Hata kaynağı: tarama betiği ledger'ı küçük harfe çevirip **`HCAR1` (büyük harf) anahtarıyla** aradı → yanlış 0.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2552–2556 (5) | 4 (2552/2553/2554/2556) | 0 — **insan CNS+leptin+iştah üçlüsü açık (T578/T588)** | **1 (ön-kayıt kapsam hatası: mevzu zaten iddia 1872/1906/2182'da)** |

## §1 — K13 sonucu ve öz-düzeltme

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Hipotalamik HCAR1 yeni katman | **YANLIŞ:** başlık 2 hit (ikisi de zaten kayıtlı); HCAR1 ledger'da 22 atıf | ❌ **Ön-kayıt kapsamı yanlış** |
| **Ö2** | HCAR1 manipülasyonu yeni | **YANLIŞ:** 41945430 (11 atıf) zaten kayıtlı — tanycit laktat→astrosit HCAR1→POMC | ❌ **Ön-kayıt kapsamı yanlış** |
| **Ö3** | İnsan üçlüsü | **Doğru:** T578/T588 açık | ✅ **Tuttu** |

> **Öz-düzeltme (T624/T595/T612 serisi):** Ön-kayıt «GPR81/HCAR1 0 atıf» dedi ama bu **küçük/büyük harf tarama hatası**ydı; HCAR1 (=GPR81) zaten ayrıntılı kayıtlı. Kart değiştirilmedi; **yeni mekanizma iddiası üretilmedi**, yinelenen iddia engellendi.

## §2 — Kanallar ve kanıtlar

- `TITLE_ABS:fructose AND TITLE_ABS:hypothalamus AND TITLE_ABS:(GPR81 OR HCAR1 OR "lactate receptor")` → **2 hit**: **33063454** (2020, DHA nutrigenomik, **iddia 2182'de kayıtlı**) ve PPR208658 (aynı çalışmanın preprint'i). Geniş 36 hit laktat derlemeleri.
- `HCAR1 AND hypothalamus AND ...` → 77 hit; **41945430** (2026) — tanycit laktat→astrosit HCAR1→glutamat/Cx hemikanal→POMC uyarılabilirliği — **iddia 1872'de kayıtlı**, ayrıca iddia 1906'da MCT2+HCAR1 çift yolu olarak geçiyor.
- **41945430** (2026, D2/E2): HCAR1 hipotalamik astrositlerde yüksek, NPY nöronlarının bir alt kümesinde; L-laktat → astrosit Ca²⁺↑/glutamat salımı (siRNA ile kalkıyor); Cx hemikanal aktivitesi↑; tek tanycite glukoz → komşu astrosit Ca²⁺↑; astrosit HCAR1 aktivasyonu NMDA-yavaş inward akımlarını↑. ✅ **zaten kayıtlı**.
- **33063454** (2020, D2/E2): DHA × fruktoz × hipotalamik transkriptom/metilom; fruktoz koşulunda hipotalamik **Hcar1** ağ düzenleyiciler arasında — **iddia 2182'de kayıtlı**.
- ⚠ **Yeni katman üretilmedi** — bu tur kapsam doğrulamasıdır.

## §3 — Hüküm ve kalibrasyon

- **Geçerli hüküm:** GPR81 = HCAR1, hipotalamik laktat reseptörü **iddia 1872/1906'da zaten kayıtlı**; DHA×fruktoz hipotalamik Hcar1 bulgusu **iddia 2182'de**; yeni bir mekanizma iddiası yok.
- **İnsan üçlüsü açık** (T578/T588); 41945430 hayvan/in vitro.
- **K12e/K12f/K12g:** hayvan→insan YASAK; mevcut kayıtlar korundu; BBB-laktat/MCT katmanı ayrı ama HCAR1 ile aynı çalışmada bağlantılı.
- H03/Z4 korundu; diğer borçlar değişmedi. §A.4: öneri YOK.

## §4 — Ders

Tarama betiği ledger'ı `.lower()` ile okuyup **`HCAR1` büyük harfli anahtar** aradı → yanlış 0; oysa `hcar1` 22 atıf vardı. T624'te «kelime varlığı ≠ mekanizma kaydı» dersini almıştık; burada **«anahtarın harf durumu ≠ ledger içeriği»** hatası eklendi. Disiplin yine çalıştı: kart değiştirilmedi, **mevcut iddialar korundu, yinelenen mekanizma üretilmedi**, sadece kapsam düzeltmesi ve tarama hatası kaydedildi.
