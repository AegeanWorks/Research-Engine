# VA182 — Düzeltme: kural tükenmemişti; AMPK kaynakça çeşitlendi; matris v118

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; kendi denetim çıktısıyla çelişen iddia düzeltilmelidir.

## 1. Düzeltme

VA181 raporunda "yedinci kural ≥8 eşiğinde tükendi" yazıldı. Bu **yanlıştı**. Aynı turun denetim çıktısı `mek:AMPK`'yi **6 kaynak / derece 9** olarak gösteriyordu. Kural hâlâ üretkendi; yanlış iddia, kendi verisini okumamaktan kaynaklandı.

Bu, serinin en önemli AIKit iç-işleyiş bulgularından biri: **bir kuralın tükendiğini iddia etmek, denetim çıktısını dikkatle okumak yerine önceki turun anlatısına güvenmekten kaynaklanabilir.** Düzeltme, kuralı yeniden çalıştırıp AMPK'yi hedef alarak yapıldı.

## 2. Hedef ve doğrulama

`mek:AMPK` (15 kenar, **6 farklı kaynak**) için dört kaynak EPMC core abstract ile doğrulandı:

| PMID | Tür | Bulgular |
|---|---|---|
| **41525196** | Sıçan | **21 hafta** yüksek fruktoz; p-AMPK aktivasyonu, fruktoz kinaz baskılanması, karaciğer/böbrek |
| **42943554** | **İnsan, n=627** | MASLD 16S analizi (275 kontrol + 352 hasta); TGR5–AMPK sinyali |
| **42336065** | Sıçan | **8 hafta** kalori kısıtı + tek yüzme; AMPK'nın sitozol/çekirdek/mitokondri fraksiyonlarında fosforilasyonu |
| **41775972** | **İnsan AC16 kardiyomiyosit** | AMPK aktivasyonu **zamana ve derişime bağlı**; PFKFB2 fosforilasyonu |

Sonuç: farklı kaynak sayısı **6 → 10**; 5 kenar eklendi.

## 3. Dürüst kısıt

- 41525196 balık yağı müdahalesi içeriyor; §A.4 uyarınca **tedavi önerisi değil**, mekanizma kanıtı.
- 42336065 ve 41525196 hayvan; 42943554 ve 41775972 insan.
- 42943554 mikrobiyota verisi; AMPK bağlantısı dolaylı.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v118

| Ölçü | VA181 | VA182 |
|---|---|---|
| Kenar | 1009 | **1014** (+5) |
| Düğüm | 519 | **523** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 65799.4 > iştah 30103.0 > hipotalamus 22553.5 > leptin 20472.9 > POMC-AgRP 14795.0 > inflamasyon 11621.6.

## 5. AIKit iç-işleyiş bulgusu

Yanlış "tükendi" iddiası iki kat zararlıydı: biri kuralı gereksiz yere durdurmak, diğeri denetim çıktısına rağmen anlatıya güvenmek. Doğru davranış, her turda kuralı **yeniden çalıştırıp** hedef üretip üretmediğini görmek; önceki turun sonucunu varsaymak değil. Bu tur ayrıca gösterdi ki bir kuralın çıktısı, "artık hedef yok" dediğinizde bile kontrol edilmelidir — aksi halde keşif, anlatıya teslim olur.

## 6. VA44 → VA182 zinciri

VA44–VA181 → **VA182: VA181'in hatalı "tükendi" iddiası düzeltildi; AMPK 6→10 kaynağa çıkarıldı (21 haftalık fruktoz modeli + insan MASLD kohortu); 1014 kenar/523 düğüm; matris v118**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va182_ampk_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
