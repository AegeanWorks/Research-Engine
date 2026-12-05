# VA54 — Kalan belirsizlikler: 5 boşluk düğümü, 13 NO_KEYWORD, 610 "özsel" doğrulaması

**Tarih:** 2026-11-22
**Soru:** VA53 sonrası üç açık nokta: 5 tek düğümlük boşluk iddiasının ne olduğu, 13 NO_KEYWORD kenarın akıbeti, ve 610 "substantive" kararının gerçekten özsel olup olmadığı.
**Kural:** Ledger'a yazmaz.

**Çıktılar:** `VA54-bosluk-dugumleri.csv`, `VA54-nokeyword-duzeltme.csv`, `VA54-ozsel-ornekler.csv`, `VA54-substantive-reaudit.csv`, `VA54-ozet.csv`; jenerator `betik/va54_kalanlar.py` (5 çıktı bit-for-bit deterministik).

## 1. 5 boşluk düğümünün karakteri

| Düğüm | Tema | Öz |
|---|---|---|
| iddia 2151 | maruziyet/enzim yok | HFCS→serotonin↓ **ama hipotalamus değil**, ventral striatum |
| iddia 2214 | kompartman dışı | HFCS→böbrek NLRP3 / karaciğer fruktokinaz |
| iddia 2265 | T578/T588 meta | ölçüm var, aynı protokolde üçlü yok |
| iddia 2268 | maruziyet yok + derleme | kloroid/BOS fruktoz akışı ölçülmedi |
| iddia 2336 | T578/T588 meta | ChREBP bile hipotalamus×fruktozda ölçülmedi |

**Sonuç:** bunlar mekanizma iddiası değil, **boşluk/denetim meta-kayıtları**. Yapay varlıklarla grafa geri bağlanmamalılar; yalnız bırakılmaları doğru. "Eksik kenar" değil, "eksik veri" temsil ediyorlar.

## 2. 13 NO_KEYWORD kenarı

Genişletilmiş alias'larla (İngilizce + Türkçe): **6 özsel, 4 artefakt, 3 çözülmemiş** (2249, 2250, 2173 — mekanizma kelimesi hiçbir alias'la eşleşmedi; muhtemelen VA45'in kullandığı başka bir keyword). 4 artefakt VA54'te kaldırıldı.

## 3. 610 "substantive" kararının doğrulanması — önemli bulgu

### 3a. Elle doğrulama (12 rastgele örnek, `VA54-ozsel-ornekler.csv`)

| # | Kenar | Karar |
|---|---|---|
| 2 | `mek:hipotalamus→iddia:2223` | ✅ gerçek (fruktoz→10 dk hipotalamik laktat, 19523445) |
| 4 | `mek:fruktoz→iddia:2584` | ✅ gerçek (FASN POMC KO → yem↓/adipozite↓) |
| 7 | `mek:fruktoz→iddia:2725` | ✅ gerçek (LDHA sorbitol/fruktöz katalitik aktivite) |
| 11 | `mek:inflamasyon→iddia:2115` | ✅ gerçek (ürat düşürücü tedavi → adipoz inflamasyon↓) |
| 1,3,5,6,8,9,10,12 | çeşitli | ⚠ **yanlış sınıflandırma** — backtick arama dizesi veya "üçlüsü YOK" boşluk kaydı |

**8/12 örnekte VA53 sınıflandırması hatalıydı.** Sebep: VA52'nin arama-dizesi denetimi Türkçe alias kullanırken query'ler İngilizceydi (`hypothalamus`, `fructose`) — eşleşmiyordu.

### 3b. Tüm 610'un otomatik yeniden denetimi (İngilizce alias'larla)

| Karar | Kenar |
|---|---|
| **PROSE_ONLY** (gerçekten özsel) | **294** |
| MIXED (hem prose hem query) | 233 |
| **QUERY_ONLY_ARTIFACT** | **83** |

Yani VA53'ün 610 "substantive" kararından yalnızca **%48'i** güvenle özsel. 83 kesin artefakt VA54'te kaldırıldı; 233 MIXED ise içerikte hem gerçek kullanım hem arama dizesi barındırdığı için **korundu** (topluca kaldırmak grafiği gereksiz yere zayıflatırdı).

## 4. Son graf

| Ölçü | VA53 sonrası | VA54 sonrası |
|---|---|---|
| Kaldırılan ek kenar | — | **87** (83 query-only + 4 NO_KEYWORD artefakt) |
| Bileşen | 6 | **6** |
| En büyük bileşen | 1.810 | **1.810** |
| Yalıtık boşluk düğümü | 5 | 5 (karakterize edildi) |

Grafın ana omurgası değişmedi — çünkü kaldırılan kenarlar zaten boşluk kayıtlarına aitti. **İnsan CNS+leptin+iştah köprüsü (T578/T588) hâlâ açık**; iddia 2258 (insan amniyotik fruktoz/sorbitol) dayanıklı köprü olarak duruyor.

## 5. Dürüst kısıtlar

- Manuel doğrulama 12 örnekle sınırlı; 610'un tamamı elle okunmadı.
- 233 MIXED kenarın içeriği belirsizliğini koruyor.
- 3 NO_KEYWORD kenar çözülmedi.
- K12e/K12g: topolojik bağlantı mekanizma kanıtı değil. §A.4 korundu.

## 6. VA44 → VA54 zinciri

VA44 iplikler → VA45 ağ → VA46 birleşik graf → VA47 yapı → VA48 adalar → VA49 metrikler → VA50 yol gücü → VA51 leptin artefaktları → VA52 ada + denetim → VA53 281 artefakt → **VA54 kalan belirsizlikler: 5 boşluk düğümü karakterize, 13 NO_KEYWORD kısmen çözüldü, 610'un %48'i güvenle özsel, 87 ek artefakt kaldırıldı**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va54_kalanlar.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
