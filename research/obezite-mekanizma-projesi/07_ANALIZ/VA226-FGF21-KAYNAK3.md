# VA226 — FGF21 kaynakça çeşitlendi (3. tur); matris v162

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; FGF21 hem merkezi istah geri bildirimi hem insan kohortu.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:FGF21` 16 kaynaklı en düşük gruptaydı. EPMC tek kayıt HTTPS GET ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **41090371** | Fare | FGF21-indükleyen nadir şekerler (D-allüloz, D-tagatose, D-sorbitol) **oksitosin nöronlarını** aktive edip şeker **istahını baskılıyor** |
| **36235821** | İnsan RCT | 7 hafta şekerlendirilmiş içecek, fasting FGF21'i artırıyor — **şeker türünden bağımsız** |
| **42588053** | İnsan, UK Biobank n=29.386 | FGF21, ultra-işlenmiş gıda ile MASLD ilişkisine **aracılık** ediyor |

Sonuç: farklı kaynak sayısı **16 → 19**; 5 kenar eklendi.

## 2. Merkezi geri bildirim köprüsü

41090371, FGF21'in karaciğerden salgılanıp hipotalamik **paraventriküler nükleus oksitosin nöronlarını** aktive ederek şeker alımını baskıladığını gösteriyor. Bu, düğümler arası bir köprü: `mek:FGF21` hem kendi düğümüne hem **istah_davranis** düğümüne kenar yazdı. Yerel hedef, küresel etki — upstream bir hormon, merkezi istah devresiyle bağlanıyor.

## 3. Şeker türü meselesi

36235821, insan RCT'sinde 7 haftalık şekerli içecek tüketiminin fasting FGF21'i **glukoz, fruktoz veya sükroz farkı olmadan** artırdığını gösteriyor. Yani fruktoz burada özel değil; bu, iddianın **fruktoz-özgüllüğünü sınırlıyor** → `PARTIAL_MEASUREMENT`. Daha önceki turda fruktozun HCC'yi baskılaması gibi, "fruktoz özel" varsayımı bir kez daha sınırlandı.

## 4. Dürüst kısıt

- 41090371 fare; 36235821 ve 42588053 insan.
- 42588053 kohort aracılık analizi, müdahale değil; nedensellik sınırı var.
- §A.4 korundu; ledger'a yazılmadı.

## 5. Graf ve matris v162

| Ölçü | VA225 | VA226 |
|---|---|---|
| Kenar | 1192 | **1197** (+5) |
| Düğüm | 657 | **660** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 102078.0 > iştah 45163.6 > hipotalamus 38022.3 > leptin 27524.1 > POMC-AgRP 18807.1 > inflamasyon 16411.6.

## 6. AIKit iç-işleyiş bulgusu

59 uygulamanın ardından FGF21 düğümü iki zıt yönden zenginleşti: merkezi istah baskılayıcı geri bildirim (41090371) ve **fruktozun özel olmadığı** insan verisi (36235821). Graf ikisini de ayrı tip etiketleriyle tutuyor. Bir sonraki turda "FGF21 fruktoz için özel mi?" sorusu, artık tek bir cümleyle değil, karşıt kenarların birlikte okunmasıyla yanıtlanabiliyor.

## 7. VA44 → VA226 zinciri

VA44–VA225 → **VA226: FGF21 16→19 kaynağa çıkarıldı (oksitosin-istah köprüsü, şeker türünden bağımsız insan RCT, UK Biobank aracılık); 1197 kenar/660 düğüm; matris v162**.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va226_fgf21_kaynak3.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
