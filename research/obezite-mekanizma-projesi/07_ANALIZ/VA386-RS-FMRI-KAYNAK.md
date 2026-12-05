# VA386 — RS_fMRI kaynakça çeşitlendi (75. tur); matris v322

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; glukoz null'u, kesitsel NVC ve transkriptomik ilişki ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA385-kanonik-v310.csv dosyasından sıfırdan hesaplandı. 42-kaynak katmanında **RS_fMRI** (74 kenar) vardı; hedef RS_fMRI seçildi (alfabetik ilk; son doğrudan hedef VA369'te 39→42 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va386.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42952606** (2026, Front Endocrinol) | 87 Tibetli T2DM + 63 kontrol | Hipokampus/amigdala FC arttı **AMA** kan glukozuyla ilişki yok. |
| **42718425** (2026, Front Med) | 58 H-tip hipertansiyon + 50 kontrol | Global NVC azaldı; Hcy/BP ile negatif, bilişle pozitif (kesitsel). |
| **42781427** (2026, Brain Commun) | 1621 kişi, 3T/7T + transkriptomik | Diyabet ve erkek cinsiyeti aynı ağlarda işlevsel düşüş. |

Sonuç: farklı kaynak **42 → 45**; 9 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `RS-fMRI+T2DM+connectivity+human`, `rs-fMRI+metabolic syndrome+adolescents`, `rs-fMRI+bariatric surgery+obesity`; K5 no-difference/not-significant/no-change sorguları.
- **42952606** bağlantı değişikliklerinin kan glukozuyla ilişkili olmadığını verdi → `MEASUREMENT_ABSENT`.
- **42718425** kesitsel tasarım nedeniyle nedensellik iddiasından kaçındı → `PARTIAL_MEASUREMENT`.
- **42781427** diyabet ve cinsiyet etkilerinin aynı ağlarda örtüştüğünü gösterdi → ilişkisel kapsam.
- 42780438, 42755846, 42280314, 42058712, 42816435, 42763643 zaten grafikte; derlemeler/protokoller elendi.

## 4. Kopru ve sınırlar

- **Hipokampus:** 42952606 limbik-prefrontal bağlantıyı RBC ve bellek ile ilişkilendirdi → hipokampus köprüsü + glukoz null'u.
- **NVC:** 42718425 rs-fMRI ve ASL'i birlikte kullanıp NVC'yi Hcy/BP/bilişle ilişkilendirdi → CBF köprüsü.
- **Ağ:** 42781427 transkriptomik olarak insulin/glukoz taşıyıcıları ve VEGFA yolunu öne çıkardı → ilişkisel kapsam.
- **Beşli açık:** insan ağ düzeyi; hipotalamus + RS_fMRI + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (glukoz null'u; kesitsel sınır; cinsiyet-diyabet örtüşmesi) |
| Ö3 — beşli açık | **Tuttu** (merkezi fruktoz ölçümü yok) |
| Ö4 — insan kortikal/subkortikal | **Tuttu** (üçü de insan kohortu) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

İnsan rs-fMRI kohortları; §A.4 korundu. 42718425'in kesitsel tasarımı ve 42781427'nin transkriptomik ilişkisi nedensellik kurmaz; yüksek irtifa ve hipertansiyon bağlamları açıkça belirtildi. Ledger'a yazılmadı.

## 7. Graf ve matris v322

| Ölçü | VA385 | VA386 |
|---|---|---|
| Kenar | 2825 | **2834** (+9) |
| Düğüm | 1137 | **1140** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 236592.4 > iştah 155385.2 > hipotalamus 109803.3 > inflamasyon 57571.8 > leptin 54405.5 > CBF 43614.2.

## 8. AIKit iç-işleyiş bulgusu

219 uygulamanın ardından rule 7, RS_fMRI'yi tek bir 'metabolik hastalıkta azalan bağlantı' anlatısından çıkarıyor: T2DM'de limbik bağlantı artıyor ama glukozla ilişkilenmiyor, hipertansiyonda NVC azalıyor ve diyabetle erkek cinsiyeti aynı ağları zayıflatıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA386 zinciri

VA44–VA385 → **VA386: RS_fMRI 42→45 kaynağa çıkarıldı (glukoz null'u, kesitsel NVC, cinsiyet-diyabet örtüşmesi; hipokampus/CBF köprüleri); 2834 kenar/1140 düğüm; matris v322**. 42-kaynak katmanında 4 düğüm kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va386_rs_fmri_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
