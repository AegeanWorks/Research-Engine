# VA107 — 7 izole katman, eksiklik dalı olarak bağlandı; matris v43

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; eksiklik kanıt sanılmaz.

## 1. İzole düğümlerin kimliği

VA106'da 11 küçük bileşen bulunmuştu. bunlardan 7'si `katman:*` düğümleriydi (AKR1B10, DGAT, FOXA2, GLS, TFE3, TMAO, seipin). Ledger'ın kendi metninde bunlar **"FRUKTOZ → HİPOTALAMİK [X] KANALI BOŞ"** kayıtları (iddia 2712–2746). Yani bu düğümler **kanıt değil, boşluğun kendisi**.

## 2. Bağlama yöntemi

Her katman düğümü `mek:fruktoz` ve `mek:hipotalamus`'a **`MEASUREMENT_ABSENT`** kenarıyla bağlandı (14 kenar). Böylece izole kümüler ana ağın **eksiklik dalları** oldu — uydurma nedensellik kenarı eklenmedi.

| Ölçü | Önce (VA106) | Sonra (VA107) |
|---|---|---|
| Bileşen | 13 | **6** |
| En büyük bileşen | 157 | **171** |
| Kenar | 263 | **277** |
| Düğüm | 185 | 185 |

Kalan 5 küçük bileşen, eski topluluk etiketlerinin farklı kümeleri; bunlar da aynı şekilde eksiklik olarak bağlanabilir ama henüz yapılmadı — raporlanıyor.

## 3. Merkezîlik yan etkisi

fruktoz 4745 → **6135** ile açık ara 1. sırada; çünkü 14 yeni eksiklik kenarının tamamı ona bağlandı. Bu bir **kanıt güçlenmesi değil, eksiklik yoğunluğu**: fruktoz düğümü artık "ölçülmeyen hipotalamik kanalların" da merkezi. Dürüst yorum bu.

## 4. Dürüst kısıt

- `MEASUREMENT_ABSENT` = ölçülmemiş/kanal boş; pozitif bulgu değil.
- 7 katman ledger'da zaten kayıtlı; yeni literatür taraması yok.
- §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA107 zinciri

VA44–VA106 → **VA107: 7 izole katman ledger'ın boşluk kaydı olarak tanınıp 14 `MEASUREMENT_ABSENT` kenarıyla ana ağa bağlandı; bileşen 13→6, 277 kenar/185 düğüm; matris v43 üçlü hücresi DOLU**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va107_katman_baglama.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
