# VA273 — RS-fMRI kaynakça çeşitlendi (5. tur); matris v209

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; yöntem güvenilirliği, 1 yıllık öngörü ve amilin ağ yeniden yapılanması ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA272-kanonik-v197.csv dosyasından sıfırdan hesaplandı. 23 kaynaklı mek grubunda **RS_fMRI** (29 kenar) vardı; hedef RS_fMRI seçildi (son doğrudan hedef VA265). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va273.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42415272** (2026, Hum Brain Mapp) | İnsan n=39, günde 6 tarama | ReHo güvenilir; ALFF/fALFF gün içi değişken ve aralık uzadıkça düşüyor; **limbik/subkortikal bölgelerde düşük güvenilirlik**, 10:00 çöküntüsü. |
| **42129352** (2026, Int J Obes) | Çocuk OW/OB n=38 vs NW n=68 | PFC–kaudat etkili bağlantısı değişti; başlangıç bağlantıları **1 yıl sonraki yeme davranışını** öngördü. |
| **41443331** (2026, Mol Metab) | Fare amilin rs-fMRI | Peripheral amilin area postrema, parabrakial çekirdek, hipotalamus ve mezolimbik ağları hızla yeniden yapılandırdı; **RAMP1/3 KO'da hiçbir etki yok**. |

Sonuç: farklı kaynak **23 → 26**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `rs-fMRI+diurnal+reliability`, `obesity+effective connectivity+eating+children`, `amylin+resting-state+area postrema`, `resting-state fMRI+fructose`.
- `diurnal+reliability` havuzunda **42415272** çıktı: ölçüm aracının güvenilirliği bölge ve saate bağlı → `MEASUREMENT_ABSENT` ve `PARTIAL_MEASUREMENT`.
- `RS-fMRI+fructose` yalnızca 29593582'yi verdi ve bu kayıt zaten grafikte; merkezi fruktoz boşluğu korundu.
- 42780438 ve 41128009 zaten grafikte; tekrar sayılmadı.

## 4. Kopru ve sınırlar

- **Yöntem sınırı:** 42415272 limbik/subkortikal rs-fMRI ölçümlerinin güvenilirliğini düşük buldu → bu düğümden merkezi sonlanım çıkarırken ölçüm düzeyi ayrı kenar tipiyle tutuluyor.
- **İştah köprüsü:** 42129352 gerçek yeme davranışını 1 yıl sonra ölçtü → `mek:istah_davranis` + `TEMPORAL_CONTEXT`; 41443331 tokluk/iştah ağlarını ölçtü → aynı düğüme `EVIDENCE_LINK`.
- **CVO/hipotalamus köprüleri:** 41443331 area postrema ve hipotalamusu doğrudan ölçtü → iki düğüme de `EVIDENCE_LINK`; KO'da etkinin yokluğu mekanizmayı destekliyor.
- **Beşli açık:** insan hipotalamik rs-fMRI + fruktoz + iştah/leptin bir arada ölçülmedi.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (42415272 güvenilirlik null; 41443331 KO'da etki yok) |
| Ö3 — beşli açık | **Tuttu** (RS-fMRI+fructose yalnızca grafikteki kayıt) |
| Ö4 — kortikal/ağ ölçümü | **Tuttu** (yeni CVO/hipotalamus köprüleri istisna, doğrudan ölçüm) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 5 adayın 5'i EPMC'de doğrulandı; 2'si zaten grafikte |

## 6. Dürüst kısıt

İnsan güvenilirlik/çocuk kohortları ve fare ilaç modeli; amilin fruktoz değil. §A.4 korundu; amilin uygulaması kaynakta deneysel, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v209

| Ölçü | VA272 | VA273 |
|---|---|---|
| Kenar | 1528 | **1538** (+10) |
| Düğüm | 798 | **801** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 135103.2 > iştah 69661.5 > hipotalamus 57791.8 > leptin 37047.4 > POMC-AgRP 24753.0 > inflamasyon 22992.6.

## 8. AIKit iç-işleyiş bulgusu

106 uygulamanın ardından rule 7, rs-fMRI için üç katmanı ayırıyor: yöntemin saate/bölgeye bağlı güvenilirliği, çocuklarda 1 yıllık davranış öngörüsü ve farede reseptöre bağlı ağ yeniden yapılanması. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA273 zinciri

VA44–VA272 → **VA273: RS-fMRI 23→26 kaynağa çıkarıldı (günlük güvenilirlik sınırı, 1 yıllık yeme öngörüsü, amilin→CVO/hipotalamus ağ köprüleri); 1538 kenar/801 düğüm; matris v209**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va273_rsfmri_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
