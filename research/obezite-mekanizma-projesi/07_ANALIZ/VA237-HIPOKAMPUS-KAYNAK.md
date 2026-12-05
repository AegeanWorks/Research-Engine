# VA237 — Hipokampus kaynakça çeşitlendi (3. tur); matris v173

**Tarih:** 2026-11-28
**Kural:** Ledger'a yazmaz; üç hayvan birincili, ikisinde ölçümde etki yok / kısmi sonuç.

## 1. Denetim ve hedef seçimi

Denetim VA236-kanonik-v161.csv dosyasından sıfırdan yeniden hesaplandı. 18 kaynaklı en düşük mek grubu: **hipokampus** (28 kenar), mikroglia (28), ChREBP (28). Hedef olarak hipokampus seçildi (son doğrudan hedef VA215/VA216; mevcut 18 kaynağın çoğu ANIMAL_MECHANISM, insan katmanı zayıf). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va237.md.

## 2. Doğrulanan kaynaklar

EPMC core HTTPS GET (EXT_ID ile tek kayıt doğrulaması), başlığa değil **abstract'e** bakıldı:

| PMID | Tür | Bulgular |
|---|---|---|
| **41331761** (2025, Nutrition & Metabolism) | Fare | Fruktoz → hipokampal NSC kaybı + ferroptoz (GPX4↓, ROS/lipid peroksidasyon↑, p53/Wnt). Kısa süreli bellek (NOR) bozuldu **ama** uzamsal bellek (MWM) bozulmadı; depresif-like var **ama** anksiyete-like yok. |
| **37886000** (2023, Iran J Basic Med Sci) | Sıçan | %20 fruktoz suyu 16 hafta → hipokampal **INSR mRNA düştü**; GLP-1R mRNA değişmedi, INSR/GLP-1R protein eğilimleri anlamsız, plazma insulin/GLP-1 değişmedi. |
| **33269659** (2022, Nutritional Neuroscience) | Sıçan | %10 fruktoz 12 hafta + 4 hafta suya dönüş → uzamsal bellek açığı, nörogenez kaybı, IL-1β/GFAP artışı **geri dönmedi**. |

Sonuç: farklı kaynak sayısı **18 → 21**; 7 kenar eklendi.

## 3. K5 — ayrı aleyhte arama

Lehte aramadan ayrı olarak dört sorgu çalıştırıldı: no significant, not affected, reversible, fructose+hippocampus+MESH:Humans.
- reversible sorgusunda **tek sonuç 33269659** çıktı — ve tam tersini söyledi: 4 haftalık çıkarma sonrası değişimler kalıcı. Bu kayıt TEMPORAL_CONTEXT olarak yazıldı; VA207'deki gliosis için kısmi geri dönüşüm bulgusuyla yan yana duruyor, biri diğerini geçersiz kılmaz.
- no significant havuzunda 37886000 (GLP-1R) ve 41331761 (MWM) zaten vardı; ikisi de MEASUREMENT_ABSENT / PARTIAL_MEASUREMENT olarak ayrı kenar tipiyle kaydedildi.
- İnsan sorgusu gerçek bir insan hipokampus+fruktoz birincili getirmedi (bulunanlar hayvan modelleriydi) → **Ö3 korundu**: insan + hipokampus + fruktoz + iştah/leptin dörtlüsü açık.

## 4. Belirsizlik kataloğu

- **Ölçümde etki yok:** 37886000 GLP-1R ölçüldü ama değişmedi → EVIDENCE_LINK (INSR) ve MEASUREMENT_ABSENT (GLP-1R) **aynı kaynaktan** iki ayrı kenar. VA236'nın global CBF null sonucuyla aynı kategori, bu kez reseptör düzeyinde.
- **Alan özgüllüğü:** 41331761 aynı hayvanlarda bir bellek türünde etki, diğerinde yok; bir davranış boyutunda etki, diğerinde yok. "Fruktoz hipokampusu bozar" cümlesi artık hangi test ve hangi boyutun ölçüldüğünü belirtmek zorunda (PARTIAL_MEASUREMENT).
- **Zaman:** 33269659 müdahale sonrası **geri dönmeyen** katmanı ekledi; VA207/VA215'teki geri dönüşüm katmanı korundu. Tek bir "geridir/geçicidir" hükmü yok.
- **Köprü:** 33269659 hipokampal IL-1β ölçtü → mek:inflamasyon düğümüne de kenar yazıldı. Hipotalamus/leptin/iştah ölçülmedi; K12e gereği bu düğümlere aktarım yapılmadı.
- **K12g:** HFFD/HFCS karışık-diyet adayları arama havuzunda boldu (Ö4 doğrulandı) ama fruktoz-a özgü olmadıkları için seçilmedi; sukroz/karma diyet kanıtı fruktoza aktarılmadı.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni bağımsız birincil | **Tuttu** (PMID'ler EPMC core'da doğrulandı) |
| Ö2 — negatif/sınırlı sonuç | **Tuttu** (üç kaynağın üçünde de) |
| Ö3 — insan dörtlüsü açık kalacak | **Tuttu** (insan sorgusu birincil getirmedi) |
| Ö4 — karışık-diyet adayları olacak | **Tuttu (havuzda)**; seçilen 3 kayıt fruktoz-özgü, karışık-diyet adayları dışlandı |
| En çok yanlış çıkması beklenen Ö1 | Tuttu; literatür tükenmedi |
| Taban-oran (%30 doğrulama düşüşü) | Bu turda 8 adayın 8'i EPMC'de doğrulandı; 3'ü seçildi → tahmin aşırı temkinliydi |

## 6. Dürüst kısıt

Üçü de hayvan çalışması; kesitsel sonlanım ve müdahaleyi "insan mekanizması" sanmak K12e ihlali olur. §A.4 korundu: proje ajan/doz/protokol önermez; yukarıdaki yüzdeler ve süreler yalnızca kaynaklarda **ölçülmüş** maruziyet kaydıdır, öneri değildir. Ledger'a yazılmadı.

## 7. Graf ve matris v173

| Ölçü | VA236 | VA237 |
|---|---|---|
| Kenar | 1254 | **1261** (+7) |
| Düğüm | 690 | **693** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 110213.6 > iştah 50271.0 > hipotalamus 41407.1 > leptin 30195.4 > POMC-AgRP 19954.7 > inflamasyon 18075.4.

## 8. AIKit iç-işleyiş bulgusu

71 uygulamanın ardından rule 7'nin belirsizlik kataloğu **alan özgüllüğü** ve **müdahale sonrası kalıcılık** ile genişledi. Önceki tur "ölçülen ama bulunmayan"ı eklemişti; bu tur aynı kaynağın içinde "ölçülen ama sadece bir alt testte bulunan"ı ve "çıkarıldıktan sonra da kaybolmayan"ı ekliyor. Graf bir düğümü tek bir hükümle temsil etmiyor.

## 9. VA44 → VA237 zinciri

VA44–VA236 → **VA237: hipokampus 18→21 kaynağa çıkarıldı (NSC/ferroptoz, INSR ölçülüp GLP-1R ölçülmemesi, fruktoz kesildikten sonra geri dönmeyen değişimler); 1261 kenar/693 düğüm; matris v173**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va237_hipokampus_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
