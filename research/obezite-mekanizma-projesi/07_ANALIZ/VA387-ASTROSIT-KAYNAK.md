# VA387 — astrosit kaynakça çeşitlendi (76. tur); matris v323

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; astrosit null'u, LDH karşı-yönü ve serin kurtarması ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA386-kanonik-v311.csv dosyasından sıfırdan hesaplandı. 42-kaynak katmanında **astrosit** (59 kenar) vardı; hedef astrosit seçildi (alfabetik ilk; son doğrudan hedef VA361'de 38→41, sonraki köprülerle 42'ye çıktı). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va387.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42928981** (2026, Mol Nutr Food Res) | Anne D eksikliği, fare | Nöronal belirteçler değişti **AMA** astrosit belirteçleri sabit; erkekte melanokortin yolu. |
| **41493797** (2026, Glia) | ALS fare/insan astrosit, FA yükü | LDH inhibisyonu/LDHA KO lipid damlacıklarını **azalttı**. |
| **42834036** (2026, Nat Commun) | Hipokampal p110α KO | Glikoliz azaldı, solunum arttı; L-serin LTP/belleği **kurtardı**. |

Sonuç: farklı kaynak **42 → 45**; 13 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `astrocyte+hypothalamus+HFD+mice+GFAP`, `astrocyte+fructose+brain+mice`, `astrocyte+leptin+food intake+KO`; K5 no-effect/not-changed/no-difference sorguları.
- **42928981** astrosit belirteçlerinin değişmediğini kaydetti → `MEASUREMENT_ABSENT`.
- **41493797** LDH kaybının lipid damlacıklarını azalttığını verdi → karşı-yön.
- **42834036** p110α kaybının bozduğu plastisiteyi L-serinin kurtardığını gösterdi → karşı-yön.
- 43037139, 42811021, 42997298, 42441404, 41839685, 42936480 zaten grafikte; derlemeler/önbaskılar elendi.

## 4. Kopru ve sınırlar

- **Null:** 42928981 nöronal ve melanokortin değişimini astrosit sabitliğinden ayırdı → POMC/hipotalamus köprüleri.
- **Lipid:** 41493797 yağ asidi yükünün astrosit lipid damlacıklarını ve NF-κB yanıtını artırdığını verdi → lipid metabolizması köprüsü.
- **Serin:** 42834036 astrosit glikolizinin L-serin yoluyla sinaptik plastisiteyi yönettiğini gösterdi → hipokampus köprüsü.
- **Beşli açık:** insan+hipotalamus+astrosit+fruktoz+iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (astrosit null'u; iki onarım/kurtarma karşı-yönü) |
| Ö3 — beşli açık | **Tuttu** (merkezi fruktoz ölçümü yok) |
| Ö4 — hayvan hipotalamus/glia | **Tuttu** (fare/insan astrosit) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

Fare modelleri ve insan astrosit hücreleri; §A.4 korundu. LDH inhibisyonu ve L-serin uygulaması deneysel uygulamalardır, öneri değil; 42928981'deki astrosit sabitliği bu bağlam için geçerlidir. Ledger'a yazılmadı.

## 7. Graf ve matris v323

| Ölçü | VA386 | VA387 |
|---|---|---|
| Kenar | 2834 | **2847** (+13) |
| Düğüm | 1140 | **1143** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 237165.5 > iştah 155603.4 > hipotalamus 110720.7 > inflamasyon 57646.7 > leptin 54647.6 > CBF 43761.5.

## 8. AIKit iç-işleyiş bulgusu

220 uygulamanın ardından rule 7, astrosit'i tek bir 'obezitede aktif glial hücre' anlatısından çıkarıyor: D eksikliğinde astrosit belirteçleri sabit kalıyor, LDH kaybı lipid yükünü temizliyor ve p110α kaybı glikolizi değiştirip serinle kurtarılıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA387 zinciri

VA44–VA386 → **VA387: astrosit 42→45 kaynağa çıkarıldı (astrosit null'u, LDH karşı-yönü, serin kurtarması; POMC/lipid/hipokampus köprüleri); 2847 kenar/1143 düğüm; matris v323**. 42-kaynak katmanında 2 düğüm kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va387_astrosit_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
