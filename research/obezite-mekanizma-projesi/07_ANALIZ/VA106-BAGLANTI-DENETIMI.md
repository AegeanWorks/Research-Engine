# VA106 — Bağlantı bileşenleri: 157 düğümlü ana ağ + 11 izole katman; matris v42

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; uydurma kenar eklenmez.

## 1. Denetim

263 kenar / 185 düğümün bağlantı bileşenleri sayıldı:

| Ölçü | Değer |
|---|---|
| Bileşen | **13** |
| En büyük | **157 düğüm** (ana kanıt ağı) |
| Küçük/izole (≤3 düğüm) | **11** |

İzole kümeler, VA44–VA51 topluluk eşlemesinden gelen `katman:*` düğümleri (FOXA2, GLS, TFE3, TMAO, seipin, AKR1B10, DGAT …). Her biri yalnızca kendi topluluğuna bağlı; **ana kanıt ağına bağlanmıyorlar**. Bunlar "bağlanmamış noktalar" — ama yeni kanıt değil, eski topluluk etiketleri oldukları için **uydurma kenarla bağlanmadı**; raporlandılar.

## 2. Üçlü kanıtın ağdaki konumu

PMID 25941364'ten en kısa yollar:

| Hedef | Mesafe |
|---|---|
| mek:leptin, mek:fruktoz, mek:hipotalamus, mek:istah_davranis | **1** |
| iddia:2263, PMID 23280226, PMID 15181085, PMID 17956983 | **2** |
| mek:POMC-AgRP, mek:malonyl-CoA, mek:AMPK | **3** |

Yani üçlü kanıt **ana ağın merkezî bir düğümü**: dört temel bileşene doğrudan bağlı, mekanizma düğümlerine 3 adım. Bu, "izole bir bulgu" olmadığını gösteriyor.

## 3. Graf ve matris v42

Kenar/düğüm sayısı değişmedi (263/185). Matris **v42** üçlü satırına bileşen istatistiğini ekledi.

## 4. Dürüst kısıt

- Bağlantı, nedensellik değil; grafİk komşuluk.
- İzole `katman:*` düğümleri bilinçli olarak bağlanmadı — bağlantı uydurulmaz.
- §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA106 zinciri

VA44–VA105 → **VA106: ana kanıt ağı 157 düğüm, 11 izole katman tespit edildi; üçlü kanıt 4 bileşene 1 adım; 263 kenar/185 düğüm; matris v42**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va106_baglanti_denetimi.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
