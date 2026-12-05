# VA343 — FGF21 kaynakça çeşitlendi (32. tur); matris v279

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; FGF21 nötralizasyonu, yüksek protein senesansı ve doku özgül kurtarma ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA342-kanonik-v267.csv dosyasından sıfırdan hesaplandı. 35-kaynak katmanında **FGF21** (60 kenar) vardı; hedef FGF21 seçildi (alfabetik ilk; son doğrudan hedef VA324'te 32→35 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va343.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42100018** (2026, Food Sci Nutr) | HepG2 + HFD fare, pachymic acid | FGF21/FGFR1 arttı, p38MAPK azaldı; FGF21 nötralizasyonu etkiyi **geri aldı**. |
| **42664385** (2026, J Physiol) | Fgf21/Klb KO, protein kısıtlaması | Adipoz FGF21-KLB anti-senesans için gerekli; yüksek protein senesansı **artırdı**, FGF21 iyileştirdi. |
| **42419174** (2026, Redox Biol) | Olanzapin, hipotalamik JNK1 | FGF21 artışı kası korudu **ama** karaciğeri korumadı; PTP1B KO tüm hasarı önledi. |

Sonuç: farklı kaynak **35 → 38**; 12 kenar eklendi.

## 3. K5 — aleyhte arama

Yedi ayrı sorgu: `FGF21+KO+obesity+energy expenditure+mice`, `FGF21+not+weight loss+human trial`, `FGF21+fructose+liver+mice`, FGF21 KO cold/administration/resistance aramaları.
- **42100018** FGF21 nötralizasyonunun farmakolojik etkiyi silmesini kaydetti → karşı-yön.
- **42664385** yüksek proteinin adiposit senesansını artırdığını verdi → karşı-yön.
- **42419174** FGF21'in yalnızca kası koruduğunu gösterdi → doku özgüllüğü.
- 43056432, 42957849, 42461584, 41538425, 42570698, 41638650, 41920739 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Karaciğer:** 42100018 FGF21/FGFR1→p38MAPK eksenini yağ birikimine bağladı → `mek:DNL` köprüsü.
- **Adipoz:** 42664385 FGF21-KLB'yı AMPK/NAD+ üzerinden anti-senesansa bağladı → `mek:AMPK` köprüsü.
- **Hipotalamus:** 42419174 JNK1→vagus→karaciğer FGF21 hattını insülin direncine bağladı → `mek:hipotalamus` köprüsü; fruktoz/iştah/leptin ölçülmedi.
- **Beşli açık:** insan hepatoma hücresi ve fare karaciğer/adipoz/hipotalamus; fruktoz aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (nötralizasyon; yüksek protein; doku özgül kurtarma) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/leptin/iştah bir arada yok) |
| Ö4 — karaciğer/adipoz/klinik | **Kısmen tuttu** (karaciğer/adipoz/hipotalamus; klinik kohort bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 7'si zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan hepatoma hücreleri ve fare modelleri; §A.4 korundu. Pachymic acid, genetik KO ve olanzapin deneysel uygulamalardır, öneri değil; 42419174 olanzapin modelidir, klinik öneri taşımaz. Ledger'a yazılmadı.

## 7. Graf ve matris v279

| Ölçü | VA342 | VA343 |
|---|---|---|
| Kenar | 2294 | **2306** (+12) |
| Düğüm | 1008 | **1011** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 191141.9 > iştah 117951.2 > hipotalamus 91430.7 > leptin 49304.3 > inflamasyon 43024.0 > CBF 32808.1.

## 8. AIKit iç-işleyiş bulgusu

176 uygulamanın ardından rule 7, FGF21'i tek bir 'karaciğerden gelen faydalı hormon' anlatısından çıkarıyor: nötralize edilince etki kayboluyor, yüksek protein ters yönde senesans yaratıyor ve aynı hormon hipotalamik hasarda kası kurtarıp karaciğeri kurtaramıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA343 zinciri

VA44–VA342 → **VA343: FGF21 35→38 kaynağa çıkarıldı (nötralizasyon, yüksek protein senesansı, doku özgül kurtarma; DNL/AMPK/hipotalamus köprüleri); 2306 kenar/1011 düğüm; matris v279**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va343_fgf21_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
