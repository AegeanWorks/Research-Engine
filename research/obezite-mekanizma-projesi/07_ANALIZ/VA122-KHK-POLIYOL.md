# VA122 — KHK/poliyol boşluğu kapandı; proje adı artık grafikte temsil ediliyor; matris v58

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; tam metin alıntısı olmadan düğüm eklenmez.

## 1. Açık boşluk

VA114'te fark edilen ve VA121'de yeniden raporlanan durum: proje "hipotalamus–fruktoz–**poliyol**–leptin" olarak adlandırılmasına rağmen 493 kenarlık grafikte **KHK veya poliyol düğümü yoktu**. VA121'de "doğrudan tam metin bulunamadı" diye açık bırakılmıştı.

## 2. Tam metin kaynaklar

EPMC'de `ketohexokinase AND OPEN_ACCESS:Y` taraması 764 sonuç verdi. İkisi tam metin doğrulandı:

| PMID | Tam metin kanıtı |
|---|---|
| **42910225** (PMC13685710) | "`it is not only confined to dietary intake, as fructose may also be synthesized endogenously from glucose through the **polyol pathway**`" |
| **41555787** (PMC13448992) | "`glucose intake alone contributes to metabolic syndrome in mice; this effect may be attributed to increased glucose-to-fructose conversion mediated by **aldose reductase**… significantly attenuated in global **KHK-A/C-deficient mice**`" |

Üçüncü aday (PMID 40040471, "Aldose reductase, fructose and fat production in the liver") `fullTextXML` gövdesi boş döndüğü için yalnızca özet düzeyinde kaydedildi; FULLTEXT_VERIFIED'e yükseltilmedi.

## 3. Yeni düğümler ve zincir

`mek:KHK` ve `mek:poliyol_yolu` eklendi. 8 kenarla şu zincir kuruldu:

```
glukoz --(poliyol yolu / aldose reduktaz)--> endojen fruktoz --> KHK --> fruktoz merkezi
```

`mek:poliyol_yolu` ayrıca VA114'te eklenen `mek:endojen_fruktoz_yolu`'na bağlandı — iki düğüm aynı sürecin farklı açıdan görünümleri; uydurma bir özdeşlik değil, kanıtlı bir köprü.

⚠ Kaynak 42910225 bir **derleme**, 41555787 ise **fare** çalışması. İnsan nedensellik kanıtı değil; K12e korundu.

## 4. Graf ve matris v58

| Ölçü | VA121 | VA122 |
|---|---|---|
| Kenar | 493 | **501** (+8) |
| Düğüm | 284 | **288** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 21529.6 > leptin 8671.5 > hipotalamus 8561.1 > POMC-AgRP 7364.4 > iştah 5157.9 > iddia2263 5144.6. Sıralama korundu.

## 5. Dürüst kısıt

- 2 tam metin kaynak, 1'i yalnızca özet; 54 PMID'siz atıf eseri hâlâ doğrulanamıyor.
- SREBP, ACC, DNL, G6PC düğümleri hâlâ yok — bunlar VA120 özetlerinde geçiyor ama doğrudan tam metin alıntısı biriktirilmedi.
- §A.4 korundu; ledger'a yazılmadı.

## 6. AIKit iç-işleyiş bulgusu

Sekiz tur boyunca "proje adında var ama haritada yok" uyarısı verildi; düğümün eklenmesi, doğru sorgu (`ketohexokinase AND OPEN_ACCESS:Y`) ve tam metin erişimi bulunur bulunmaz mümkün oldu. Yani eksiklik verinin yokluğundan değil, **sorgu seçiminden** kaynaklanıyordu — gap-record'un kendi kör noktasıyla aynı hata sınıfı.

## 7. VA44 → VA122 zinciri

VA44–VA121 → **VA122: KHK ve poliyol düğümleri tam metinle eklendi, proje adı artık grafikte karşılık buluyor; 501 kenar/288 düğüm; matris v58**.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va122_khk_poliyol.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (ham kaynak JSON'u girdi olarak saklanır).
