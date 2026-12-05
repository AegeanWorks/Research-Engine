# VA163 — İltihap düğümünün zaman boşluğu kapandı; matris v99

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; zaman kenarı, sonucun zamana bağlı olduğunu kanıtlamaz.

## 1. Hedef

Beşinci kural ikinci kez uygulandı. POMC-AgRP VA162'de zaten bir zaman kenarı kazanmıştı; kuralın seçtiği bir sonraki düğüm `mek:inflamasyon` (derece **35**, zaman kenarı **0**) oldu. Dört kayıt doğrulandı, **9 kenar** eklendi.

| PMID | Tür | Bulgular |
|---|---|---|
| **42345444** | Fare | HFD **1 / 3 / 14 / 28 gün** — hipotalamik kemokin profili süreyle değişiyor (VA162'de doğrulandı, bu tur zaman kenarı eklendi) |
| **42390646** | Sıçan | TgF344-AD: hipotalamik Aβ40/42 **erken** AD döneminde saptanıyor, enerji dengesi değişimleriyle ilişkili |
| **42867481** | Fare | 3xTg-AD, **12 ay** boylamsam: sleeve gastrectomy vs Western diet, biliş ve patoloji |
| **42780954** | **İnsan, n=400** | GDM'de beslenme müdahalesi **öncesi/sonrası** TNF-α, IL-6, adiponektin |

Sonuç: inflamasyonun zaman kenarı **0 → 4** çıktı; kuralın bayrağı yine temizlendi.

## 2. Zaman ölçeklerinin tamamlanması

VA109'da başlayan "ne zaman ölçüldü?" sorusu artık beş düğümde ve dört ölçekte kanıtlanıyor:

| Ölçek | Düğüm | Kaynak |
|---|---|---|
| Dakika | hipotalamus, POMC-AgRP | 42258747 (5 dk), 42002224 (AgRP fazları), 42908474 (STAT3 0/30/180 dk) |
| Gün | inflamasyon | 42345444 (1/3/14/28 gün) |
| Ay–yıl | inflamasyon, hipokampus | 42867481 (12 ay) |
| Yıl (popülasyon) | fruktoz, iştah | 31540873 (çocukluk şekeri → yetişkin obezite) |

## 3. Graf ve matris v99

| Ölçü | VA162 | VA163 |
|---|---|---|
| Kenar | 897 | **906** (+9) |
| Düğüm | 449 | **452** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 47482.4 > iştah 24010.1 > hipotalamus 18631.1 > leptin 17088.8 > POMC-AgRP 12739.3 > **inflamasyon 9431.5** (en yüksek değeri).

## 4. Dürüst kısıt

- 42390646 ve 42867481 sıçan/fare; tek insan verisi 42780954 (GDM, obezite/fruktoz değil).
- Zaman kenarı "zaman içinde ölçüldü" demek; "sonuç zamana bağlı" iddiası ayrı kanıt ister.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Beşinci kural iki uygulamada da çalıştı; her seferinde en yüksek dereceli zaman-sız düğümü seçti ve zaman kanıtı ekledi. Ancak dikkat: sıradaki hedef (`mek:bagirsak_beyin_ekseni`, derece 24) için de zaman verisi bulunabilir ama bu, grafiğin **her düğümünü zaman boyutuyla donatmak** anlamına gelir — bir noktada kural, önemli olanı değil, ölçülebilir olanı seçmeye başlar. Bu sınır kaydedilmeli.

## 6. VA44 → VA163 zinciri

VA44–VA162 → **VA163: inflamasyon zaman boşluğu 0→4 kapatıldı, beş zaman ölçeği tamamlandı; 906 kenar/452 düğüm; matris v99**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va163_iltihap_zamani.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
