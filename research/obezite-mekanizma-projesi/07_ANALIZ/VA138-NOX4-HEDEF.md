# VA138 — NOX4 derecesi 1 → 7; oksidatif stres katmanı; matris v74

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; derece denetimi işe yaradı.

## 1. NOX4 hedefi

VA137'de NOX4'ü derecesi 1 olan tek düğüm olarak bırakmıştık. Revize edilmiş terimlerle (`NADPH oxidase NOX4`, `NOX4 energy metabolism`) yapılan tarama **5 kayıt** doğruladı:

| PMID | Bulgular |
|---|---|
| **39867658** | "`Novel NOX4-mediated modulatory mechanisms are considered crucial for maintaining energy metabolism homeostasis`" — NOX1-5 ROS kaynakları |
| 42792232 | Obezite: NADPH oksidaz aktivasyonu + mitokondriyal sızıntı → ROS → iltihap ve insulin direnci |
| 42797459 | Obezite redoks dengesizliği NF-kB ve NADPH oksidaz yollarıyla |
| 42072163 | Mikrobiyota–bağırsak–beyin ekseni bozulması, ROS/LPS'nin zayıflamış BBB'den CNS'e geçişi |
| 41514067 | POMC nöronlarında TRIM31 disfonksiyonu → hipotalamik hasar (fare, PM2.5) |

NOX4 derecesi **1 → 7** çıktı; `mek:inflamasyon` ve `mek:bagirsak_beyin_ekseni`'ne köprüler kuruldu.

⚠ 41514067 fare; `ANIMAL_MECHANISM`. Diğer dördü derleme.

## 2. Graf ve matris v74

| Ölçü | VA137 | VA138 |
|---|---|---|
| Kenar | 687 | **701** (+14) |
| Düğüm | 356 | **361** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 31344.2 > hipotalamus 13581.8 > leptin 12927.2 > POMC-AgRP 9697.0 > iştah 8243.5 > iddia2263 6336.7.

## 3. Dürüst kısıt

- 4/5 kayıt derleme; birincil deney yalnızca fare POMC/TRIM31 çalışması.
- NOX4'ün fruktoz ile doğrudan ilişkisi bu turda **gösterilmedi**; bağlantılar oksidatif stres/iltihap kategorisi üzerinden.
- §A.4 korundu; ledger'a yazılmadı.

## 4. AIKit iç-işleyiş bulgusu

VA137'de önerilen düşük-derece denetimi bir turda çalıştı: NOX4, bir sonraki turun hedefi olarak seçildi ve derecesi 7'ye çıktı. Bu, grafiğin kendi kör noktalarını raporlayabilen bir **özyinelemeli keşif mekanizması** olduğunu gösteriyor: her tur en az bağlantılı düğümü seçip doğru terimle aramak, kapsamı sistematik genişletiyor. Tek bir kaynak hattına bağlı kalındığında bu düğümler görünmez kalırdı.

## 5. VA44 → VA138 zinciri

VA44–VA137 → **VA138: NOX4 derecesi 1→7, oksidatif stres ve gut–brain köprüleri eklendi; 701 kenar/361 düğüm; matris v74**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va138_nox4_hedef.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
