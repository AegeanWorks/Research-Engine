# VA254 — Beyin MRS kaynakça çeşitlendi (4. tur); matris v190

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; alan/reference sapması, kan kaynaklı metabolit geçişi ve yöntem tekrarlanabilirliği ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA253-kanonik-v178.csv dosyasından sıfırdan hesaplandı. 20 kaynaklı kalan mek grubunda **MRS_BRAIN_FRUCTOZ** (20 kenar) vardı; hedef MRS seçildi (son doğrudan hedef VA228). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va254.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **40717267** (2025, NMR Biomed) | İnsan T1D n=17, 3T vs 7T | Aynı kişilerde hipotalamik profiller benzer ama Glc+Tau ve fosfoetanolamin sistemik sapma gösterdi; **kreatin referansı sapmayı azaltmadı, artırdı**. |
| **38922704** (2024, J Neurochem) | Fare ¹³C-MRS | Kan kaynaklı gliseraldehit (fruktoz/glukoz metaboliti) BBB'yi geçip beyinde laktat/glutamata metabolize oldu; karaciğer dönüşümüyle açıklanamadı. |
| **38472611** (2024, Eur Radiol Exp) | İnsan n=6, 3T DMI | Deuterium glukoz DMI: glutamin+glutamat, laktat ve glukoz için kişi-içi CoV ~%10, FDG-PET ile karşılaştırılabilir. |

Sonuç: farklı kaynak **20 → 23**; 7 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `MRS+hypothalamus+systematic`, `DMI+repeatability`, `fructose+brain+MRS+not`, `glyceraldehyde+BBB`.
- `systematic` sorgusu **40717267'yi** getirdi: yöntemin kendi referans stratejisi sapmayı büyütüyor → `PARTIAL_MEASUREMENT`.
- `glyceraldehyde+BBB` havuzunda **38922704** çıktı; 15796891 (gliseraldehit AGE'leri astrositlerde) aynı molekülün başka kompartmanı, üretilmedi.
- 41185142, 42216701 ve 41873554 zaten grafikte; tekrar sayılmadı.

## 4. Kopru ve sınırlar

- **Yöntem sınırı:** 40717267 aynı hipotalamusu 3T ve 7T'de ölçtü; profil benzerliği güven verirken Glc+Tau sapması ve kreatin referansının kötüleşmesi 'MRS sinyali = metabolit' varsayımını sınırlandırdı → `mek:hipotalamus` köprüsü.
- **BBM geçişi:** 38922704 kan kaynaklı bir fruktoz metabolitinin BBB'yi geçtiğini ¹³C-MRS ile gösterdi → `mek:BBB` köprüsü. Bu, 'fruktoz BBB'yi geçmez' kaydıyla yan yana duran bir istisna.
- **Tracer sınırı:** 38472611 deuterium **glukoz** kullandı; fruktoz ölçmedi → `PARTIAL_MEASUREMENT`.
- **Beşli açık:** insan hipotalamik MRS var ama fruktoz maruziyeti, iştah ve leptin ölçülmedi.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (3T/7T sapması; kreatin referansı kötüleşti; DMI CoV sınırı) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — yöntem/tracer sınırı | **Tuttu** (glukoz tracer, T1D, tümör/DMI kompartmanları) |
| En çok yanlış çıkması beklediğim Ö1 | Tuttu; dar alanda yeni birinciller bulundu |
| Taban-oran (%30) | 6 adayın 6'sı EPMC'de doğrulandı; 3'ü zaten grafikte |

## 6. Dürüst kısıt

İnsan MRS verisi T1D/sağlıklı kohortlarda, hayvan verisi fare beyninde; hiçbiri fruktoz-a özgü sonlanım ölçmedi. §A.4 korundu; izotop uygulamaları ölçüm aracıdır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v190

| Ölçü | VA253 | VA254 |
|---|---|---|
| Kenar | 1374 | **1381** (+7) |
| Düğüm | 741 | **744** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 122127.0 > iştah 58904.3 > hipotalamus 49632.5 > leptin 33472.2 > POMC-AgRP 21626.0 > inflamasyon 20134.4.

## 8. AIKit iç-işleyiş bulgusu

88 uygulamanın ardından rule 7, ölçüm aracının kendisini bir belirsizlik kaynağı olarak kaydediyor: aynı metabolit farklı alan güçlerinde sistemik sapıyor, kreatin referansı durumu düzeltmek yerine kötüleştiriyor. 'Ölçüldü' ile 'doğru ölçüldü' ayrı hükümler.

## 9. VA44 → VA254 zinciri

VA44–VA253 → **VA254: MRS 20→23 kaynağa çıkarıldı (3T/7T hipotalamik sapma, kan gliseraldehitinin BBB geçişi, DMI tekrarlanabilirlik sınırı); 1381 kenar/744 düğüm; matris v190**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va254_mrs_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
