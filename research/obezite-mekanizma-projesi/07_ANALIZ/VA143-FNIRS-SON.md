# VA143 — Son derece-4 düğüm (fNIRS) bağlandı; denetim tamamlandı; matris v79

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; özyinelemeli denetim kendi tamamlanma koşuluna ulaştı.

## 1. Hedef

VA142'den sonra `mek:fNIRS` grafikteki **son derece-4 mekanizma düğümü** idi. Beş kayıt doğrulandı:

| PMID | Tür | Bulgular |
|---|---|---|
| **42189484** | **İNSAN, n=28** | Obez gençlerde oral glukoz yükü sonrası fNIRS PFC aktivasyonu; insulin duyarlılık indeksiyle ilişki |
| **33375315** | **İNSAN** | Obezite ve binge-eating bozukluğunda fNIRS PFC hipoaktivitesi, yemeğe özgü sinyal |
| **42483644** | **İNSAN, n=60** | Aerobik egzersizin tatlılık-iliskili yem tercihine etkisinde PFC HbO aracılığı |
| 39316228 | Derleme | Binge eating'de reward hipersensitivitesi ve inhibisyon kontrolü |
| 39198481 | **İNSAN, n=15** | fNIRS nörofeedback ile dlPFC ve kortiko-striatal bağlantı değişimi |

fNIRS derecesi **4 → 9** çıktı.

## 2. Denetimin tamamlanması

Bu turdan sonra grafiğin **en seyrek mekanizma düğümü derece 5** — yani 4. derece düğüm kalmadı. VA137'de önerilen ve VA138–VA142'de dört kez uygulanan düşük-derece denetimi kendi tamamlanma koşuluna ulaştı:

| Tur | Hedef | Sonuç |
|---|---|---|
| VA138 | NOX4 | 1 → 7 |
| VA139 | CB1, fNIRS | 3 → 6, 2 → 4 |
| VA140 | SREBP-1c, ACC | 3 → 5, 3 → 7 |
| VA141 | STAT3, ürik asit | 4 → 5, 4 → 6 |
| VA142 | MRS, NG2 | 4 → 9, 4 → 5 |
| VA143 | fNIRS | 4 → 9 |

Yöntem çalıştı ama verim azalarak sona erdi; bu, bir sonraki turda **yeni bir keşif kuralı** gerektiğini gösteriyor (sabit eşik artık hiçbir düğümü seçmiyor).

## 3. Graf ve matris v79

| Ölçü | VA142 | VA143 |
|---|---|---|
| Kenar | 747 | **756** (+9) |
| Düğüm | 381 | **386** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 35279.9 > leptin 14842.4 > hipotalamus 14268.3 > **iştah 12140.6** > POMC-AgRP 10435.4 > iddia2263 6908.1. İştah, POMC-AgRP'yi 1705 puan geçti.

## 4. Dürüst kısıt

- 4/5 kayıt insan; ancak hiçbiri fruktoz kolunu içermiyor — fNIRS literatürü glukoz/tatlılık üzerinden.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Özyinelemeli denetim, tanımlanabilir bir durma koşuluyla sona erdi: artık derece-4 düğüm yok. Bu, "sonsuz bağlanma" görevinde nadiren görülen bir şey — **yöntemin kendi sınırını ve tamamlanmasını raporlayabilmesi**. Sonraki turlar aynı kuralı uygulayarak hiçbir şey seçemeyecek; yeni bir keşif ilkesi (örneğin "en yüksek dereceli düğümün en zayıf kenarı" veya "çelişkili kenarlar") gerekli.

## 6. VA44 → VA143 zinciri

VA44–VA142 → **VA143: son derece-4 düğüm fNIRS bağlandı; düşük-derece denetimi tamamlandı; 756 kenar/386 düğüm; matris v79**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va143_fnirs_son.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
