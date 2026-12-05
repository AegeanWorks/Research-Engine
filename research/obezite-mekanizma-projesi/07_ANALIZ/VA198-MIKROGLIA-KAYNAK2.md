# VA198 — Mikroglia kaynakça çeşitlendi; matris v134

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; mikroglia bazen obezliğe KARŞI koruyucu.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:mikroglia` 12 kaynaklı en düşük gruptaydı. EPMC HTTPS GET ile core abstract doğrulaması, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **42907441** | Fare | Mikroglial **CK2–ASC–NLRP3–IL18** ekseni obezliği **önlüyor**; CK2β silinmesi obezite yapıyor |
| **41013506** | Fare | Mikroglia/makrofaj **TLR4 silinmesi**, diyet obezitesinin nöral etkilerinden koruyor |
| **41676055** | **İnsan, n=29** | Preklinik AD'de **TSPO-PET** mikroglial aktivasyonu artmış, gizli bellek bozulmasıyla ilişkili |

Sonuç: farklı kaynak sayısı **12 → 15**; 4 kenar eklendi.

## 2. Koruyucu mikroglia — karşı kanıt

42907441 ve 41013506, mikroglianın yalnızca "zararlı iltihap hücresi" olmadığını gösteriyor: CK2–NLRP3–IL18 ekseni metabolik homeostazı koruyor, TLR4 silinmesi nöral hasarı azaltıyor. İkisi de `ANIMAL_MECHANISM` + `PARTIAL_MEASUREMENT` olarak kaydedildi — "mikroglia aktivasyonu kötüdür" ifadesi fazla basitleştirici.

Bu, serinin tekrar eden bulgusu: **aynı hücre tipi farklı bağlamda farklı rol oynuyor** (AMPK, CBF, GLP1R devreleri, şimdi mikroglia). Graf tek bir anlatı yerine bağlama özgü kayıtlar tutuyor.

## 3. Dürüst kısıt

- 42907441 ve 41013506 hayvan; fruktoz değil genel diyet obezitesi.
- 41676055 insan ama Alzheimer spektrumu; metabolik sendrom değil, n=29 keşifsel.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v134

| Ölçü | VA197 | VA198 |
|---|---|---|
| Kenar | 1077 | **1081** (+4) |
| Düğüm | 573 | **576** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 77263.5 > iştah 35626.0 > hipotalamus 30536.6 > leptin 22963.1 > POMC-AgRP 16351.4 > inflamasyon 13579.0.

## 5. AIKit iç-işleyiş bulgusu

31 uygulamanın ardından rule 7'nin ürettiği bilginin niteliği netleşti: **derece/tip kuralı, düğümün altındaki farklı mekanizmaları ayırmak için bir araç hâline geldi**. Kaynak sayısı arttıkça graf "daha çok kanıt" değil, "aynı iddianın birden fazla okuması" biriktiriyor. Bu iyi bir şey — ama raporlarda "X kaynak" demek yetmiyor; hangi okumaların eklendiğini söylemek gerekiyor.

## 6. VA44 → VA198 zinciri

VA44–VA197 → **VA198: mikroglia 12→15 kaynağa çıkarıldı (koruyucu CK2/TLR4 mekanizmaları + insan TSPO-PET); 1081 kenar/576 düğüm; matris v134**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va198_mikroglia_kaynak2.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
