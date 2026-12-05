# VA326 — POMC-AgRP kaynakça çeşitlendi (15. tur); matris v262

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; AgRP FGFR1 koruması, leptine duyarlı altpopülasyon ve gebelik durumu ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA325-kanonik-v250.csv dosyasından sıfırdan hesaplandı. 32-kaynak katmanında **POMC-AgRP** (58 kenar) vardı; hedef POMC-AgRP seçildi (alfabetik ilk; son doğrudan hedef VA307'de 29→32 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va326.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42741020** (2026, Front Endocrinol) | Fare AgRP FGFR1 overexpression | HFD kilo alımı azaldı, glukoz iyileşti, enerji alımı düştü; FOXO1 fosforilasyonu arttı, AgRP mRNA azaldı. |
| **42827204** (2026, EMBO J) | Fare DIO, Lepr+/Glp1r+ silinmesi | Leptin duyarlı altpopülasyon Agrp'yi baskıladı; Lepr silinmesi hyperfajiyi geri getirdi **ama** mikroglia aktivasyonunu beklenmedik azalttı. |
| **42469283** (2026, Nat Commun) | Fare gebelik, AgRP/POMC kemogenetik | Gebelikte AgRP aktif, POMC baskılı; AgRP inhibisyonu/POMC aktivasyonu yemeyi gebelik dışı seviyeye indirdi. |

Sonuç: farklı kaynak **32 → 35**; 15 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `POMC AgRP neurons+obesity+knockout+food intake`, `AgRP neurons+not+food intake+mice`, `POMC+leptin+fructose+hypothalamus+mice`.
- **42827204** Lepr kaybının hyperfajiyi geri getirirken mikroglia aktivasyonunu azalttığını gösterdi → karşı-yön.
- **42469283** fizyolojik gebelik hyperfajisinin AgRP-up/POMC-down değişimini gerektirdiğini verdi → durum bağımlılığı.
- **42741020** FGFR1'in koruyucu yönünü kaydetti → karşı manipülasyon.
- 42883940, 42509824, 42941247, 42269609, 42564630, 41978183, 41065953 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **AgRP FGFR1:** 42741020 reseptör sinyalini iştah/enerji alımına bağladı → `mek:istah_davranis`, `mek:hipotalamus` köprüleri.
- **Leptin altpopülasyonu:** 42827204 az sayıda Lepr+/Glp1r+ nöronun leptinin yeme baskısını koruduğunu gösterdi → `mek:leptin`, `mek:mikroglia` köprüleri; mikroglia sonucu beklenmedik.
- **Gebelik:** 42469283 orexigenik değişimin patoloji değil fizyolojik uyum olduğunu gösterdi → `TEMPORAL_CONTEXT` + iştah köprüsü.
- **Beşli açık:** fare ARC/AgRP/POMC; fruktoz aynı protokolde yok; insan ölçümü yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (beklenmedik mikroglia azalması; fizyolojik gebelik hyperfajisi) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/insan bir arada yok) |
| Ö4 — hipotalamus/ARC | **Tuttu** (üçü de ARC/AgRP/POMC) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 7'si zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare modelleri; §A.4 korundu. AAV-CRISPRa, Lepr delesyonu ve DREADD kemogenetiği deneysel uygulamalardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v262

| Ölçü | VA325 | VA326 |
|---|---|---|
| Kenar | 2087 | **2102** (+15) |
| Düğüm | 957 | **960** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 172203.8 > iştah 106575.8 > hipotalamus 82283.7 > leptin 46919.0 > inflamasyon 37348.2 > POMC-AgRP 29527.7.

## 8. AIKit iç-işleyiş bulgusu

159 uygulamanın ardından rule 7, POMC-AgRP'yi tek bir 'Agrp=acık, POMC=tok' anlatısından çıkarıyor: AgRP FGFR1 koruyabiliyor, leptinin etkisi küçük bir Glp1r+ altpopülasyonda saklı ve gebelikte orexigenik yön fizyolojik bir uyum. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA326 zinciri

VA44–VA325 → **VA326: POMC-AgRP 32→35 kaynağa çıkarıldı (FGFR1 koruması, Lepr+/Glp1r+ leptin direnci istisnası, gebelik TEMPORAL_CONTEXT; iştah/hipotalamus/leptin/mikroglia köprüleri); 2102 kenar/960 düğüm; matris v262**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va326_pomc_agrp_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
