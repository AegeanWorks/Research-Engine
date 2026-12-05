# VA162 — Beşinci keşif kuralı: hipotalamusun zaman boşluğu; matris v98

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; zaman kenarı, zaman ölçümü demek.

## 1. Yeni kural

Dördüncü kuralın hipotez çiftlerinde doymasının ardından beşinci kural tanımlandı:

> **En yüksek dereceli `mek:` düğümü içinde `TEMPORAL_CONTEXT` kenarı bulunmayanlar.**

Hedef: `mek:hipotalamus` (derece **84**, zaman kenarı **0**). Dört kayıt doğrulandı, **10 kenar** eklendi.

| PMID | Tür | Bulgular |
|---|---|---|
| **42002224** | Fare, fiber fotometri | **AgRP nöron aktivitesi + arteriyel glukoz**, oral glukoz öncesi/sonrası; **iki fonksiyonel faz**, ilk (beklenmedik/anticipatory) faz sonraki glisemiyi öngörüyor |
| **42345444** | Fare | HFD **1 / 3 / 14 / 28 gün** — hipotalamik kemokin profili süre ve cinsiyete göre değişiyor |
| **42258747** | **İnsan, n=41** | İntranasal insulin fMRI: kontrollerde arka hipotalamik sinyal **5 dakika içinde** baskılanıyor, T2D'de yok |
| 42581816 | Derleme | Yemek zamanlamasının kardiyovasküler/nöroendokrin etkisi |

Sonuç: hipotalamusun zaman kenarı **0 → 3** çıktı — yani beşinci kuralın bayrağı da gerçekten temizlendi (`predicate_clearable=1`).

## 2. Önceki zaman bulgularıyla bağlantı

Bu tur, "zaman" değişkeninin üç farklı ölçeğini aynı düğüme bağladı:

- **Saniye/dakika**: 42258747 (5 dk insulin yanıtı), 42002224 (AgRP fazları)
- **Gün**: 42345444 (1/3/14/28 gün HFD)
- **Yıl**: VA160'ta 31540873 (çocukluk şekeri → yetişkin obezite gecikmesi)
- **Hücre içi**: VA157'de 42908474 (0/30/180 dk STAT3/ETV6)

Yani VA109'da 8 insan çalışmasından çıkarılan "ne zaman ölçüldü?" sorusu artık dört farklı zaman ölçeğinde kanıtlanmış durumda.

## 3. Graf ve matris v98

| Ölçü | VA161 | VA162 |
|---|---|---|
| Kenar | 887 | **897** (+10) |
| Düğüm | 446 | **449** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 46973.9 > iştah 23880.9 > hipotalamus 18190.0 > leptin 17000.5 > POMC-AgRP 12651.2 > inflamasyon 8467.9.

## 4. Dürüst kısıt

- 42002224 ve 42345444 fare; 42581816 derleme. Tek insan birincil veri 42258747.
- Zaman kenarı, çalışmanın zaman içinde ölçüm yaptığını gösterir; her zaman sonucun zamana bağlı olduğunu kanıtlamaz.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Beşinci kural, dördüncüsü gibi bayrağını temizleyebiliyor — ama farklı bir şekilde: eksiklik bir **kanıt tipinin** yokluğu (`TEMPORAL_CONTEXT`), ve eklenen her yeni kayıp tam olarak o tipi taşıyor. Kural tasarımındaki anahtar, bayrağın eklenen kenar tipiyle aynı dilde olması; VA159'un sabit noktası bu eşleşmenin bozulmasından doğmuştu.

## 6. VA44 → VA162 zinciri

VA44–VA161 → **VA162: hipotalamusun zaman boşluğu kapatıldı (0→3 zaman kenarı), dört ölçekte zaman kanıtı birleşti; 897 kenar/449 düğüm; matris v98**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va162_zaman_boslugu.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
