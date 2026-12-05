# VA58 — 7 eksik-kanit ucu kopru→bosluk haritasına eklendi

**Tarih:** 2026-11-22
**Soru:** VA57 haritası 5 köprüyü boşluğa bağlıyordu ama 7 karakterize edilmiş boşluk-kayıt düğümü hâlâ dışarıdaydı. Bunlar, **ölçüm uydurulmadan**, `MEASUREMENT_ABSENT` kenar türüyle haritaya ekleniyor.
**Kural:** Ledger'a yazmaz; VA56/VA57 çıktılarını okur.

**Çıktılar:** `VA58-genisletilmis-kenarlar.csv` (11 `EVIDENCE_LINK` + 7 `MEASUREMENT_ABSENT`), `VA58-genisletilmis-graf.dot` (kesikli gri kenarlar = eksik kanıt), `VA58-yapi.csv`; jenerator `betik/va58_eksik_kanit_uclari.py` (3 çıktı bit-for-bit deterministik).

## 1. Kenar türü ayrımı — asıl nokta

| Kenar türü | Anlamı | Sayı |
|---|---|---|
| `EVIDENCE_LINK` | gerçek ortak PMID/kelime/mekanizma bağlantısı | 11 |
| **`MEASUREMENT_ABSENT`** | **aynı protokolde fruktoz+hipotalamus+leptin/iştah üçlüsünün ÖLÇÜLMEDİĞİNİ kodlar — kanıt DEĞİL, eksikliğin kendisidir** | **7** |

Bu sayede 7 boşluk kaydı grafe dahil ediliyor ama **hiçbir ölçüm uydurulmuyor**. DOT'ta kesikli gri kenarlarla gösteriliyorlar.

## 2. Tematik yerleştirme

Her boşluk kaydı, *hangi boşluğu anlatıyorsa* o düğüme bağlandı:

| Boşluk kaydı | Bağlandığı | Neden |
|---|---|---|
| iddia 2151 | `mek:hipotalamus` | HFCS→serotonin↓ ama **hipotalamus değil**, ventral striatum |
| iddia 2214 | `mek:fruktoz` | fruktokinaz/ürik asit, **kompartman dışı** (böbrek/karaciğer) |
| iddia 2250 | `mek:POMC-AgRP` | aldolaz β-hücre; POMC-AgRP kelimesi metinde yok |
| iddia 2265 | `iddia:2263` | T578/T588 meta: ölçüm var, **aynı protokolde üçlü yok** |
| iddia 2268 | `iddia:2263` | kloroid/BOS fruktoz akışı ölçülmedi |
| iddia 2336 | `iddia:2263` | ChREBP bile hipotalamus×fruktozda ölçülmedi |
| iddia 2632 | `mek:hipotalamus` | kemer/CMKLR1 hipotalamik kanal boş |

## 3. Genişletilmiş harita ve yeniden ölçüm

| Ölçü | VA57 | VA58 |
|---|---|---|
| Düğüm | 12 | **19** |
| Kenar | 11 | **18** (11 kanıt + 7 eksik-kanıt) |
| Bileşen | 1 | **1** |

Betweenness (genişletilmiş harita):

| Sıra | Düğüm | Betweenness | Değişim |
|---|---|---|---|
| 1 | `mek:leptin` | 101 | 39 → 101 |
| 2 | `iddia:152` | 89 | 31 → 89 |
| 3 | **`iddia:2263`** | **84** | 18 → **84** |
| 4 | `mek:POMC-AgRP` | 48 | 19 → 48 |

**Asıl bulgu:** T578/T588 boşluk iddiası **iddia 2263**, üç eksik-kanıt ucunun (2265, 2268, 2336) birleştiği nokta olarak **3. sıradan 18 → 84 arasında yükseldi**. Yani grafikte en merkezi hale gelen şey bir ölçüm değil, **ölçümün yokluğunun kaydı**. Bu, VA44'ten bu yana çıkan en net sonuç: veri setinin bağlayıcı merkezi bir molekül değil, **aynı protokolde üçlü ölçüm eksikliği**.

## 4. Dürüst yorum

- `MEASUREMENT_ABSENT` kenarları topolojik olarak bileşen sayısını 1 tutuyor ama **kanıt olarak sıfır** — bu yüzden ayrı kenar türü ve kesikli çizgi kullanıldı.
- İnsan CNS+leptin+iştah köprüsü (T578/T588) **hâlâ açık**; bu tur onu kapatmadı, sadece eksikliğin grafiğin merkezinde olduğunu görünür kıldı.
- K12e/K12g: topolojik bağlantı mekanizma aktarımı değildir. §A.4 korundu.

## 5. VA44 → VA58 zinciri

VA44 iplikler → VA45 ağ → VA46 birleşik graf → VA47 yapı → VA48 adalar → VA49 metrikler → VA50 yol gücü → VA51–VA55 temizlik → VA56 nihai metrikler → VA57 köprü→boşluk haritası → **VA58 7 eksik-kanıt ucu `MEASUREMENT_ABSENT` olarak eklendi; iddia 2263 (boşluğun kendisi) merkeze yükseldi**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va58_eksik_kanit_uclari.py
```

Ledger'a yazmaz; 3 çıktıyı deterministik olarak yeniden üretir.
