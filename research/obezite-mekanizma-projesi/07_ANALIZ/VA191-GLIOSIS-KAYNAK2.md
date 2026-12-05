# VA191 — Hipotalamik gliosis yeniden kaynakça çeşitlendi; matris v127

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; aynı kohorttan iki makale bağımsız kanıt değil.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:hipotalamik_gliosis` 10 kaynaklı en düşük hedefti. EPMC HTTPS GET ile core abstract doğrulaması, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **30460775** | **İnsan, n=41 erkek** | MBH T2 rahatlama süresi (gliosis) ile testosteron **negatif**, visseral yağ ile **pozitif** ilişki |
| **30967608** | **İnsan, ikizler** | MBH T2 gliosis ve genetik geçmiş, yemek sonrası saliens ağ bağlantısını etkiliyor |
| **41242536** | Fare + insan hücre | Beyin-geçen NLRP3 inhibitörü VTX3232, mikroglia iltihabını baskılıyor, kilo/glukozu düşürüyor |

Sonuç: farklı kaynak sayısı **10 → 13**; 3 kenar eklendi.

## 2. Bağımsızlık uyarısı

30460775 ve 30967608 muhtemelen **aynı ikiz kohortundan** (her ikisi de MBH T2 ölçümü, ikiz çiftleri, benzer yazar grubu). İki ayrı PMID olmaları kaynak sayısını 2 artırsa da, istatistiksel bağımsızlıkları şüpheli. Kaynak kimlikleri korundu ve `VA191-yapi.csv` içinde bu uyarı kaydedildi — "13 farklı kaynak" ifadesi burada **13 farklı makale** anlamına geliyor, 13 bağımsız örneklem anlamına değil.

## 3. Dürüst kısıt

- 41242536 ilaç mekanizması; §A.4 uyarınca tedavi önerisi değil.
- 30460775 testosteron/yağ ilişkisi; fruktoz maruziyeti yok.
- 30967608 yemek sonrası fMRI; gliosis dolaylı ölçüm (T2).
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v127

| Ölçü | VA190 | VA191 |
|---|---|---|
| Kenar | 1049 | **1052** (+3) |
| Düğüm | 552 | **555** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 72651.7 > iştah 33449.7 > hipotalamus 27032.6 > leptin 22074.4 > POMC-AgRP 15736.7 > inflamasyon 12631.5.

## 5. AIKit iç-işleyiş bulgusu

Bu tur, rule 7'nin temel ölçüsü olan "farklı kaynak sayısı"nın bir sınırını gösterdi: iki makale aynı örneklemden üretilebilir. Kaynak kimliği (PMID) **bağımsızlık** garantisi değil; yalnızca **yayın kimliği** garantisi. Graf, PMID'leri ayrı tutarak şeffaflığı koruyor ama analiz yapan kişi, yakın kohortları tespit edip uyarıyı kaydetmek zorunda. Otomasyon bunu yapamaz; bu bir yargı gerektirir.

## 6. VA44 → VA191 zinciri

VA44–VA190 → **VA191: hipotalamik gliosis 10→13 makaleye çıkarıldı (iki insan MBH-T2, mikroglial NLRP3); olası ortak kohort uyarısı kaydedildi; 1052 kenar/555 düğüm; matris v127**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va191_gliosis_kaynak2.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
