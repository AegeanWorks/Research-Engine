# VA274 — Astrosit kaynakça çeşitlendi (5. tur); matris v210

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; koruyucu yön, boya güvenilirliği ve EV–Fbp2 metabolizması ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA273-kanonik-v198.csv dosyasından sıfırdan hesaplandı. 23 kaynaklı mek grubunda **astrosit** (29 kenar) vardı; hedef astrosit seçildi (son doğrudan hedef VA250). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va274.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **39780483** (2025, Glia) | Sıçan, ARH astrosit ablasyonu | Astrosit kaybı vücut ağırlığını **artırdı**, adipose NE içeriğini azalttı; sempatik stimülasyon kilo artışını geri çevirdi. |
| **40541637** (2025, Physiol Behav) | Sıçan chow/HFD, dişi/erkek | GFAP chow beyinlerde seyrek, HFD ile **yalnızca erkeklerde** arttı; S100B daha fazla hücre boyadı ve diyet/cinsiyetten etkilenmedi. |
| **39251668** (2024, Sci Rep) | Sıçan hipokampal astrosit | Nöronal EV'ler Fbp2 mRNA'sını azalttı, degradasyonu artırdı; glukoz alımı/laktat salımı değişti. |

Sonuç: farklı kaynak **23 → 26**; 8 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `astrocyte loss+body weight+sympathetic`, `GFAP+S100B+HFD`, `Fbp2+astrocyte+EV`, `astrocyte+fructose+not`.
- `astrocyte loss+body weight` havuzunda **39780483** çıktı: astrosit kaybı obeziteyi artırdı → koruyucu yön, `PARTIAL_MEASUREMENT`.
- `GFAP+S100B` havuzunda **40541637** çıktı: GFAP boyama chow ve dişi farelerde yetersiz → `MEASUREMENT_ABSENT` (yöntem sınırı).
- 41082168, 38199310 ve 42589311 zaten grafikte; tekrar sayılmadı.

## 4. Kopru ve sınırlar

- **Koruyucu yön:** 39780483 astrositleri 'obezitede zararlı' tek anlatısından çıkarıyor; merkezi sempatik çıkış adipoz lipit metabolizmasını düzenliyor (`PARTIAL_MEASUREMENT`).
- **Yöntem sınırı:** 40541637 GFAP'ın chow-fed beyinde astrositleri göstermediğini buldu; 'GFAP↑ = gliosis' ölçüsü cinsiyet ve diyete bağlı (`MEASUREMENT_ABSENT`).
- **Hipokampus köprüsü:** 39251668 aynı hipokampal astrositlerde Fbp2 ve glukoz/laktat ölçtü → `mek:hipokampus` düğümüne `EVIDENCE_LINK`.
- **Beşli açık:** insan + hipotalamus + astrosit + fruktoz + iştah/leptin bir arada ölçülmedi.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (39780483 koruyucu; 40541637 GFAP null) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — hayvan/MS/klinik kompartman | **Tuttu** (ARH, hipokampus; merkeze aktarım ölçüme dayalı) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 5 adayın 5'i EPMC'de doğrulandı; 3'ü zaten grafikte |

## 6. Dürüst kısıt

Hayvan modelleri; §A.4 korundu, sempatik stimülasyon kaynakta deneysel uygulamadır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v210

| Ölçü | VA273 | VA274 |
|---|---|---|
| Kenar | 1538 | **1546** (+8) |
| Düğüm | 801 | **804** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 136366.9 > iştah 69871.2 > hipotalamus 57890.8 > leptin 37430.5 > POMC-AgRP 24860.5 > inflamasyon 23052.2.

## 8. AIKit iç-işleyiş bulgusu

107 uygulamanın ardından rule 7, astrositi tek bir 'reaktif/zararlı glia' anlatısından çıkarıyor: kaybı obeziteyi artırıyor, GFAP boyası cinsiyete bağlı olarak yanıltıcı olabiliyor ve nöronal EV'ler astrosit metabolizmasını düzenliyor. Aynı düğüm bu üç okunuşu ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA274 zinciri

VA44–VA273 → **VA274: astrosit 23→26 kaynağa çıkarıldı (koruyucu sempatik rol, GFAP/S100B marker sınırı, EV–Fbp2 hipokampus köprüsü); 1546 kenar/804 düğüm; matris v210**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va274_astrosit_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
