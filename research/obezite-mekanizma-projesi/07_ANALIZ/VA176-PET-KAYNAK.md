# VA176 — Beyin PET düğümü kaynakça çeşitlendi; matris v112

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; anlamsız etkileşim terimi, olumlu bulguyu süslemez.

## 1. Hedef

Yedinci kural dokuzuncu ve **derecesi ≥ 10 olan son** uygulaması: `mek:PET_beyin_metabolizma` (12 kenar, **10 farklı kaynak**). Beş kaynak EPMC core abstract ile doğrulandı — hepsi insan PET verisi:

| PMID | Tür | Bulgular |
|---|---|---|
| **41908279** | **İnsan, n=822 ADNI** | FDG-PET kortisol × cinsiyet; cinsiyete özgü paternler ama **resmî etkileşim terimi anlamsız** (p=0.157) |
| **41927952** | **İnsan** | Total-vücut FDG PET/CT; T2DM'de beyin glukoz alımı **%15.3 daha düşük** (p<0.001) |
| **42816435** | **İnsan** | Dinamik FDG-PET + resting-state fMRI; fonksiyonel–metabolik eşleşme |
| **43019186** | **İnsan, n=223** | FDG PET kinetik modelleme; preklinik AD'de **paradoksal glukoz fosforilasyonu artışı** — zamansal yörünge |
| **41882925** | Derleme | Organ-özgu insülin direnci (beyin dahil), FDG PET |

Sonuç: farklı kaynak sayısı **10 → 15**; 7 kenar eklendi.

## 2. Anlamsız etkileşimin kaydı

41908279'da cinsiyete ayrılmış analizler paternler gösteriyor ama kortisol × cinsiyet etkileşimi istatistiksel olarak anlamlı değil (p=0.157); yazarlar daha büyük çalışma istiyor. Olumlu bulguyu `EVIDENCE_LINK` ile, bu sınırı ayrı bir `PARTIAL_MEASUREMENT` kenarıyla kaydettik. Yani aynı makaleden hem destek hem sınır alındı — graf tek bir kaynağı tek boyutlu özetlemek zorunda değil.

## 3. İki görüntüleme modalitesinin birleşmesi

42816435 hem PET hem rs-fMRI düğümlerine bağlandı: dinamik FDG-PET'ten metabolik bağlantı, rs-fMRI'den fonksiyonel bağlantı. Bu, VA175'te kurulan RS_fMRI köprüsünün tamamlanması.

## 4. Graf ve matris v112

| Ölçü | VA175 | VA176 |
|---|---|---|
| Kenar | 973 | **980** (+7) |
| Düğüm | 492 | **497** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 58040.8 > iştah 27659.6 > hipotalamus 21018.5 > leptin 19604.9 > POMC-AgRP 14030.6 > inflamasyon 11033.8.

## 5. Dürüst kısıt

- Dört insan birincil kayıt, bir derleme — tür çeşitliliği bu tur tam.
- 41908279 ve 43019186 Alzheimer spektrumu; metabolik sendrom veya fruktoz maruziyeti değil.
- 41927952 T2DM; beyin glukoz alımı düşüklüğü gösteriyor ama fruktoz ölçmüyor.
- §A.4 korundu; ledger'a yazılmadı.

## 6. AIKit iç-işleyiş bulgusu

Dokuz uygulamanın sonunda yedinci kuralın eşiğine ulaşıldı: derecesi ≥ 10 olan tüm düğümler artık en az 10 bağımsız kaynağa sahip. Kural artık yeni hedef üretmiyor — bu, bir keşif kuralının **doğal olarak tükenmesi**, başarısızlığı değil. VA159'daki sabit noktadan farkı: burada tükenme, bayrakların temizlenmesiyle oldu; orada bayraklar temizlenemediği için oldu. Aynı görünen durumun iki farklı nedeni.

## 7. VA44 → VA176 zinciri

VA44–VA175 → **VA176: beyin PET 10→15 bağımsız kaynağa çıkarıldı (dört insan birincil, anlamsız etkileşim dürüstçe kaydedildi, PET↔rs-fMRI köprüsü kuruldu); yedinci kuralın ≥10 eşiği tamamlandı; 980 kenar/497 düğüm; matris v112**.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va176_pet_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
