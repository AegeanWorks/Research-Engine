# VA185 — CVO düğümü kaynakça çeşitlendi; matris v121

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; ≥8 eşiğindeki son 7-kaynaklı düğüm temizlendi.

## 1. Hedef

Denetim yeniden çalıştırıldı; `mek:CVO` hâlâ 7 kaynaklıydı. Dört kaynak EPMC core abstract ile doğrulandı:

| PMID | Tür | Bulgular |
|---|---|---|
| **40864749** | Derleme | Duyusal CVO'lar **BBB dışında** yer alır, insülin bağımlı kardiyometabolik sinyali başlatır |
| **42740470** | Sıçan | OVLT, SFO, SON ve PVN'de **SGLT2** ekspresyonu; susama NOS1 nöronlarıyla ortak ifade |
| **42997300** | Derleme | Dorsal vagal kompleks (area postrema, NTS, DMV) **BBB'siz humoral kapı**, mikroglia |
| **42562142** | Sıçan | Median eminence'de oligodendrogenez → **kan–hipotalamus bariyeri** geçirgenliği ve glukoz algılama |

Sonuç: farklı kaynak sayısı **7 → 11**; 4 kenar eklendi. 42562142 zaten grafteydi (BBB ve hipotalamus düğümlerine), CVO'ya yeni bağlantı meşru yeniden kullanım.

## 2. Kavramsal bağlantı

CVO'lar, kanla beyin arasındaki "pencere"lerdir. Bu tur eklenen kaynaklar üç farklı CVO işlevini kapsıyor: **insülin algılama** (40864749), **susama/glukoz taşıma** (42740470), ve **bağışıklık/bariyer geçirgenliği** (42997300, 42562142). Bu, grafiğin `mek:BBB`, `mek:hipotalamus`, `mek:CBF` düğümleriyle zaten kurduğu bariyer ağına CVO'yu daha sağlam bağlıyor.

## 3. Dürüst kısıt

- Dört kaynağın **hiçbiri fruktoz test etmiyor**; CVO/bariyer biyolojisi.
- 42740470 SGLT2 inhibitörü bağlamında; ilaç mekanizması, §A.4 uyarınca tedavi önerisi değil.
- 40864749 ve 42997300 derleme; 42740470 ve 42562142 hayvan.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v121

| Ölçü | VA184 | VA185 |
|---|---|---|
| Kenar | 1025 | **1029** (+4) |
| Düğüm | 531 | **534** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 67646.6 > iştah 30856.7 > hipotalamus 25272.5 > leptin 21016.2 > POMC-AgRP 15120.2 > inflamasyon 11903.5.

## 5. AIKit iç-işleyiş bulgusu

Bu tur, ≥8 eşiğindeki 7 kaynaklı katmanı da tamamladı. Ama daha önemli bir gözlem: CVO kaynakları bir kez daha **kanıtın konusundan uzaklaşıp şekline** katkıda bulundu. Rule 7 hâlâ doğru soruyu soruyor, fakat eşik indirdikçe düğümler giderek daha periferik biyolojiye ait. Bu, kuralın kendisiyle değil **uygulama alanıyla** ilgili bir sınır: kaynak yoğunluğu, merkezî bir iddiayı desteklemek için değil, grafiğin kapsamını haritalamak için kullanılıyor. İki farklı amaç, tek bir kuralın adı altında karışmamalı.

## 6. VA44 → VA185 zinciri

VA44–VA184 → **VA185: CVO 7→11 kaynağa çıkarıldı (insülin algılama, SGLT2/susama, BBB'siz humoral kapı); 1029 kenar/534 düğüm; matris v121**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va185_cvo_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
