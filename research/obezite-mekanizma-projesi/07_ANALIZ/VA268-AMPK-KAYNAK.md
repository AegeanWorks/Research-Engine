# VA268 — AMPK kaynakça çeşitlendi (6. tur); matris v204

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; cinsiyet özgüllüğü, hormon bağımlılığı ve merkezi SGLT2 yolu ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA267-kanonik-v192.csv dosyasından sıfırdan hesaplandı. 23 kaynaklı mek grubunda **AMPK** (32 kenar) vardı; hedef AMPK seçildi (son doğrudan hedef VA257). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va268.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **21115336** (2011, J Nutr Biochem) | Sıçan %10 fruktoz 14 gün | Hepatik AMPK aktivitesi **yalnızca dişilerde** arttı (fruktokinaz indüksiyonu ve AMP/ATP oranı); erkeklerde farklı metabolik patern. |
| **27669115** (2016, Birth Defects Res B) | İnsan HepG2 | Fruktoz hücre içi TG'yi azalttı, AMPK/ACC fosforilasyonunu artırdı — **yalnızca** plasental laktogen varlığında. |
| **33879516** (2021, BMJ Open Diabetes Res Care) | Sıçan, ICV SGLT2i | Merkezi inhibitorler yeme alımını artırdı; lateral hipotalamusta AMPK fosfo ve c-fos arttı; sistemik doz etkisiz, liraglutid baskıladı. |

Sonuç: farklı kaynak **23 → 26**; 9 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `fructose+AMPK+gender`, `placental lactogen+fructose+AMPK`, `SGLT2i+food intake+AMPK+hypothalamus`, `AMPK phosphorylation+fructose+not`.
- `placental lactogen` havuzunda **27669115** çıktı: fruktozun yönü hormone bağlı → `PARTIAL_MEASUREMENT`.
- `SGLT2i+AMPK` havuzunda **33879516** çıktı: merkezi AMPK aktivasyonu iştahı **artırıyor**, klasik anoreksijenik yorumun tersi → iştah ve hipotalamus köprüleri.
- 43103266, 41525196 ve 39922455 zaten grafikte; tekrar sayılmadı.

## 4. Kopru ve sınırlar

- **Üç köprü:** 21115336 → `mek:KHK` (fruktokinaz ölçüldü); 27669115 → `mek:ACC` (ACC fosforilasyonu ölçüldü); 33879516 → `mek:istah_davranis` ve `mek:hipotalamus` (yeme ve lateral hipotalamus ölçüldü).
- **Cinsiyet:** 21115336 AMPK aktivasyonunu yalnızca dişilerde buldu → 'fruktoz AMPK'yi baskılar' genellemesi cinsiyete bağlı (`PARTIAL_MEASUREMENT`).
- **Hormon bağlamı:** 27669115 HepG2'de etkiyi yalnızca plasental laktogen ile gösterdi; in vitro ve gebelik bağlamı.
- **Beşli açık:** insan hücre hattı ve hayvan merkezi verisi var ama hipotalamus+fruktoz+iştah/leptin bir arada yok.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (21115336 dişiye özgü; 27669115 hormon bağımlı; 33879516 iştah artışı) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — karaciğer/kas/hücre hattı | **Tuttu** (merkezi istisna 33879516, fruktoz değil) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 6 adayın 6'sı EPMC'de doğrulandı; 3'ü zaten grafikte |

## 6. Dürüst kısıt

Hayvan ve in vitro kanıtlar; 33879516 fruktoz değil SGLT2 inhibitörü kullanıyor. §A.4 korundu; ilaç uygulamaları deneysel, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v204

| Ölçü | VA267 | VA268 |
|---|---|---|
| Kenar | 1481 | **1490** (+9) |
| Düğüm | 783 | **786** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 132313.5 > iştah 66181.5 > hipotalamus 55620.7 > leptin 36405.8 > POMC-AgRP 24315.4 > inflamasyon 21370.3.

## 8. AIKit iç-işleyiş bulgusu

101 uygulamanın ardından rule 7, AMPK'yı tek bir 'enerji sensörü iyi/kötü' anlatısından çıkarıyor: dişi karaciğerinde aktivasyon, gebelik hormonuna bağlı hücre yanıtı ve merkezi ilaçla iştah artışı aynı düğümde ayrı tiplerle duruyor. Tek turda üç ayrı komşuya köprü yazıldı.

## 9. VA44 → VA268 zinciri

VA44–VA267 → **VA268: AMPK 23→26 kaynağa çıkarıldı (dişiye özgü hepatik aktivasyon, plasental laktogen bağımlı HepG2 yanıtı, merkezi SGLT2i→AMPK→iştah); 1490 kenar/786 düğüm; matris v204**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va268_ampk_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
