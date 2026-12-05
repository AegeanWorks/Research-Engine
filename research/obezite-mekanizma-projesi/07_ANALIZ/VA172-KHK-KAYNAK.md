# VA172 — KHK düğümü kaynakça çeşitlendi; matris v108

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; insan genetiğinden gelen olumsuz sonuç da düğümü güçlendirir.

## 1. Hedef

Yedinci kural beşinci kez uygulandı: `mek:KHK` (11 kenar, **7 farklı kaynak**). Altı kaynak EPMC core abstract ile doğrulandı (hepsinde KHK/ketohexokinase geçiyor):

| PMID | Tür | Bulgular |
|---|---|---|
| **33621267** | **İnsan, UK Biobank** | KHK fonksiyon kaybı varyantları; çoklu karşılaştırma sonrası **az anlamlı kardiyometabolik fark** → olumsuz |
| **40260383** | Derleme | KHK-C inhibitörleri; PF-06835919 faz II'de karaciğer yağını azalttı, insulin duyarlılığını iyileştirdi |
| **40789968** | Derleme (2025) | HIF-1α iskemide kardiyak KHK-C'yi indükliyor; KKM sendromu |
| **37907746** | Fare, db/db | Serebral **endojen fruktoz** metabolizması KHK'ya bağımlı mikroglia'da, biliş bozukluğunu sürüklüyor |
| **40116750** | **İnsan karaciğer kesitleri** + fare | Mannoz fruktoz metabolizmasını ve MASH fibrozunu azaltıyor |
| **41019116** | Drosophila/fare | Astragalosid IV, KHK Asn261/Ala226'yı doğrudan inhibe ediyor |

Sonuç: farklı kaynak sayısı **7 → 13**; 7 kenar eklendi.

## 2. İnsan genetiği bir sınır koyuyor

33621267 bu serinin **ilk insan KHK genetiği** kaydı ve sonucu olumsuz: KHK varyantları taşıyanlarla taşımayanlar arasında çoklu karşılaştırma düzeltmesinden sonra az fark var; essential fruktosüri (KHK eksikliği) **iyi huylu** kalıtsal bir durum olarak doğrulanıyor.

Bunu `EVIDENCE_LINK` olarak eklemek "KHK kaybı metabolik hastalığı önler" izlenimi verirdi. Bu nedenle `PARTIAL_MEASUREMENT` olarak kaydedildi. Düğümün kaynak sayısı artarken, **iddianın kapsamı da daralıyor** — bu dürüst bir sonuç, eksiklik değil.

## 3. Yeniden kullanım

37907746 grafte zaten vardı (`mek:fruktoz`, `mek:hipotalamus`, `mek:leptin`, `mek:NOX4` düğümlerine `FULLTEXT_VERIFIED` ile bağlı) ama KHK düğümüne kenarı yoktu. Daha önce tam metni okunmuş bir kaynağın **yeni bir düğüme** bağlanması meşru: yeni bir makale eklenmedi, mevcut bir makalenin kapsamı kullanıldı.

## 4. Graf ve matris v108

| Ölçü | VA171 | VA172 |
|---|---|---|
| Kenar | 946 | **953** (+7) |
| Düğüm | 474 | **479** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 52541.8 > iştah 26246.5 > hipotalamus 20123.5 > leptin 18769.3 > POMC-AgRP 13518.7 > inflamasyon 10606.8.

## 5. Dürüst kısıt

- 33621267 olumsuz; 40260383 ve 40789968 derleme; 41019116 model organizma.
- 40116750'de mannoz müdahalesi var; §A.4 uyarınca bu bir **tedavi önerisi değil**, yalnızca mekanizma kanıtı olarak kaydedildi.
- 42178306 (F1P/MPI, HCC) doğrulandı ama KHK sadece geçisli geçtiği için eklenmedi.
- §A.4 korundu; ledger'a yazılmadı.

## 6. AIKit iç-işleyiş bulgusu

Yedinci kuralın beşinci uygulaması, kaynak çeşitliliğinin **iddiayı daraltabileceğini** gösterdi: 33621267 hem yeni bir insan kaynağı hem de KHK→kardiyometabolik hastalık bağlantısına karşı kanıt. Kuralı temizlemek için eklenen kaynak, aynı zamanda iddianın sınırını çizdi. Olumlu-olumsuz ayrımı yapmadan "6 yeni kaynak, bayrak temiz" demek bu turda yanlış olurdu.

## 7. VA44 → VA172 zinciri

VA44–VA171 → **VA172: KHK 7→13 bağımsız kaynağa çıkarıldı (ilk insan genetiği olumsuz sonuçla sınırlandı, tam metin kaynak yeniden kullanıldı); 953 kenar/479 düğüm; matris v108**.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va172_khk_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
