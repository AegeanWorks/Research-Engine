# VA377 — CB1 kaynakça çeşitlendi (66. tur); matris v313

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; performans karşı-yönü, antagonist null'u ve abstract belirsizliği ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA376-kanonik-v301.csv dosyasından sıfırdan hesaplandı. 41-kaynak katmanında **CB1** (82 kenar) vardı; hedef CB1 seçildi (alfabetik ilk; son doğrudan hedef VA359'te 38→41 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va377.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **43093355** (2026, Pharmaceuticals) | Yaşlı sıçan, THCA ekstresi | Kilo kaybı azaldı, nöroinflamasyon stabilize **AMA** dayanıklılık düştü. |
| **42110069** (2026, Cureus) | Sıçan MCAO + OGD/R, propofol | İnfarkt azaldı; CB1 antagonisti korumayı **ortadan kaldırdı**. |
| **41406822** (2026, Poult Sci) | Tavuk ICV LEAP-2 | Yeme azaldı **AMA** CB1 etkileşimi core abstract'te yok. |

Sonuç: farklı kaynak **41 → 44**; 14 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `CB1 KO+obesity+food intake+mice`, `CB1 antagonist+human trial+weight`, `endocannabinoid+adipose+insulin+mice`; K5 no-effect/not-effective/no-difference sorguları.
- **42110069** CB1 antagonistinin koruyuculuğu bozduğunu verdi → karşı-yön.
- **43093355** metabolik korumaya karşın performans düşüşünü kaydetti → karşı-yön.
- **41406822** LEAP-2 hipofajisi ölçtü ama CB1 özgül sonucu abstractte yer almadı → `MEASUREMENT_ABSENT`.
- 42004545, 40777046, 41751183, 42921228, 42272837, 41867680, 42113966, 42662580, 42965085 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **THCA:** 43093355 kilo ve nöroinflamasyon stabilitesini dayanıklılık kaybıyla birlikte verdi → astrosit/mikroglia/hipokampus köprüleri.
- **İskemi:** 42110069 CB1 sinyalinin propofol nörokoruması için gerekli olduğunu gösterdi → CBF köprüsü (inme kapsamı).
- **LEAP-2:** 41406822 yeme azalmasını ölçtü; CB1 atfetmesi yapılamadı → iştah köprüsü + `MEASUREMENT_ABSENT`.
- **Beşli açık:** sıçan/tavuk; insan+hipotalamus+CB1+fruktoz+iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (performans düşüşü; antagonist korumayı bozdu; CB1 atfedilemez) |
| Ö3 — beşli açık | **Tuttu** (insan ölçümü yok) |
| Ö4 — merkezi/adipoz/klinik | **Kısmen tuttu** (merkezi/sıçan; klinik kohort bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

Sıçan ve tavuk modelleri; §A.4 korundu. THCA, propofol ve ICV peptit deneysel uygulamalardır, öneri değil; 41406822'nin core abstract'i kesik olduğu için CB1 özgül sonuç iddia edilmedi. Ledger'a yazılmadı.

## 7. Graf ve matris v313

| Ölçü | VA376 | VA377 |
|---|---|---|
| Kenar | 2718 | **2732** (+14) |
| Düğüm | 1110 | **1113** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 228081.2 > iştah 147821.1 > hipotalamus 107425.7 > inflamasyon 54273.6 > leptin 53592.9 > CBF 39696.1.

## 8. AIKit iç-işleyiş bulgusu

210 uygulamanın ardından rule 7, CB1'i tek bir 'iştah artırıcı reseptör' anlatısından çıkarıyor: kronik kannabinoid koruma ile performans kaybı arasında bölünüyor, iskemik koruma CB1 sinyaline bağımlı çıkıyor ve tavuk hipofajisinde CB1 özgül kanıt abstractte bulunmuyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA377 zinciri

VA44–VA376 → **VA377: CB1 41→44 kaynağa çıkarıldı (THCA karşı-yönü, CB1 antagonist null'u, LEAP-2 CB1 belirsizliği; astrosit/mikroglia/hipokampus/CBF/iştah köprüleri); 2732 kenar/1113 düğüm; matris v313**. 41-kaynak katmanında 7 düğüm kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va377_cb1_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
