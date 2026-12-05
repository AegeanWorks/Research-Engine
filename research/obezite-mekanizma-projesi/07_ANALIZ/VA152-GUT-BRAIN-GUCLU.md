# VA152 — Bağırsak–beyin merkezi güçlendi, ama bir NULL sonuç; matris v88

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; null sonuç da doğrulanmış kanıttır.

## 1. Hedef

VA151'in zayıf-merkez kuralı ikinci kez uygulandı: `mek:bagirsak_beyin_ekseni` (derece 16, sıfır `FULLTEXT_VERIFIED`). Beş kayıt doğrulandı, **12 kenar** eklendi.

## 2. Önemli negatif bulgu

**PMID 43042492** (sıçan, 8 hafta): yüksek fruktoz **veya** galaktoz içeren Western diyet **karaciğer ve bağırsakta belirgin iltihap oluşturmadı** — IL-1β, IL-6, TNF-α, plazma LPS, zonulin-1 ve okludin ölçüldü. Yalnızca **FOS + fruktoz** kombinasyonu karaciğer iltihabına katkıda bulunabilir.

Bu, "fruktoz → bağırsak iltihabı → beyin" zincirinin **otomatik olmadığını** gösteriyor. Derleme literatüründeki güçlü mekanik anlatı (VA151'deki 42662784: KHK→ATP↓→ürik asit→NLRP3/NF-κB) ile doğrudan hayvan ölçümü arasında gerilim var. NULL sonuç `EVIDENCE_LINK` olarak eklendi ve `VA152-kayitlar.csv` içinde açıkça `NULL` diye işaretlendi — grafikte "ölçüldü ve bulunamadı" ile "ölçülmedi" ayrımı korunuyor (VA146/VA147 kuralı).

⚠ Tek hayvan çalışması, 6'şar hayvanlık gruplar; insanlara aktarım yok.

## 3. Diğer kayıtlar

- **43041658** — **İNSAN, n=48**: ergenlerde bağırsak mikrobiyomu ile yapısal/fonksiyonel MRI değişimleri arasında ilişki.
- 42903485 — bağırsak geçirgenliği/zonulin yolu, sıkı bağlantılar, diyet modülatörleri.
- 42525211 — mikrobiyal bozulma + hipotalamik iltihap + yağ dokusu disfonksiyonunu tek sistem olarak sunan sentez.
- 42662784 — fruktoz→KHK→ATP tüketimi→ürik asit/ROS→NLRP3/NF-κB→DNL ve bütirat üreten taksonların tükenmesi.

## 4. Graf ve matris v88

| Ölçü | VA151 | VA152 |
|---|---|---|
| Kenar | 813 | **825** (+12) |
| Düğüm | 414 | **419** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 39862.8 > iştah 17120.9 > hipotalamus 16358.6 > leptin 16139.0 > POMC-AgRP 11458.6 > iddia2263 7213.8.

## 5. AIKit iç-işleyiş bulgusu

Zayıf-merkez kuralı çalışıyor ama **kanıtın yönünü belirlemiyor**: aynı turda hem merkezi destekleyen derlemeler hem de merkezi zayıflatan bir null deney eklendi. Doğru gösterim, merkezi "güçlendi" diye işaretlemek değil, **her iki yönü de kenar olarak tutmak**. Bu, VA133'teki "tam metin iddiayı daraltabilir" bulgusunun deneysel karşılığı.

## 6. VA44 → VA152 zinciri

VA44–VA151 → **VA152: bağırsak–beyin merkezi 12 kenarla desteklendi; 8 haftalık sıçan NULL sonucu zincirin otomatik olmadığını kaydetti; 825 kenar/419 düğüm; matris v88**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va152_gut_brain_guclu.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
