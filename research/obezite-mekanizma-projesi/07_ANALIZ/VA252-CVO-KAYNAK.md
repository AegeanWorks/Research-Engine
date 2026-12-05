# VA252 — CVO kaynakça çeşitlendi (5. tur); matris v188

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; insan CVO görüntülemesi, cinsiyet ters yönü ve AP null sonucu ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA251-kanonik-v176.csv dosyasından sıfırdan hesaplandı. 20 kaynaklı kalan mek grubunda **CVO** (24 kenar) vardı; hedef CVO seçildi (son doğrudan hedef VA231). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va252.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41247769** (2025, Am J Physiol Regul Integr Comp Physiol) | İnsan n=32 rs-fMRI | Akut hipernatremide SFO–OVLT bağlantısı **erkeklerde arttı, kadınlarda azaldı**; serum Na, susama, sistolik BP ve plazma AVP benzerdi. |
| **40877209** (2025, Diabetes) | Sıçan, üst GI lipid infüzyonu | Böbrek GDF15 arttı ve area postrema GFRAL yoluyla yeme azaldı; **HFD ile bu etki kayboldu**; AP'de GFRAL knockdown etkiyi ortadan kaldırdı. |
| **41173116** (2026, Physiol Behav) | Dişi fare, hCG | hCG lokomosyonu bastırdı **ama yeme alımını etkilemedi**; AP/NTS'de c-Fos artışı yok, lezyon etkisiz. |

Sonuç: farklı kaynak **20 → 23**; 8 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `area postrema+no effect+food intake`, `SFO+sex differences+human`, `CVO+not+fructose`, `AP+independent+lesion`.
- `AP+independent+lesion` havuzunda **41173116** çıktı: AP lezyonu hCG etkisini değiştirmedi → `MEASUREMENT_ABSENT`.
- `SFO+sex differences+human` 0 hit verdi ama genel CVO taramasında **41247769** bulundu; bu, sorgu düzeyinin değil literatürün darlığının kaydı.
- 41638399 ve 42749783 zaten grafikteydi; tekrar sayılmadı.

## 4. Kopru ve sınırlar

- **İnsan kanıtı:** 41247769 doğrudan insan SFO/OVLT ölçümü (rs-fMRI) → `mek:RS_fMRI` köprüsü. Cinsiyetler aynı osmotik/hemodinamik yanıtı verirken bağlantı zıt yönde değişti → `PARTIAL_MEASUREMENT`.
- **Yeme köprüsü:** 40877209 yeme alımını ölçtü → `mek:istah_davranis`; HFD'nin etkiyi köreltmesi ayrı `PARTIAL_MEASUREMENT`.
- **AP null:** 41173116 AP'yi doğrudan manipüle etti ama yeme ve c-Fos'ta etki yok. 'AP her anoreksijenik sinyal için gereklidir' hükmü bu kayıtla sınırlandı.
- **Beşli açık:** insan CVO görüntülemesi var ama fruktoz maruziyeti, leptin ve iştah ölçülmedi.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (41173116 AP null; 41247769 cinsiyet ters yönü) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — hayvan/kardiyovasküler adaylar | **Tuttu** (sodium/BP, HFD, hCG) |
| En çok yanlış çıkması beklediğim Ö1 | Tuttu; dar alanda yeni birinciller bulundu |
| Taban-oran (%30) | 5 adayın 5'i EPMC'de doğrulandı; 2'si zaten grafikte |

## 6. Dürüst kısıt

İnsan kanıtı tuz algısı, hayvan kanıtı lipid/hCG; hiçbiri fruktoz maruziyeti ölçmedi. §A.4 korundu; GFRAL knockdown deneysel müdahaledir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v188

| Ölçü | VA251 | VA252 |
|---|---|---|
| Kenar | 1360 | **1368** (+8) |
| Düğüm | 735 | **738** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 119999.4 > iştah 58555.3 > hipotalamus 48000.4 > leptin 33382.7 > POMC-AgRP 21457.1 > inflamasyon 20017.4.

## 8. AIKit iç-işleyiş bulgusu

86 uygulamanın ardından rule 7, CVO düğümünü tek bir 'kan-beyin bariyeri dışı kapı' anlatısından çıkarıyor: insan bağlantı ölçümü, cinsiyet ters yönü, diyet-bağımlı GFRAL yanıtı ve AP'nin gerekli olmadığı bir durum aynı düğümde ayrı tiplerle duruyor.

## 9. VA44 → VA252 zinciri

VA44–VA251 → **VA252: CVO 20→23 kaynağa çıkarıldı (insan SFO-OVLT cinsiyet ters yönü, AP GFRAL yeme baskısının HFD'de kaybı, hCG'de AP null); 1368 kenar/738 düğüm; matris v188**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va252_cvo_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
