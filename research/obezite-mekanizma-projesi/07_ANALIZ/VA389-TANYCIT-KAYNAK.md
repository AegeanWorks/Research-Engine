# VA389 — tanycit kaynakça çeşitlendi (78. tur); matris v325

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; HFD yapısal hasarı, HPT ekseni null'u ve insan transkriptomu ayrı tiplerle tutuldu. 42-kaynak katmanı tamamlandı.

## 1. Denetim ve hedef seçimi

Denetim VA388-kanonik-v313.csv dosyasından sıfırdan hesaplandı. 42-kaynak katmanında yalnızca **tanycit** (89 kenar) kaldı; hedef bu düğüm seçildi (son doğrudan hedef VA371'de 39→42 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va389.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **34360816** (2021, Int J Mol Sci) | 6 hafta HFD fare, median eminence | β2-tanycit ultrastrüktürü bozuldu, lipid damlacıkları/Raman bantları arttı. |
| **43043089** (2026, Thyroid) | Mct8 KO + tanycit gen terapisi | Kortikal T3 düzeldi **AMA** HPT ekseni düzelmedi. |
| **38965316** (2024, Sci Rep) | İnsan embriyonik tanycit scRNA-seq | α→β gelişim yolu, iki β/üç α kümesi (yöntemsel). |

Sonuç: farklı kaynak **42 → 45**; 14 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `tanycyte+HFD+mice+metabolic+gliosis`, `tanycyte+glucagon+glucose+mice`, `tanycyte+insulin+transport+mice`; K5 no-effect/not-changed/no-difference sorguları.
- **43043089** gen terapisinin merkezi tiroid eksenini düzeltmediğini kaydetti → `MEASUREMENT_ABSENT`.
- **34360816** HFD'nin tanycit yapısını bozduğunu verdi → karşı-yön (hasar).
- **38965316** insan tanycit alt tiplerini haritaladı → yöntemsel kapsam.
- 42441404, 42323316, 41807678, 40316705, 42259293, 40507093 zaten grafikte; ön baskılar/derlemeler elendi.

## 4. Kopru ve sınırlar

- **Yapı:** 34360816 HFD'nin median eminence bariyer hücrelerini etkilediğini gösterdi → CVO/BBB/DNL köprüleri.
- **Gen:** 43043089 tanycit hedefli Mct8'in nörolojik bulguları iyileştirdiğini ama ekseni düzeltilmediğini verdi → hipotalamus köprüsü + null.
- **İnsan:** 38965316 embriyonik tanycit heterojenliğini tanımladı → hipotalamus köprüsü (yöntemsel).
- **Beşli açık:** insan+hipotalamus+tanycit+fruktoz+iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (HPT ekseni null'u; HFD hasarı; gen terapisi iyileşmesi) |
| Ö3 — beşli açık | **Tuttu** (merkezi fruktoz ölçümü yok) |
| Ö4 — hayvan hipotalamus/III. ventrikül | **Tuttu** (fare + insan embriyonik doku) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

Fare HFD/gene-terapi modelleri ve insan embriyonik doku; §A.4 korundu. AAV-Mct8 deneysel uygulamadır, öneri değil; insan transkriptomu gelişimsel bir kaynaktır, fizyolojik deney değildir. Ledger'a yazılmadı.

## 7. Graf ve matris v325

| Ölçü | VA388 | VA389 |
|---|---|---|
| Kenar | 2858 | **2872** (+14) |
| Düğüm | 1146 | **1149** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 236296.6 > iştah 158485.4 > hipotalamus 112238.2 > inflamasyon 57761.6 > leptin 54878.9 > CBF 43931.5.

## 8. AIKit iç-işleyiş bulgusu

222 uygulamanın ardından rule 7, tanycit'i tek bir 'kan-beyin bariyeri glukoz sensörü' anlatısından çıkarıyor: HFD bariyer hücresini yapısal olarak bozuyor, tanycit gen terapisi beyin tiroid durumunu iyileştirirken merkezi ekseni düzeltmiyor ve insan embriyonik tanycitleri gelişimsel yollarla ayrılıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA389 zinciri

VA44–VA388 → **VA389: tanycit 42→45 kaynağa çıkarıldı (HFD yapısal hasarı, HPT null'u, insan transkriptomu; CVO/BBB/DNL/hipotalamus köprüleri); 2872 kenar/1149 düğüm; matris v325**. 42-kaynak katmanı artık boş.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va389_tanycit_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
