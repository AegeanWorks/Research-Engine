# VA199 — ChREBP kaynakça çeşitlendi (3. tur); matris v135

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; bioinformatik aday, in vitro doğrulanmayabilir.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:ChREBP` tek 12-kaynaklı düğümdü. EPMC HTTPS GET ile core abstract doğrulaması, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **41373582** | **İnsan, n=55** | MLXIPL/PPARA/FGF21 ekspresyonu karaciğer + subkutan + omental yağ biyopsilerinde; MHO/MUL/MUO/MHL grupları |
| **42119922** | Fare + hücre | ChREBP bioinformatikte **potansiyel koregülatör** bulundu, ama in vitro **Bmal1, ChREBP değil** kolesterol birikimini düzenliyor |
| **40076869** | Fare L-ChREBP-KO | HFD **12/24/48 hafta**; karaciğer ChREBP silinmesi hepatokarsinogenezi **bozuyor**, zamana bağlı |

Sonuç: farklı kaynak sayısı **12 → 15**; 5 kenar eklendi.

## 2. Aday ile doğrulama ayrımı

42119922 bu turun en öğretici kaydı: ChREBP, transkriptomik analizde "potansiyel koregülatör" olarak öne çıkıyor ama hedefe yönelik in vitro deneyde **Bmal1** düzenleyici, ChREBP değil. Yani hesaplamalı adaylık ile deneysel doğrulama aynı şey değil. `PARTIAL_MEASUREMENT` olarak kaydedildi.

40076869 ise ChREBP'nin karaciğer kanserindeki rolünü gösteriyor (silinmesi HCC'yi azaltıyor) — düğümün artık karaciğer–böbrek–kalp–kanser eksenlerine yayıldığını bir kez daha teyit ediyor. 12/24/48 hafta tasarımı `TEMPORAL_CONTEXT` kenarı kazandırdı.

## 3. Dürüst kısıt

- 41373582 insan ama biyopsi bazlı keşifsel korelasyon; nedensel değil.
- 42119922 ve 40076869 hayvan/hücre; fruktoz yüklemesi sınırlı.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v135

| Ölçü | VA198 | VA199 |
|---|---|---|
| Kenar | 1081 | **1086** (+5) |
| Düğüm | 576 | **579** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 78606.8 > iştah 35841.4 > hipotalamus 30620.0 > leptin 23041.8 > POMC-AgRP 16434.1 > inflamasyon 13665.1.

## 5. AIKit iç-işleyiş bulgusu

Bu tur, rule 7'ye eklenen bir kaynağın **kanıtın gücünü değil, kanıtın statüsünü** değiştirebileceğini gösterdi: bioinformatik aday → deneysel doğrulama farkı. Graf bunu `PARTIAL_MEASUREMENT` ile ayırıyor. 32 uygulama sonra kuralın olgunluğu, eklenen kayıtların tipini de sorgulamakta: sadece "kaç kaynak?" değil, "bu kaynak ne tür bir iddia taşıyor?" sorusu.

## 6. VA44 → VA199 zinciri

VA44–VA198 → **VA199: ChREBP 12→15 kaynağa çıkarıldı (insan MASLD biyopsileri, aday-vs-doğrulama ayrımı, zamana bağlı HCC); 1086 kenar/579 düğüm; matris v135**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va199_chrebp_kaynak3.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
