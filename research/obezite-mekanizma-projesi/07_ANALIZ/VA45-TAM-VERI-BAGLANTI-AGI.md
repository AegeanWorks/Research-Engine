# VA45 — Tüm veri seti bağlantı ağı: 2.794 iddiayı birbirine bağlayan çizgiler

**Tarih:** 2026-11-22
**Önceki:** VA44 yalnızca son 20 katmanı (T665–T684, iddia 2697–2796) bağlamıştı. Bu rapor **tüm 2.794 iddiayı** kapsar.
**Kural:** Veriyi **birleştirmez (merge etmez)**. Ledger'a ve türetilmiş projeksiyonlara yazmaz. Kanıt: [`cikti/VA45-baglanti-kenar-listesi.csv`](cikti/VA45-baglanti-kenar-listesi.csv) (3.482 kenar) ve [`betik/va45_tam_ag.py`](betik/va45_tam_ag.py).

## 1. Veri setinin omurgası

| Bağlantı | İddia sayısı | Yorum |
|---|---|---|
| **fruktoz + hipotalamus** | **473** | Tüm veri setinin omurgası — en sık birlikte geçen mekanizma çifti |
| **leptin** geçen iddia | **679** | Hemen her katman leptin'e değiniyor |
| leptin + olumsuzluk (yok/ölçülmedi/açık) | **307** | Leptin çoğunlukla **ölçülmediği** için anılıyor |
| hipotalamus + POMC/AgRP | yüksek | İkinci omurga |
| fruktoz + hipotalamus + sirkadiyen/mikrobiyota | çoklu | Geniş derleme kuşağı |

**En önemli bulgu:** "leptin" kelimesi 679 iddiada geçiyor; bunların 307'sinde `yok / ölçülmedi / açık / değil` olumsuzluğu var. Yani veri setinin bağlayıcı merkezi bir **molekül değil, ortak bir boşluk**. Noktalar birbirine bu boşluğun etrafında bağlanıyor.

## 2. Zamanlar arası köprüler — 6 PMID aralığı aşıyor

İddia ID aralıkları üç dönemi temsil eder: `1-481` (erken), `482-597` (geçiş), `600-885` (geç dönem/son turlar). Yalnızca **6 PMID** birden fazla aralıkta geçiyor — bunlar denetimin farklı dönemlerini fiziksel olarak birleştiren noktalar:

| PMID | İddia ID'leri | Aralıklar | Mekanizma bağlamı |
|---|---|---|---|
| **17728716** | 422, 423, 627, 632, 931, 1268, 1905, 1908, 1973 | 1-481 + 600-885 | POMC-AgRP, lipid, mitokondri, otofaji |
| **24506870** | 174, 183, 702, 847, 848, 869, 870, 1817 | 1-481 + 600-885 | BBB, POMC-AgRP, hipotalamus, leptin |
| **23562080** | 185, 392, 847, 856, 903 | 1-481 + 600-885 | BBB, hipotalamus, leptin |
| **37100994** | 434, 1057, 1077, 1187, 1717 | 1-481 + 600-885 | POMC-AgRP, mitokondri |
| **42665093** | 461, 1907, 1908, 2580, 2581 | 1-481 + 600-885 | ER-stres, fruktoz, hipotalamus, leptin |
| 21106594 | 4 iddia | 1-481 + 600-885 | mekanizma etiketi yok |

Bu 6 PMID'den **43 çapraz-aralık iddia çifti** üretildi (kenar listesinde `cross_era_claim` olarak). Örnek: `iddia:174 → iddia:1817` aynı kaynakla (PMID 24506870) erken ve geç dönemi bağlıyor.

## 3. Merkez (hub) PMID'ler — 141 tane

≥4 iddiada geçen 141 PMID bulundu. İki sınıfa ayrıldı:

