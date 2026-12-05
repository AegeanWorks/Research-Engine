# TUR 478: ME OLİGODENDROSİT–ADAMTS4–PNN GLUKOZ KAPISI (TAM METİN) + İNSAN Ç-15 TARAMASI + G00 GLUKOZ-ALARMI GÖZLEMİ

`#hipotalamus` `#ADAMTS4` `#PNN` `#ME` `#ARH` `#glukoz-algilama` `#VEGFA` `#C-15` `#DHA` `#n-of-1`

**Tarih:** 2026-11-07
**İddialar:** 1876-1879 (max-id diskten: 1875 → 1879). **Şerh düşülen:** 1873 (tam metin yön çözümü). **Güncellenen gözlem:** `04_GOZLEMLER/G00-ozne-profili.md` (9 döngü + glukoz-düşüşü aşırı açlık alarmı, D8/E1).
**Kapsam kilidi:** Yeni VA açılmadı. `INDEX.md` K0 birleştirme kuralıyla 36 853 → 36 745 bayta indirildi.

## Özet kartı

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 4 (1876-1879) | 1 (1873) | T477 "ADAMTS4–PNN yönü" + "Ç-15 insan 2025-26 taraması" | 2 (K13 Ö1 ve Ö2 yanlış çıktı) |

## 1. K13 sonucu (ön-kayıt: scratch `k13-t478.md`, tam metin okuma öncesi)

| # | Tahmin | Sonuç |
|---|---|---|
| Ö1 | ADAMTS4/oligodendrogenez kaybı PNN'yi ARTIRIR (aggrecanaz beklentisi, %75) | **YANLIŞ ÇIKTI** — *Myrf-fl/fl* (ADAMTS4↓) ve akut hipoglisemide ME/ARH WFA+ PNN **AZALDI** (Fig 6A–B, Suppl Fig 7A–B). Oligodendrosit soyu PNN bakımında yapıcı/düzenleyici; ADAMTS4 VEGFA sekestrasyonu üzerinden vasküler bariyeri koruyor |
| Ö2 | PNN değişimi yalnız ME'de olur (%50) | **YANLIŞ ÇIKTI** — WFA+ PNN hem ME hem ARH'de azaldı; albumin difüzyonu da ME ve ARH'de arttı (Fig 7F–G) |
| Ö3 | PNN ve geçirgenlik ilişkisi tek yönlü basit değil (%40) | **Tuttu** — hem *Adamts4-/-* hem de MBH'ye rekombinant ADAMTS4 enjeksiyonu kan şekerini ve kortikosteronu yükseltti (bimodal ayar, Fig 7H–Q) |
| Ö4 | İnsan hipotalamik gliozis/MRI 2025-26'da ≥1 yeni çalışma, ilişkisel (%55) | **Tuttu** — 3 çalışma (41247745 BOS DHA/MD, 40240914 Framingham N=867, 41190331 BS 24 ay hacim) |

**Kalibrasyon notu (AKIL):** En yüksek güven verdiğim Ö1 (%75) enzim adından ("aggrecanaz → yıkım") yapılan düz biyokimyasal çıkarımdı; tam metin (PMC7619412) tam tersini gösterdi. Birincil tam metin okunmadan enzim adından yön tahmin edilmemeli.

## 2. Arama ve okuma kaydı

- **Tam metin XML:** `PMC7619412` (PMID 42562142, Buller et al. *Mol Metab* 2026, 93 274 karakter) Europe PMC REST API'den çekildi; Fig 2, 5, 6, 7, 8 ve Discussion pasajları doğrudan okundu.
- **İnsan Ç-15 araması:** Europe PMC `TITLE_ABS` ×2 (hipotalamus/MBH × gliozis/T2/MD/MRI × insan × obezite/kilo kaybı, 2024-2026). Abstract okunanlar: 42443271 (pediatrik RSI), 42055235 (7T fMRS), **41247745** (BOS DHA + MD + BS), **40240914** (Framingham N=867), **41190331** (BS 24 ay alt-birim hacim).
- `pmid.ps1`: 41247745, 40240914, 41190331 → 3/3 kimlik doğru, 0 geri çekilme (42562142 T477'de doğrulandı).

## 3. Ne değişti

- **1873 şerhlendi ve `olası (abstract)` → `kanıtlı (T478 tam-metin; 1876)` yükseltildi:** PNN yönü belirsizliği kapandı.
- **PNN'nin çift rolü ayrıştı:**
  1. **AgRP nöron gövdesi çevresinde (881, Beddows 2024):** HFD'de aşırı sülfatlı CS-GAG PNN kalınlaşması insülini elektrostatik hapseder (patolojik zırh).
  2. **ME–ARH kan-hipotalamus bariyerinde (1876, Buller 2026):** Oligodendrosit-bağımlı WFA+ PNN ve ADAMTS4, VEGFA/fenestrasyonu baskılayan **bariyer sızıntı frenidir**. Hipoglisemide ADAMTS4 ve WFA+ PNN hızla düşer, bariyer açılır; *Adamts4-/-* farede bariyer sürekli sızdırır ve 2DG glukopenisine karşı **ARH nöronları hiperaktifleşir**.
- **G00 n-of-1 gözlemiyle (D8/E1) bağlantı:** Öznenin 9 obezite döngüsü ve *"glukozu azıcık azaltan bir şey yapayım (metformin, SGLT2i vb.) canavar gibi acıkıyorum"* bildirimi `G00`'a kaydedildi ve 1879'da **açık-kapı / düşük ME ADAMTS4–PNN eşiği → ARH glukopenik hiperaktivasyon** hipotezini yönlendirdi (kanıt değil, test edilmemiş mekanizma adayı).

## 4. Açılan borçlar (VA önerisi, INDEX'e eklenmedi)

| Öneri | Soru |
|---|---|
| Kilo döngüsü × ME ADAMTS4/bariyer | Tekrarlayan kilo kaybı/geri kazanım ME oligodendrogenezini ve ADAMTS4/VEGFA bariyer eşiği ayarını kalıcı bozuyor mu? |
| 2DG/hipoglisemi × besleme (Adamts4-/-) | Buller 2026 glisemi ve kortikosteron ölçtü; *Adamts4-/-* farede akut glukopeni sonrası **gıda alımı (hiperfaji)** artıyor mu? |
| 41247745 tam metin | İnsan BOS DHA → hipotalamik MD korelasyon katsayıları (paywall) |

## 5. Kendi hatalarım

- K13 Ö1 ve Ö2'de enzim adına dayanarak yönü ters tahmin ettim; tam metin okumasıyla yakalanıp düzeltildi.
