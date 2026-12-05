# VA289 — NG2-glia kaynakça çeşitlendi (7. tur); matris v225

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; metabolik katman, GABA düzenlemesi ve bölgesel sinaptik fark ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA288-kanonik-v213.csv dosyasından sıfırdan hesaplandı. 26-kaynak katmanında **NG2_glia** (37 kenar) vardı; hedef NG2_glia seçildi (son doğrudan hedef VA272'de 23→26 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va289.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42062598** (2026, Nat Neurosci) | Fare OPC glukoz/ACLY | Bölgesel glukoz dalgalanmaları OPC proliferasyonunu ACLY/histon asetilasyonuyla düzenledi; Acly silinmesi OPC sayısını azalttı **ama** OL farklılaşması telafi ile sürdü. |
| **42185310** (2026, Nat Commun) | Fare medial amigdala NG2 glia | Gad1+ NG2 glia GABA'sı empati-benzeri davranışı baskıladı; NG2 ablasyonu/Gad1 KO inhibe edici iletimi azaltıp allogrooming'i **artırdı**. |
| **41331743** (2026, Glia) | Fare hipokampus/serebellum NG2 glia | AMPAR'lar bölgeye göre farklı: hipokampusta küçük, serebellumda büyük EPSC; Ca²⁺-geçirgen altbirim ve çoklu vezikül salımı farkı. |

Sonuç: farklı kaynak **26 → 29**; 8 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `NG2 glia+obesity/HFD 2024-2026`, `OPC+inflammation+metabolic`, `NG2-glia+leptin/insulin`, `OPC+not+differentiation`.
- **42062598** Acly kaybında farklılaşmanın telafi ile sürdüğünü bildirdi → `MEASUREMENT_ABSENT`.
- **42185310** NG2 ablasyonunun davranışı artırdığını gösterdi → koruyucu/karşı-yön.
- 42773558, 42742406, 41331284, 41801572, 38802591, 39043444, 37686294, 39325695, 41957643 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Metabolik katman:** 42062598 glukozun OPC proliferasyonunu ACLY üzerinden düzenlediğini gösterdi → `PARTIAL_MEASUREMENT`; farklılaşmanın telafi ile sürmesi ayrı `MEASUREMENT_ABSENT`. Glukoz, fruktoz değil.
- **GABA düzenlemesi:** 42185310 NG2 glia GABA'sının davranışı baskıladığını kaydetti → tek yönlü 'NG2 zararlı' anlatısına karşı kayıt.
- **Hipokampus köprüsü:** 41331743 aynı NG2 hücrelerinde hipokampal AMPAR sinyal iletimini ölçtü → `mek:hipokampus` köprüsü.
- **Beşli açık:** fare modelleri, glukoz ölçümü var ama fruktoz yok; insan + hipotalamus + NG2 + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (farklılaşma telafi edildi; ablasyon davranışı artırdı) |
| Ö3 — beşli açık | **Tuttu** (fruktoz yok) |
| Ö4 — MS/tümör/hipokampus | **Kısmen tuttu** (hipokampus ölçüldü; MS/tümör bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 8 adayın 8'i EPMC'de doğrulandı; 9'u zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare modelleri ve ex-vivo sinaptik kayıtlar; §A.4 korundu. Glukoz manipülasyonu fruktoz maruziyeti değildir; merkezi fruktoz iddiası bu kayıtlara aktarılmadı. Ledger'a yazılmadı.

## 7. Graf ve matris v225

| Ölçü | VA288 | VA289 |
|---|---|---|
| Kenar | 1696 | **1704** (+8) |
| Düğüm | 846 | **849** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 144318.4 > iştah 77643.9 > hipotalamus 64666.8 > leptin 41965.0 > inflamasyon 28611.6 > POMC-AgRP 26218.1.

## 8. AIKit iç-işleyiş bulgusu

122 uygulamanın ardından rule 7, NG2-glia'yı üç katmanda ayırıyor: glukoz–ACLY ile proliferasyon ama telafi ile korunan farklılaşma, Gad1⁺ NG2 glia GABA'sının davranışı baskılaması ve hipokampus/serebellum arasındaki AMPAR farkı. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA289 zinciri

VA44–VA288 → **VA289: NG2-glia 26→29 kaynağa çıkarıldı (glukoz–ACLY proliferasyonu, GABA ile davranış baskısı, bölgesel AMPAR farkı ve hipokampus köprüsü); 1704 kenar/849 düğüm; matris v225**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va289_ng2_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
