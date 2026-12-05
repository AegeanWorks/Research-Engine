# VA373 — ChREBP kaynakça çeşitlendi (62. tur); matris v309

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; damar kapsamı, cinsiyete özgü programlama ve fruktoz-bağımsız aktivasyon ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA372-kanonik-v297.csv dosyasından sıfırdan hesaplandı. 40-kaynak katmanında **ChREBP** (77 kenar) vardı; hedef ChREBP seçildi (alfabetik ilk; son doğrudan hedef VA355'te 37→40 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va373.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42371657** (2026, Diabetes) | VSMC + diyabetik fare aortası | ChREBP → TXNIP → AKT baskısı/senesans; aorta TXNIP KO sertlik/plağı **azalttı**. |
| **42393025** (2026, Nutr Diabetes) | Baba folat eksikliği, F2 yavrular | Chrebp/Srebf1c yükseldi, steatoz ve ER stresi; erkeklerde daha şiddetli. |
| **41423081** (2026, Mol Metab) | Aldob KO sıçan, fruktozsuz diyet | Açlıkla ChREBP aktivasyonu, DNL artışı; ACC/DGAT2 inhibitörleri **azalttı**. |

Sonuç: farklı kaynak **40 → 43**; 12 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `ChREBP+KO+fructose+mice+liver`, `ChREBP+obesity+human+adipose`, `ChREBP+HFD+lipogenesis+KO`; ek kompartman ve K5 dispensable/no-effect/deletion sorguları.
- **42356398** ChREBP'in kas tipi değişimi için gerekli olmadığını verdi (zaten grafikte).
- **41408829** BAT fruktoz alımının ChREBP'den bağımsız olduğunu gösterdi (zaten grafikte).
- **41423081** fruktozsuz diyette ChREBP aktivasyonunu ve inhibitör onarımını kaydetti → karşı-yön.
- 41973151, 43024666, 42119922, 42626966, 43027706, 41373820 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Damar:** 42371657 ChREBP/TXNIP/AKT eksenini vasküler senesansa bağladı → damar kapsamı, karşı-yön (TXNIP KO koruyucu).
- **DNL:** 42393025 baba folat programlamasında Chrebp/Srebf1c ve steatozu verdi → DNL köprüsü.
- **Fruktoz-bağımsız:** 41423081 Aldob KO'da fruktoz alınmadan ChREBP aktivasyonunu gösterdi → DNL/fruktoz köprüsü, kapsam açıkça sınırlandırıldı.
- **Beşli açık:** insan+hipotalamus+ChREBP+fruktoz+iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (TXNIP KO koruması; fruktoz-bağımsız aktivasyon; inhibitör onarımı) |
| Ö3 — beşli açık | **Tuttu** (merkezi ölçüm yok) |
| Ö4 — karaciğer/adipoz hayvan | **Kısmen tuttu** (karaciğer/damar; adipoz bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

Fare/sıçan damar ve karaciğer modelleri; §A.4 korundu. TXNIP susturması ve ACC/DGAT2 inhibitörleri deneysel uygulamalardır, öneri değil; 41423081 fruktoz alımı olmadan ChREBP aktivasyonunu gösterir, fruktoz maruziyeti iddiası değildir. Ledger'a yazılmadı.

## 7. Graf ve matris v309

| Ölçü | VA372 | VA373 |
|---|---|---|
| Kenar | 2665 | **2677** (+12) |
| Düğüm | 1098 | **1101** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 223120.1 > iştah 144968.0 > hipotalamus 106670.9 > inflamasyon 53954.2 > leptin 52773.8 > CBF 38986.9.

## 8. AIKit iç-işleyiş bulgusu

206 uygulamanın ardından rule 7, ChREBP'i tek bir 'fruktozla aktive olan lipogenez faktörü' anlatısından çıkarıyor: damar senesansını TXNIP üzerinden sürüklüyor, baba folat eksikliğiyle programlanıyor ve fruktozsuz koşulu bile açlıkta aktive oluyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA373 zinciri

VA44–VA372 → **VA373: ChREBP 40→43 kaynağa çıkarıldı (vasküler TXNIP karşı-yönü, folat programlaması, fruktoz-bağımsız aktivasyon; DNL/fruktoz köprüleri); 2677 kenar/1101 düğüm; matris v309**. 40-kaynak katmanında 3 düğüm kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va373_chrebp_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
