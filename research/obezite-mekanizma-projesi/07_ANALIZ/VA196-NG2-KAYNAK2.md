# VA196 — NG2-glia kaynakça çeşitlendi; matris v132

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; AMPK'nın BLOKE edilmesi de gerekli olabilir.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:NG2_glia` 11 kaynaklı (10 hakemli + 1 preprint) son düğümdü. EPMC HTTPS GET ile core abstract doğrulaması, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **41125938** | Fare/sıçan OPC | **ALDOC asetilasyonu**, düşük glukoz kaynaklı AMPK aktivasyonunu **bloke ediyor**; bu blokaj OPC proliferasyonu ve remiyelinasyon için **gerekli** |
| **42839016** | **İnsan, 3 hasta** + fare | MSL2/H3K4me3 OPC hücre döngüsünü koruyor; varyantlar beyaz madde defekti yapıyor |
| **43016522** | Fare | BMP ve Wnt **karşı yönlü** sinyalleri OPC'yi astrosit-benzeri fenotipe geçiriyor |

Sonuç: farklı kaynak sayısı **11 → 14**; 4 kenar eklendi.

## 2. AMPK'ya üçüncü karşı kanıt

41125938, OPC'lerde AMPK aktivasyonunun **bloke edilmesinin** gerektiğini gösteriyor — yani "AMPK aktivasyonu iyidir" varsayımına karşı üçüncü kayıt:

- **VA182**: fruktoz modelinde p-AMPK koruyucu
- **VA190**: PRKAG2'de kronik AMPK aktivasyonu patolojik
- **VA196 (bu tur)**: OPC'de AMPK blokajı farklılaşma için gerekli

Üç kayıt, üç farklı bağlam. Bu yüzden yeni kayıt hem NG2-glia düğümüne mekanizma kenarı hem de **AMPK düğümüne `PARTIAL_MEASUREMENT`** olarak eklendi. Tek bir "AMPK iyi/kötü" özeti artık imkânsız; graf bağlama özgü üç ayrı kayıt tutuyor.

## 3. Dürüst kısıt

- 41125938 hayvan OPC; insan kanıtı yok.
- 42839016 üç hasta + fare; nadir nörogelişimsel bozukluk, fruktoz değil.
- 43016522 fare, hasar sonrası fenotip; metabolik değil.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v132

| Ölçü | VA195 | VA196 |
|---|---|---|
| Kenar | 1068 | **1072** (+4) |
| Düğüm | 567 | **570** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 76260.7 > iştah 35300.5 > hipotalamus 29545.2 > leptin 22660.3 > POMC-AgRP 16160.2 > inflamasyon 12998.6.

## 5. AIKit iç-işleyiş bulgusu

Bu tur, kaynak eklemenin **başka bir düğümün iddiasını da değiştirebileceğini** gösterdi: NG2-glia için aranan kayıt, AMPK düğümüne karşı kanıt olarak da kaydedildi. Kural yerel bir düğümü hedefliyor ama etkisi küresel — bir düğümün kaynak sayısını artırırken komşu bir düğümün anlamını da güncelleyebiliyor. Graf bunu kayıt düzeyinde iki ayrı kenarla yapıyor; tek yönlü "hedef düğüme ekle" mantığı yetmezdi.

## 6. VA44 → VA196 zinciri

VA44–VA195 → **VA196: NG2-glia 11→14 kaynağa çıkarıldı (OPC glukoz algılama/AMPK bloğu, MSL2 insan varyantları, BMP/Wnt fenotip geçişi); AMPK'ya üçüncü karşı kanıt eklendi; 1072 kenar/570 düğüm; matris v132**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va196_ng2_kaynak2.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
