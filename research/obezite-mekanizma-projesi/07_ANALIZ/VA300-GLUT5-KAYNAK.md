# VA300 — GLUT5 kaynakça çeşitlendi (7. tur); matris v236

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; GLUT5-bağımsız fruktoz emilimi, inhibisyon karşı-yönü ve metabolizma-bağımsız TOM hasarı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA299-kanonik-v224.csv dosyasından sıfırdan hesaplandı. 28-kaynak katmanında **GLUT5** (42 kenar) vardı; hedef GLUT5 seçildi (son doğrudan hedef VA284'te 25→28 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va300.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41606929** (2025, Food Res Int) | İnsan Caco-2 hücreleri | Kurkumin glukoz emilimini %72 azalttı **ama** fruktoz emilimini %170 artırdı; **GLUT5 ifadesi değişmedi** (paraselüler yol). |
| **40947002** (2025, Mol Cell Endocrinol) | Fare Leydig hücresi, MSNBA | GLUT5 inhibisyonu çoğalmayı azalttı, androjenleri **artırdı**; mitokondriyal aktivite **değişmedi**. |
| **42604929** (2026, Signal Transduct Target Ther) | Fare/sıçan podosit | Fruktoz, katabolizmasından **bağımsız** TOM22'ye bağlanıp TOM'u remodelledi; bağlanma bozulunca oksidatif fosforilasyon düzeldi. |

Sonuç: farklı kaynak **28 → 31**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `GLUT5+fructose 2024-2026`, `SLC2A5+fructose+absorption`, `GLUT5+KO/inhibition`, `fructose transporter+intestine+metabolic` ve K5 `SLC2A5+not+fructose` (0 hit), `GLUT5+independent+fructose` (1413).
- **41606929** GLUT5 ifadesi değişmeden fruktoz emiliminin arttığını gösterdi → `MEASUREMENT_ABSENT`.
- **40947002** GLUT5 inhibisyonunun androjen üretimini artırdığını, mitokondriyi etkilemediğini kaydetti → `MEASUREMENT_ABSENT` + karşı-yön.
- 41224716, 42509861, 41408829, 41205649, 42360090, 40500435 zaten grafikte; 43093680 derleme elendi.
- Bu turda EPMC fetch zaman aşımı ve çoklu-ID sorgusu HTTP 500 verdi; aynı REST uç noktaları `curl.exe --max-time` ile EXT_ID/kısa sorgu kullanılarak okundu — kanıt boşluğu yok.

## 4. Kopru ve sınırlar

- **GLUT5-bağımsız emilim:** 41606929 fruktoz emiliminin GLUT5 değişmeden de arttığını gösterdi → 'fruktoz alımı = GLUT5' anlatısı kırıldı; `mek:fruktoz` köprüsü.
- **İnhibisyon karşı-yönü:** 40947002 GLUT5 baskısının Leydig hücrelerinde androjen üretimini artırdığını kaydetti → `MEASUREMENT_ABSENT` (mitokondri sabit).
- **Metabolizma-bağımsızhasar:** 42604929 bozulmamış fruktozun TOM22'yi doğrudan bağlayıp katabolizma olmadan hasar verdiğini gösterdi → `mek:fruktoz` köprüsü; bağlanmayı bozan müdahale koruyucu.
- **Beşli açık:** Caco-2/Leydig/podosit; insan + hipotalamus + GLUT5 + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (GLUT5 değişmeden emilim artışı; inhibisyon androjeni artırdı; metabolizma-bağımsız hasar) |
| Ö3 — beşli açık | **Tuttu** (merkezi/iştah ölçümü yok) |
| Ö4 — bağırsak/karaciğer/tümör | **Kısmen tuttu** (bağırsak hücresi, Leydig, podosit; tümör bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişim sorunu curl ile aşıldı) |
| Taban-oran (%30) | 3 adayın 3'ü doğrulandı; 6'sı zaten grafikte, 1'i derleme nedeniyle elendi |

## 6. Dürüst kısıt

Caco-2 hücre kültürü ve fare/sıçan modelleri; §A.4 korundu. MSNBA ve TOM22 bağlanma bozucuları deneysel uygulamalardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v236

| Ölçü | VA299 | VA300 |
|---|---|---|
| Kenar | 1806 | **1816** (+10) |
| Düğüm | 879 | **882** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 153907.1 > iştah 87402.4 > hipotalamus 70459.7 > leptin 42807.4 > inflamasyon 29874.3 > POMC-AgRP 27112.7.

## 8. AIKit iç-işleyiş bulgusu

133 uygulamanın ardından rule 7, GLUT5'i tek bir 'fruktoz taşıyıcısı' anlatısından çıkarıyor: fruktoz emilimi GLUT5 değişmeden de artabiliyor, taşıyıcı inhibisyonu androjen üretimini artırıyor ve bozulmamış fruktoz katabolizmadan bağımsız olarak mitokondriyi bozuyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA300 zinciri

VA44–VA299 → **VA300: GLUT5 28→31 kaynağa çıkarıldı (GLUT5-bağımsız emilim, inhibisyon karşı-yönü, TOM22 metabolizma-bağımsız hasarı; fruktoz köprüleri); 1816 kenar/882 düğüm; matris v236**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va300_glut5_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
