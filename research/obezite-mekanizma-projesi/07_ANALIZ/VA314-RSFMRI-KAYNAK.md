# VA314 — RS-fMRI kaynakça çeşitlendi (10. tur); matris v250

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; beyaz madde bağlantısı, DMN zıt yönleri ve kısıtlı yeme aracılığı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA313-kanonik-v238.csv dosyasından sıfırdan hesaplandı. 30-kaynak katmanında **RS_fMRI** (43 kenar) vardı; hedef bu düğüm seçildi (son doğrudan hedef VA290'da 28→31 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va314.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41794671** (2026, BMC Neurol) | n=68 çocuk, rs-fMRI | OW/OB çocuklarda WM-WM bağlantısı arttı (BMI R=0.47), WM-GM bağlantısı azaldı (korpus kallozum–DLPFC, R=−0.44). |
| **42857127** (2026, Front Neurosci) | n=1307 HABS-HD | MetS-Z arttıkça posterior DMN bağlantısı **azaldı**, diğer DMN altagları **pozitif** ilişki gösterdi. |
| **42280314** (2026, Nutrients) | n=280 genç, gida inhibisyon rs-fMRI | Singulat–prekuneus bağlantısı kısıtlı yeme aracılığıyla 1 yıllık yağ kütlesi değişimini öngördü. |

Sonuç: farklı kaynak **30 → 33**; 7 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `resting-state fMRI+obesity+connectivity+adolescents`, `rsFC+metabolic syndrome+not`, `rs-fMRI+BMI+reliability`.
- **42857127** DMN alt ağlarında kardiyometabolik yükle zıt yönler gösterdi → karşı-yön kaydı.
- **42280314** gerçek yeme davranışı (kısıtlı yeme) aracılık analizine girdi → iştah köprüsü.
- 42723978, 42230985, 42780438, 42762879, 42393033 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Beyaz madde:** 41794671 çocukluk obezitesini WM-WM artışı/WM-GM azalmasıyla ilişkilendirdi → `PARTIAL_MEASUREMENT` (kesitsel).
- **DMN zıtlığı:** 42857127 aynı metabolik yükün farklı DMN alt ağlarında zıt bağlantı değişimleri ürettiğini gösterdi → tek yönlü anlatı kırıldı.
- **İştah köprüsü:** 42280314 inhibisyon ağı bağlantısını gerçek kısıtlı yeme ve yağ kütlesi değişimiyle ilişkilendirdi → `mek:istah_davranis` köprüsü.
- **Beşli açık:** insan rs-fMRI kohortları; hipotalamus ve fruktoz ölçülmedi → beş bileşen bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (DMN alt ağlarında zıt yönler) |
| Ö3 — beşli açık | **Tuttu** (hipotalamus/fruktoz yok) |
| Ö4 — kortikal/ağ ölçüm | **Tuttu** (WM/DMN/inhibisyon ağları) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | 8 adayın 8'i EPMC'de doğrulandı; 5'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan kesitsel/boylamsal rs-fMRI kohortları; §A.4 korundu. 42280314 aracılık analizi gözlemseldir, nedensellik kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris v250

| Ölçü | VA313 | VA314 |
|---|---|---|
| Kenar | 1965 | **1972** (+7) |
| Düğüm | 921 | **924** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 162936.1 > iştah 98595.9 > hipotalamus 75486.0 > leptin 44707.8 > inflamasyon 34195.6 > POMC-AgRP 28153.1.

## 8. AIKit iç-işleyiş bulgusu

147 uygulamanın ardından rule 7, rs-fMRI'i tek bir 'obezitede bağlantı azalır' anlatısından çıkarıyor: beyaz madde bağlantıları BMI ile zıt yönlerde değişiyor, DMN alt ağları metabolik yüke farklı yanıt veriyor ve inhibisyon ağı bağlantısı gerçek yeme davranışıyla ilişkileniyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA314 zinciri

VA44–VA313 → **VA314: RS_fMRI 30→33 kaynağa çıkarıldı (WM bağlantısı, DMN zıtlığı, kısıtlı yeme aracılığı; iştah köprüsü); 1972 kenar/924 düğüm; matris v250**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va314_rsfmri_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
