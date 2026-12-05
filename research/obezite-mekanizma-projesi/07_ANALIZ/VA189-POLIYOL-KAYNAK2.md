# VA189 — Poliyol yolu yeniden kaynakça çeşitlendi; matris v125

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; endojen fruktoz üretimi, serinin merkezî mekanizması.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:poliyol_yolu` 9 kaynaklı tek hedefti (8 hakemli + 1 Qeios preprint). EPMC HTTPS GET ile core abstract doğrulaması, dört yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **40040471** | Derleme | **Aldoz reduktaz**, glukozu poliyol yoluna sokarak **endojen fruktoz** üretiyor; fruktoz–ürik asit ekseni, NAFLD |
| **39891559** | Derleme | **Glukozelizin**, yalnızca fruktozdan oluşan spesifik AGE; poliyol yolu kaynaklı |
| **40321666** | **İnsan, n=80** | T2DM ± diyabetik retinopati; **miR-320 ile SORD aktivitesi güçlü negatif korelasyon** (r = −0.968) |
| **42511318** | Sıçan | Nohut flavonoidleri AR ve SORD'u baskılıyor — mekanizma, tedavi önerisi değil |

Sonuç: farklı kaynak sayısı **9 → 13**; 4 kenar eklendi. Artık **12 hakemli + 1 preprint**; preprint sayısı sabit kaldı.

## 2. Merkezî mekanizmaya dönüş

40040471 bu turun en önemli kaydı: poliyol yolunu yalnızca bir "kanıt tipi" olarak değil, projenin merkezî iddiasının ta kendisi olarak ele alıyor — **glukozdan endojen fruktoz üretimi**. VA180'de poliyol kaynaklarının tümü kanser modeli olduğu için kayıt dışı kalmıştı; bu tur kaynaklar yeniden merkezî eksene yaklaştı. 40321666 ayrıca düğümün ilk **insan SORD epigenetiği** verisini getirdi (Retinopati bağlamında, fruktoz yüklemesi yok).

## 3. Dürüst kısıt

- 40040471 ve 39891559 derleme.
- 40321666 insan ama diyabetik retinopati; fruktoz maruziyeti ölçülmedi.
- 42511318 müdahale içeriyor; §A.4 uyarınca tedavi önerisi değil.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v125

| Ölçü | VA188 | VA189 |
|---|---|---|
| Kenar | 1041 | **1045** (+4) |
| Düğüm | 545 | **549** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 71799.4 > iştah 32498.6 > hipotalamus 26565.6 > leptin 21449.6 > POMC-AgRP 15527.7 > inflamasyon 12253.5.

## 5. AIKit iç-işleyiş bulgusu

22 uygulamanın sonunda rule 7 hâlâ üretken: audit sıfırdan çalıştırıldığında gerçek bir hedef bulundu ve düğüm temizlendi. Ama bu tur ayrıca bir **geri dönüş** gösterdi: VA180'de merkezî iddiadan uzaklaşan kaynaklar (kanser modelleri), bu tur yeniden merkezî mekanizmaya (endojen fruktoz) yaklaştı. Bir düğümün kaynak kalitesi tek yönlü artmaz veya azalmaz; hangi kaynakların eklendiğine bağlı olarak dalgalanır. Bu yüzden her tur yeni kanıt okunmalı, önceki turun "bu düğüm artık çevresel" yargısı devralınmamalı.

## 6. VA44 → VA189 zinciri

VA44–VA188 → **VA189: poliyol yolu 9→13 kaynağa (12 hakemli+1 preprint) çıkarıldı; endojen fruktoz ve insan SORD epigenetiği eklendi; 1045 kenar/549 düğüm; matris v125**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va189_poliyol_kaynak2.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