- **78 "spesifik" merkez** (≤3 mekanizma etiketi) — aynı birincil çalışmanın dar bir mekanizma bağlamında tekrar kullanılması. Örnekler:
  - `41945430` → iddia 1872, 1906, 1908, 2553, 2556 (POMC-AgRP + fruktoz + **otofaji**)
  - `42114333` → iddia 2285 … 2792 (fruktoz + hipotalamus + leptin; erken→geç köprü)
  - `41978183` / `41007300` → sirkadiyen-besin algılama kuşağı
- **63 "geniş derleme" merkezi** (≥4 mekanizma) — aynı review'ın birçok sorguda tekrar görünmesi; **gürültü**, mekanistik köprü değil (K12g). Örnek: `42936480` (9 iddia, 6 mekanizma), `40349341` (10 iddia, 6 mekanizma).

⚠ Dürüst ayrım: merkez sayısı çok olsa da, çoğu gerçek bağlantı değil **aynı kaynağın tekrar görünmesi**. Gerçek bağlantılar şunlar: (a) 6 zamanlararası köprü, (b) 78 spesifik merkez, (c) mekanizma yakınsamaları.

## 4. Mekanizma eş-oluşum ağı

Bir iddiada birlikte geçen mekanizma çiftleri (en yüksekten):

1. **fruktoz + hipotalamus** — 473
2. fruktoz + leptin
3. hipotalamus + POMC/AgRP
4. hipotalamus + leptin
5. POMC/AgRP + leptin
6. fruktoz + insülin direnci
7. fruktoz + sirkadiyen
8. fruktoz + mikrobiyota
9. leptin + lipid
10. ER-stres + hipotalamus

Bu ağ, veri setinin tek bir doğrusal zincir değil, **fruktoz ve hipotalamus etrafında kümelenmiş bir yıldız** olduğunu gösteriyor. Leptin ise bu yıldızın dışında, çoğunlukla olumsuzlanarak duruyor.

## 5. Kenar listesi (makin okunur kanıt)

`07_ANALIZ/cikti/VA45-baglanti-kenar-listesi.csv` — 3.482 satır, şema:

| edge_type | source | target | evidence |
|---|---|---|---|
| `pmid_claim` | `PMID:24506870` | `iddia:174` | `range=1-481;bucket=kanıtlı` |
| `cross_era_claim` | `iddia:174` | `iddia:1817` | `PMID:24506870` |
| `mechanism_claim` | `mek:fruktoz` | `iddia:2697` | `range=600-885` |

Kenar türleri:
- `pmid_claim` — merkez PMID → geçtiği iddia
- `cross_era_claim` — aynı PMID, farklı ID aralığı (43 kenar)
- `mechanism_claim` — mekanizma → o mekanizmayı taşıyan iddia

## 6. VA44 ile birleşik resim

| | VA44 (son 20 katman) | VA45 (tüm veri) |
|---|---|---|
| Kapsam | iddia 2697–2796 (100) | iddia 1–2796 (2.794) |
| Gerçek köprü | 40316705 (PANX1↔ADORA1) | 6 zamanlararası PMID + 78 spesifik merkez |
| Omurga | 5 mekanizma ipliği | fruktoz+hipotalamus (473) |
| Ortak boşluk | insan CNS+leptin+iştah (T578/T588) | leptin 679 iddiada, 307'si olumsuz |

İki ölçekte aynı sonuç: **veri birleştirilerek değil, ortak boşluk ve ortak mekanizmalar etrafında bağlanarak anlamlı**.

## 7. Kısıtlar

- Kenarlar **çağrışımsal**; K12e/K12g gereği kompartman/molekül aktarımı değildir.
- "Geniş derleme" merkezleri (63/141) gürültüdür; spesifik merkezlerle karıştırılmamalıdır.
- Leptin olumsuzluk tespiti anahtar kelimeye dayalıdır (307/679); kesikli olabilir.
- §A.4: ilaç/bileşik adları kaynak künyesidir, öneri değildir.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va45_tam_ag.py
```

Ledger'a yazmaz; yalnızca `iddia-register.csv`'den kenar listesini yeniden üretir.
