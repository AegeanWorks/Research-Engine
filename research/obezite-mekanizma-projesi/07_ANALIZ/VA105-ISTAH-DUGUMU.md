# VA105 — İştah düğümü eklendi; DÖRT tam bileşenli protokol; matris v41

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Haritada bir eksik vardı

100+ tur boyunca `fruktoz`, `leptin`, CNS düğümleri kuruldu ama **iştah/davranış diye bir düğüm hiç yoktu** — iştah sadece matris satırında bir sütundu. Bu tur 12 doğrulanmış çalışmadan **mek:istah_davranis** düğümü oluşturuldu.

## 2. Düzeltilen denetim ve önemli düzeltme

VA104'te "A" bileşeni `iddia:2091` iddia düğümüyle proxy'lenmişti — bu yanlıştı. VA105'te gerçek iştah düğümüyle yeniden sayıldı:

| Bileşen sayısı | Çalışma |
|---|---|
| **4/4** | **PMID 25941364 (insan)**, **PMID 23280226 (insan)**, PMID 29507217 (fare+insan kohort), PMID 18627777 (sıçan) |
| **3/4** | 8 çalışma — her biri farklı bir kolu eksik |

⚠ **Bu, önceki turların "üçlü hücresi tek çalışmaya dayanıyor" anlatısını düzeltiyor:** insan 4/4 protokol **en az iki** tane. Ancak ikinci çalışmanın (23280226) leptin ölçümü **60 dakikalık pencerede null** — yazarların kendisi leptin'in 4–6 saatte değiştiğini belirtiyor. Yani:

- **25941364**: 4/4, leptin AUC ölçüldü (null), fMRI sinyali kortikal, iştah/WTP fruktoz lehine.
- **23280226**: 4/4, leptin ölçüldü ama çok kısa pencerede null, hipotalamik CBF farkı var, iştah VAS var.

Dolayısıyla mesele "hiç yok" değil, **ölçüm penceresi ve yöntemi**: üçlü hücresi dolu ama leptin kolu ya kısa sürede null ya da farklı kompartmanda.

## 3. 3/4 çalışmaların eksik kolları

`17956983` ve `18971329` fruktoz yok (leptin/ACC mekanizması); `19956534`, `20005540`, `33374894`, `37907746` iştah yok; `28287413`, `33352724` CNS yok. Her biri bir kolu eksik — eksiklik rastgele değil, **kollar birbirini dışlıyor**.

## 4. Graf ve matris v41

| Ölçü | VA103 | VA105 |
|---|---|---|
| Kenar | 251 | **263** (+12) |
| Düğüm | 184 | **185** |
| Üçlü hücre | DOLU | DOLU (2 insan 4/4, nuansla) |

Betweenness: fruktoz 4745.8 > leptin 4019.7 > POMC-AgRP 3780.2 > iddia 2263 2656.0 > hipotalamus 2586.5. Sıralama korundu.

## 5. Dürüst kısıt

- 12 iştah kenarının tümü önceki turlarda doğrulanmış çalışmalardan; yeni ölçüm yok.
- "4/4" sayısı, bileşenlerin **ölçülmüş olmasını** ifade eder; pozitif sonuç veya yeterli zaman penceresi garanti etmez.
- §A.4 korundu; ledger'a yazılmadı.

## 6. VA44 → VA105 zinciri

VA44–VA104 → **VA105: iştah düğümü eklendi; bileşen denetimi düzeltildi; 2 insan + 2 hayvan 4/4 protokol, 8 tane 3/4; 263 kenar/185 düğüm; matris v41**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va105_istah_dugumu.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
