# VA178 — ChREBP kaynakça çeşitlendi; matris v114

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; doku-özgu "gerekli değil" sonucu, genel mekanizmayı sınırlar.

## 1. Hedef

Yedinci kural ≥8 eşiğinde on birinci kez uygulandı: `mek:ChREBP` (9 kenar, **4 farklı kaynak**). Beş kaynak EPMC core abstract ile doğrulandı:

| PMID | Tür | Bulgular |
|---|---|---|
| **42356398** | Fare | İskelet-kas-a özgü ChREBP knockout; **myofiber tip değişimi için gerekli değil**, rejenerasyonu destekliyor |
| **42653001** | Derleme | Fruktoz–glukoz–ChREBP yolu, karaciğer lipogenezi |
| **41625241** | Derleme | Mondo ailesi (ChREBP/MLX/MondoA), hücre içi şeker algılama |
| **42626966** | Fare hepatosit + HEK293 | BHLHE40 ve ChREBP enhancer kümelerini paylaşıyor; Bhlhe40 azalması fruktoz duyarlılığını artırıyor |
| **41238906** | İnsan + fare | G3P → ChREBP → FGF21 (grafte zaten vardı, ChREBP düğümüne kenar yoktu) |

Sonuç: farklı kaynak sayısı **4 → 9**; 6 kenar eklendi.

## 2. Doku-özgu sınır

42356398, ChREBP'nin **iskelet kasında** myofiber tip değişimi için **gerekli olmadığını** gösteriyor (rejenerasyon için gerekli olmasına karşın). Bu, "ChREBP her dokuda fruktoz etkisinin merkezi" iddiasını sınırlar. `ANIMAL_MECHANISM` ile birlikte `PARTIAL_MEASUREMENT` kenarı eklendi — kaynak hem mekanizma hem sınır taşıyor.

Bu, VA177'deki hipotalamus-reddeden bulgudan farklı: orada **beyin bölgesi** (hipotalamus vs ark beyin) yanlış atıftı; burada **doku** (karaciğer vs kas) yanlış genelleme. İkisi birlikte, "tek bir mekanizmanın tüm dokularda geçerli olduğu" varsayımının iki ayrı karşı örneğini oluşturuyor.

## 3. Graf ve matris v114

| Ölçü | VA177 | VA178 |
|---|---|---|
| Kenar | 987 | **993** (+6) |
| Düğüm | 502 | **506** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 61055.7 > iştah 28599.2 > hipotalamus 21270.3 > leptin 19862.2 > POMC-AgRP 14276.7 > inflamasyon 11250.0.

## 4. Dürüst kısıt

- 42356398 ve 42626966 hayvan/hücre; 42653001 ve 41625241 derleme.
- 41238906 insan+fare ama sitrin eksikliği modeli; fruktoz yüklemesi değil.
- İnsan birincil ChREBP verisi bu turda eklenmedi.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Düşük eşikli kural üretkenliğini korudu, ama dikkat: FGF21 (VA177) ve ChREBP (VA178) birbirine bağlı düğümler ve aynı kaynak (41238906) ikisine de hizmet ediyor. Kaynak yeniden kullanımı meşru, ama aynı makalenin iki düğüme girmesi **bağımsız kaynak sayısını iki kez artırmış gibi görünmemeli**. Kural her düğüm için yerel olarak doğru; küresel olarak, kaynakların örtüşmesi güvenilirlik yanılsaması yaratabilir. Bu graf, kaynak kimliğini koruyarak bu riski azaltıyor.

## 6. VA44 → VA178 zinciri

VA44–VA177 → **VA178: ChREBP 4→9 bağımsız kaynağa çıkarıldı (kas dokusunda "gerekli değil" sınırı PARTIAL_MEASUREMENT ile kaydedildi); 993 kenar/506 düğüm; matris v114**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va178_chrebp_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
