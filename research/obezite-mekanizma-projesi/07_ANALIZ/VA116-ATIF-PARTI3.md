# VA116 — Atıf katmanı 3. parti: insan beyin görüntüleme ağırlığı; hipotalamus leptini geçti; matris v52

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; doğrulanmayan esere kenar eklenmez.

## 1. Üçüncü doğrulama partisi

VA114'ten sonra 29 ilgili, doğrulanmamış, PMID'li atıf eseri kalmıştı. Bunlardan **14'ü** Europe PMC core abstract ile doğrulandı; yalnızca bunlar grafe bağlandı (**23 kenar, 14 yeni düğüm**). Yeni mekanizma düğümü yok — hepsi mevcut düğümlere bağlandı.

## 2. Bu partinin ağırlığı: insan beyni

| PMID | Ölçüm | Bağlantı |
|---|---|---|
| 28911135 | insan fMRI, görsel food-cue; hipotalamus + reward bölgeleri, menstrüal siklus | fMRI_food_cue, hipotalamus, iştah |
| 29723574 | insan **resting-state fMRI**, 36 sa açlık vs tokluk + 75 g oral glukoz | RS_fMRI, iştah |
| 34225957 | insan hipotalamik RSFC derlemesi; açlıkta hipotalamus RSFC artışı | RS_fMRI, hipotalamus |
| 33484819 | ergen insan, task + rest fMRI food reward; açlıkta insula/NAc bağlantısı | fMRI_food_cue, RS_fMRI, iştah |
| 26653329 | insan, yemek görünümü → iştah + frontal pole **CBF** | CBF, iştah |

Ayrıca 5 derleme (28592611, 33499690, 28383298, 33212947, 29452266), 1 hipotez modeli (31540873: ABD obezitesinde gecikmeli şeker etkisi), 1 hayvan çalışması (37442219: farelerde fruktoz → gut disbiyozu + iltihap) ve 1 iştah anketi (30987278) bağlandı.

⚠ Bunların hiçbiri VA110'un dört koşullu protokolü değil; CNS ölçümü var Ama fruktoz + uzun leptin + iştah aynı protokolde yok.

## 3. Merkezîlikte ilk sıra değişimi

| Düğüm | VA115 | VA116 |
|---|---|---|
| fruktoz | 12978.2 | **14847.2** |
| **hipotalamus** | 6927.0 | **7692.5** ↑ |
| leptin | 7253.1 | 7618.7 |
| POMC-AgRP | 6105.3 | 6481.9 |

**Hipotalamus, leptin'i ilk kez geçti.** Bu, atıf katmanının 3. partisiyle eklenen insan görüntüleme kayıtlarının doğrudan sonucu: CNS düğümü artık ağın leptin'den daha merkezî. Yorum: kanıt ağı gittikçe "fruktoz → beyin" eksenine ağırlık kazanıyor; hormon kolu ise ölçüm penceresi sorunu yüzünden geride kalıyor (VA109).

## 4. Graf ve matris v52

| Ölçü | VA115 | VA116 |
|---|---|---|
| Kenar | 412 | **435** (+23) |
| Düğüm | 241 | **255** |
| Bileşen | 1 | 1 (korundu) |

## 5. Dürüst kısıt

- 14 eser core **abstract** düzeyinde doğrulandı; tam metin değil.
- 29 adayın 15'i hâlâ doğrulanmamış; grafe bağlanmadı — yokluk kanıtı değil.
- Hipotalamus'un leptin'i geçmesi bir **ağ topolojisi** sonucudur; biyolojik önem sırası değildir.
- §A.4 korundu; ledger'a yazılmadı.

## 6. VA44 → VA116 zinciri

VA44–VA115 → **VA116: atıf katmanı 3. partisi — 14 yeni doğrulama, 8 insan beyin görüntüleme kaydı; hipotalamus leptin'i ilk kez geçti; 435 kenar/255 düğüm; matris v52**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va116_citing_batch3.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (VA111 ham JSON'u girdi olarak saklanır).
