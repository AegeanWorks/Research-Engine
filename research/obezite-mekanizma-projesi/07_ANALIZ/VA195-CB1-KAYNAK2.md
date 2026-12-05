# VA195 — CB1 yeniden kaynakça çeşitlendi; matris v131

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; aynı reseptör farklı sinir yollarında farklı işlev görüyor.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:CB1` 11 kaynaklı son düğümlerden biriydi. EPMC HTTPS GET ile core abstract doğrulaması, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **42158822** | Fare hepatosit | **İnsülin**, ERK yoluyla lizozomal degradeyi baskılayıp CB1R ekspresyonunu artırıyor (zaman + doz bağımlı) |
| **40777046** | Fare | Diyete bağlı CB1; **splanksnik** (vagal değil) afferentler anorektik etkiyi taşıyor |
| **42451754** | **İnsan hücre** | CNR1 promotoru nöronal/böbrek/kolon hücrelerinde haritalandı; cAMP aktiviteyi baskılıyor |

Sonuç: farklı kaynak sayısı **11 → 14**; 4 kenar eklendi.

## 2. İki ayrışma

Bu turda iki ayrı "ayrışma" kaydı var:

1. **42158822**: hiperinsülinemi CB1R'yi artırıyor — yani CB1 sadece " açlık sinyali" değil, **insülin direnciyle beslenen bir geri besleme** parçası.
2. **40777046**: aynı reseptör splanksnik yolda iştahı baskılıyor, vagal yolda değil — VA193'teki NTS/AP GLP1R ayrışmasının CB1 versiyonu.

40777046 hem `ANIMAL_MECHANISM` hem `PARTIAL_MEASUREMENT` ile kaydedildi: ilaç (rimonabant) bağlamında olumlu kilo kaybı var ama devre ayrışması "CB1 iştahı baskılar" ifadesini fazla basitleştiriyor.

## 3. Dürüst kısıt

- 40777046 ilaç içeriyor; §A.4 uyarınca mekanizma kanıtı, tedavi önerisi değil.
- 42451754 promoter/transkripsiyon çalışması; sistemik etki değil.
- 42158822 hücre + fare; fruktoz yüklemesi yok.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v131

| Ölçü | VA194 | VA195 |
|---|---|---|
| Kenar | 1064 | **1068** (+4) |
| Düğüm | 564 | **567** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 75971.9 > iştah 35170.4 > hipotalamus 28693.7 > leptin 22478.0 > POMC-AgRP 16068.3 > inflamasyon 12913.5.

## 5. AIKit iç-işleyiş bulgusu

Son birkaç turda tekrar eden bir örüntü var: kaynak sayısını artıran yeni kayıtlar, düğümün **iç ayrışmasını** gösteriyor (AMPK akut/kronik, CVO NTS/AP, CB1 splanksnik/vagal). Yani rule 7'nin getirdiği bilgi artık "daha fazla destek" değil, **"tek bir iddianın altında birden fazla mekanizma var"** şeklinde. Graf, bu ayrışmaları birbirinden ayrı kenar tipleriyle tutarak tek bir ortalama anlatıya düşmekten kaçınıyor.

## 6. VA44 → VA195 zinciri

VA44–VA194 → **VA195: CB1 11→14 kaynağa çıkarıldı (insülin-CB1R geri beslemesi, splanksnik/vagal ayrışması, insan CNR1 promotoru); 1068 kenar/567 düğüm; matris v131**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va195_cb1_kaynak2.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
