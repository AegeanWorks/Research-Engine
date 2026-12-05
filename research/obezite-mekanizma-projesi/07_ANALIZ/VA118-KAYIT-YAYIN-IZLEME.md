# VA118 — Kayıttan yayına izleme: İLK 4-bileşenli kayıt adayı; matris v54

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; aday = kanıt değil.

## 1. Yöntem

VA115'teki 6 NCT protokolünün ClinicalTrials.gov `referencesModule` alanı tarandı. **8 bağlantılı yayın** bulundu ve tamamı Europe PMC core abstract ile doğrulandı:

| NCT | Yayın | Tür | İçerik |
|---|---|---|---|
| NCT01797042 | PMID 25496265 | **DERIVED** | 267 kişi, 10 hafta fruktoz/glukoz/HFCS/sükroz; kan basıncı ve ürik asit **farksız** |
| NCT01808846 | PMID 27207544 | **DERIVED** | Obez/zayıf ergenlerde glukoz **ve fruktoz** sonrası beyin perfüzyonu; hipotalamik CBF, grelin/insülin |
| NCT01808846 | PMID 25139883 | **DERIVED** | **Leptin** + food-image fMRI reward/emotion yanıtları |
| NCT06671756 | 28123933, 27669460, 33812993, 36413406, 34619074 | BACKGROUND | ChREBP/FGF21, fruktoz→glukoz üretimi, ChREBP O-GlcNAcylation, HGFAC |

33812993'te ChREBP aktivitesinin **O-GlcNAcylation** ile düzenlendiği belirtiliyor — bu, VA112'de eklenen `mek:heksosamin_yolu` düğümüne doğrudan bağlantı kuruyor.

## 2. ⚠ Önemli düzeltme: ilk 4-bileşenli kayıt adayı

**NCT01808846** ("Neural Functioning of Feeding Centers in Obese Youth") kayıt alanında:

| VA110 kriteri | Kayıt kanıtı |
|---|---|
| 1. Fruktoz | **SECONDARY outcome**: "measure of cerebral blood flow response to fructose ingestion" |
| 2. CNS | **PRIMARY outcome**: glukoz yüklemesine serebral kan akımı; fMRI perfüzyon |
| 3. Leptin | Kayıt özeti: "relative low **leptin** levels"; DERIVED 25139883 leptin-merkezli analiz |
| 4. İştah/davranış | Kayıt özeti: "**food seeking behaviors**"; 25139883 food-image reward/craving |

Yani dört bileşen **bir kayıt protokolünde** ilk kez bir arada görünüyor. Bu, VA110'da yazılan "4/4 = 0" ifadesini düzeltiyor — tıpkı VA105'in "tek çalışma" anlatısını düzeltmesi gibi.

⚠ **Dürüst kısıt (adaya olmasına rağmen):**
- Leptin, kayıtta listelenmiş bir outcome değil; gerekçe/stratifikasyon değişkeni ve türev yayının konusu.
- Sonuçlar ClinicalTrials.gov'da post edilmemiş; dergilerde yayınlanmış.
- "Dört ölçüm aynı oturumda yapıldı" ifadesi abstract'lerde açıkça yok.

Dolayısıyla bu bir **kayıt düzeyinde 4/4 adayı**, temiz bir 4/4 kanıtı değil. `VA118-protokol-adayi.csv` içinde tüm kısıtlarla birlikte saklandı.

## 3. Graf ve matris v54

| Ölçü | VA117 | VA118 |
|---|---|---|
| Kenar | 453 | **467** (+14) |
| Düğüm | 268 | **276** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 19262.4 > **leptin 8289.6** > hipotalamus 8129.0 > POMC-AgRP 7046.4 > iddia2263 4912.6 > iştah 4201.9. Leptin, yeni leptin-fMRI yayınıyla 2. sırayı geri aldı; hipotalamus ile fark 161 puan — yine kapsama duyarlı bir topolojik ölçü.

## 4. Dürüst kısıt

- 8 yayın core **abstract** düzeyinde doğrulandı; tam metin değil.
- BACKGROUND referansları, NCT06671756'nın kendi sonuçları değil; derleme/mekanizma literatürü.
- §A.4 korundu; K12e korundu; ledger'a yazılmadı.

## 5. VA44 → VA118 zinciri

VA44–VA117 → **VA118: kayıttan yayına izleme — 8 yayın doğrulandı; NCT01808846 İLK 4-bileşenli kayıt adayı olarak kaydedildi (kısıtlarıyla); 467 kenar/276 düğüm; matris v54**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va118_kayit_yayin.py
```

Ledger'a yazmaz; 6 çıktıyı deterministik olarak yeniden üretir.
