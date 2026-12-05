# VA110 — Eksik protokolün tam tanımı; matris v46

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; protokol önerisi tıbbi tavsiye değil.

## 1. Hedef protokol

VA105 (bileşen denetimi) + VA109 (zaman penceresi) birleştirildi. Aranması gereken şey artık soyut "üçlü çalışma" değil, **dört somut koşulu aynı insan protokolünde sağlayan tasarım**:

1. fruktoz maruziyeti,
2. CNS ölçümü (hipotalamik fMRI/CBF veya MRS),
3. plazma leptin **≥12 saat** örnekleme,
4. iştah/davranış sonlanımı.

## 2. Mevcut çalışmaların durumu

| Çalışma | 4 kriterden | Eksik olan tek şey |
|---|---|---|
| PMID 25941364 (Luo 2015) | **3/4** | leptin ≥12h + hipotalamik ROI |
| PMID 23280226 (Page 2013) | **3/4** | **yalnızca leptin ≥12h** |
| PMID 15181085 (Teff 2004) | 2/4 | CNS görüntüleme + iştah VAS |
| PMID 33352724 (Sigala 2020) | **3/4** | **yalnızca CNS görüntüleme** |
| PMID 23512943 (Rezvani 2013) | **3/4** | **yalnızca CNS görüntüleme** |

**CNS + uzun leptin birlikte: 0 çalışma. Dört koşulun tamamı: 0 çalışma.**

En yakın iki yol:
- **Page 2013'e leptin örneklemesini 60 dk'dan 12+ saate uzatmak** (zaten hipotalamik ASL-CBF + iştah VAS var), veya
- **Sigala 2020 / Rezvani 2013'e hipotalamik görüntüleme eklemek** (zaten 24h leptin + yem var).

## 3. Anlamı

Bu, "üçlü hiç çalışılmadı" demek değil — aksine **dört çalışma 3/4'e gelmiş, ama hiçbiri son kolu eklememiş**. Boşluk, literatürün ilgisizliğinden değil, **ölçüm pencerelerinin ve yöntemlerin bölünmesinden** kaynaklanıyor. §A.4 uyarınca burada doz/tedavi önerisi yapılmıyor; bu yalnızca kanıt-tasarım tanımı.

## 4. Graf ve matris v46

`iddia:2263 → mek:istah_davranis` `TEMPORAL_CONTEXT` kenarı eklendi (288 kenar/185 düğüm). Betweenness değişmedi (fruktoz 7621 > leptin 4581 > POMC-AgRP 4511 > hipotalamus 4249). Matris v46 üçlü satırına gereken protokol yazıldı.

## 5. Dürüst kısıt

- 5 çalışma değerlendirildi; başka bir tasarım varsa bulunamamış olabilir.
- "Eksik olan tek şey" ifadesi mevcut ölçümlere göre; çalışmaların tasarım kısıtları olabilir.
- K12e/K12g korundu; §A.4 korundu; ledger'a yazılmadı.

## 6. VA44 → VA110 zinciri

VA44–VA109 → **VA110: aranacak protokol 4 somut koşulla tanımlandı; CNS+uzun-leptin birlikte 0, 4/4 = 0; 4 çalışma 3/4 ve her birinin tek eksiği belirlendi; 288 kenar/185 düğüm; matris v46**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va110_protokol_boslugu.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
