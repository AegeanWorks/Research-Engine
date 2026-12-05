# VA382 — poliyol_yolu kaynakça çeşitlendi (71. tur); matris v318

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; kemik null'u, üçlü tedavi ve enzim inhibisyonu ayrı tiplerle tutuldu. 41-kaynak katmanı tamamlandı.

## 1. Denetim ve hedef seçimi

Denetim VA381-kanonik-v306.csv dosyasından sıfırdan hesaplandı. 41-kaynak katmanında yalnızca **poliyol_yolu** (79 kenar) kaldı; hedef bu düğüm seçildi (son doğrudan hedef VA364'te 40→43 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va382.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41212880** (2025, PLoS One) | ZDF sıçan, cemtirestat | Kemik parametrelerinin çoğunda etki **yok**; iddia desteklenmedi. |
| **41394924** (2025, Front Physiol) | Diyabetik nefropati, üçlü tedavi | Poliyol yolu aktivitesi **azaldı**, iltihap/apoptoz düştü. |
| **39764459** (2024, Front Pharmacol) | AR/SD enzim + insan RBC | inhibitör IC50, sorbitol ve AGE **azaldı** (in vitro). |

Sonuç: farklı kaynak **41 → 44**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `aldose reductase+diabetic neuropathy+mice+inhibitor+sorbitol`, `polyol pathway+cataract+rats`, `AR+human+erythrocyte+diabetes`; K5 no-effect/not-associated/no-difference sorguları.
- **41212880** inhibitörün kemikte yetersiz etkisini verdi → `MEASUREMENT_ABSENT`.
- **41394924** ve **39764459** poliyol yolu aktivitesini azalttı → karşı-yön.
- 42511318, 42548485, 42538062, 41089670 zaten grafikte; derlemeler/salt hesaplama çalışmaları elendi.

## 4. Kopru ve sınırlar

- **Kemik:** 41212880 AR inhibitörünün kemik faydasını desteklemedi → `MEASUREMENT_ABSENT`.
- **Böbrek:** 41394924 üçlü tedavinin poliyol yolu aktivitesini ve iltihabı azalttı → iltihap köprüsü.
- **Enzim:** 39764459 AR/SD inhibisyonunu ve RBC sorbitol/AGE azalmasını ölçtü → fruktoz bağlamı (in vitro kapsam).
- **Beşli açık:** insan+hipotalamus+poliyol_yolu+fruktoz+iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (kemik null'u; iki yol inhibisyonu karşı-yönü) |
| Ö3 — beşli açık | **Tuttu** (merkezi ölçüm yok) |
| Ö4 — karaciğer/böbrek/sinir/doku | **Kısmen tuttu** (böbrek/RBC; karaciğer bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

Sıçan diyabet modelleri ve insan RBC in vitro çalışması; §A.4 korundu. Cemtirestat, üçlü tedavi ve bitki özü deneysel uygulamalardır, öneri değil; in vitro enzim sonucu klinik etki iddiası değildir. Ledger'a yazılmadı.

## 7. Graf ve matris v318

| Ölçü | VA381 | VA382 |
|---|---|---|
| Kenar | 2780 | **2790** (+10) |
| Düğüm | 1125 | **1128** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 231887.4 > iştah 151080.5 > hipotalamus 108940.6 > inflamasyon 57021.6 > leptin 54024.2 > CBF 42077.3.

## 8. AIKit iç-işleyiş bulgusu

215 uygulamanın ardından rule 7, poliyol_yolu'yu tek bir 'diyabetik komplikasyon yolu' anlatısından çıkarıyor: AR inhibitörü kemikte fayda sağlamıyor, üçlü tedavi yolu aktivitesini azaltıyor ve bitki özü AR/SD'yi doğrudan inhibe ediyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA382 zinciri

VA44–VA381 → **VA382: poliyol_yolu 41→44 kaynağa çıkarıldı (kemik null'u, üçlü tedavi ve enzim inhibisyonu; iltihap/fruktoz köprüleri); 2790 kenar/1128 düğüm; matris v318**. 41-kaynak katmanı artık boş.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va382_poliyol_yolu_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
