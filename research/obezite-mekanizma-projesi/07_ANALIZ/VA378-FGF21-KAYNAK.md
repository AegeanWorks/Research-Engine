# VA378 — FGF21 kaynakça çeşitlendi (67. tur); matris v314

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; FGF21-bağımsız adaptasyon, kısmi COX-2 kurtarma ve KO ile kaybolan fayda ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA377-kanonik-v302.csv dosyasından sıfırdan hesaplandı. 41-kaynak katmanında **FGF21** (79 kenar) vardı; hedef FGF21 seçildi (alfabetik ilk; son doğrudan hedef VA361'de 38→41 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va378.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **43052271** (2026, npj Aging) | Yaşlı fare, düşük protein, Fgf21 KO | Uyumların bir kısmı FGF21'den **bağımsız**; ATP sentez imzası KO'da yok. |
| **42746104** (2026, MedComm) | MASLD fare + insan biyopsi | FGF21-PPARα COX-2'yi bastırdı; COX-2 inhibitörü fibrozu **geri çevirmedi**. |
| **42645205** (2026, Cells) | Post-MI fare, empagliflozin | Fayda BDH1 KO ve FGF21 KO'da **tamamen kayboldu**. |

Sonuç: farklı kaynak **41 → 44**; 13 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `FGF21+human+obesity+liver fat+trial`, `FGF21+KO+fructose+mice`, `FGF21+adipose+insulin+cohort`; K5 not-required/no-effect/independent sorguları.
- **43052271** düşük protein adaptasyonlarının FGF21'den bağımsız kısmını verdi → `MEASUREMENT_ABSENT`.
- **42746104** COX-2 inhibisyonunun yalnızca kısmi koruma sağladığını kaydetti → `PARTIAL_MEASUREMENT`.
- **42645205** genetik KO'ların ilaç faydasını ortadan kaldırdığını gösterdi → karşı-yön.
- 42664385, 42045447, 42903659 zaten grafikte; derlemeler/önbaskılar elendi.

## 4. Kopru ve sınırlar

- **Bağımsızlık:** 43052271 karaciğer transkriptomunda FGF21'e bağlı ve bağlı olmayan programları ayırdı → DNL köprüsü.
- **İltihap:** 42746104 FGF21-PPARα-COX-2 eksenini arahidonik asit metabolizmasına bağladı → iltihap/DNL köprüleri.
- **Kalp:** 42645205 hepatik FGF21 ve kardiyomit keton oksidasyonunun SGLT2 faydası için gerekli olduğunu verdi → kapsam sınırı.
- **Beşli açık:** insan+hipotalamus+FGF21+fruktoz+iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (FGF21-bağımsızlık; kısmi COX-2 kurtarma; KO ile kaybolan fayda) |
| Ö3 — beşli açık | **Tuttu** (merkezi ölçüm yok) |
| Ö4 — karaciğer/adipoz/plazma | **Kısmen tuttu** (karaciğer/kalp; adipoz bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

Fare KO/AAV modelleri ve insan MASLD/iPSC örnekleri; §A.4 korundu. Empagliflozin ve AAV-FGF21 deneysel uygulamalardır, öneri değil; COX-2 inhibitörünün fibrozu çevirmemesi ve FGF21-bağımsız programlar açıkça belirtildi. Ledger'a yazılmadı.

## 7. Graf ve matris v314

| Ölçü | VA377 | VA378 |
|---|---|---|
| Kenar | 2732 | **2745** (+13) |
| Düğüm | 1113 | **1116** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 228773.5 > iştah 148485.3 > hipotalamus 107664.3 > inflamasyon 55111.0 > leptin 53671.7 > CBF 39892.5.

## 8. AIKit iç-işleyiş bulgusu

211 uygulamanın ardından rule 7, FGF21'i tek bir 'metabolik fayda hormonu' anlatısından çıkarıyor: düşük protein programlarının bir bölümü FGF21'siz de oluşuyor, COX-2 bloke etmek FGF21'in tüm etkilerini vermiyor ve kalp koruması FGF21/geton oksidasyonu olmadan çöküyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA378 zinciri

VA44–VA377 → **VA378: FGF21 41→44 kaynağa çıkarıldı (FGF21-bağımsız adaptasyon, kısmi COX-2 kurtarma, KO ile kaybolan kardiyak fayda; DNL/iltihap köprüleri); 2745 kenar/1116 düğüm; matris v314**. 41-kaynak katmanında 4 düğüm kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va378_fgf21_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
