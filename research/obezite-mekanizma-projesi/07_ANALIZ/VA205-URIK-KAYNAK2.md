# VA205 — Ürik asit kaynakça çeşitlendi (2. tur); matris v141

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; ürik asit belirti mi, sürücü mü? Belirsiz.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:ürik_asit` 13 kaynaklı en düşük düğümdü. EPMC toplu sorgusu HTTP 503 verdi; tek kayıt HTTPS GET ile doğrulama yapıldı. Üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **42190810** | Derleme (multi-omik) | Ürik asidin aktif rolü: endotel disfonksiyonu, oksidatif stres, iltihap, **insülin direnci**, RAAS |
| **42688589** | Sistematik derleme | CKD'de ürik asit **risk belirtisi mi yoksa değiştirilebilir sürücü mü** belirsizliği |
| **42078997** | **İnsan, n=44.609** | Çok merkezli kohort; gebelik <20 hafta serum ürik asit ve GDM, + Mendelian randomizasyon |

Sonuç: farklı kaynak sayısı **13 → 16**; 4 kenar eklendi.

## 2. Nedensellik belirsizliği

42688589 tam olarak serinin tekrar eden sorusunu soruyor: ürik asit bir **belirti** mi (böbrek fonksiyonu bozulunca yükselir) yoksa hastalığın **sürücüsü** mü? Sistematik derleme bunu çözülmüş saymıyor. `PARTIAL_MEASUREMENT` olarak kaydedildi — yani düğüm, "ürik asit yüksekliği zararlıdır" iddiasını olduğu kadar **bu iddianın kanıtlanamamış olduğunu** da taşıyor.

Buna karşılık 42190810 mekanistik bir rol öne sürüyor (endotel, oksidatif stres, insülin direnci). İki kayıt birlikte: mekanizma önerisi var, nedensel kanıt kesin değil.

## 3. Dürüst kısıt

- 42078997 insan ama GDM bağlamı; fruktoz yüklemesi yok.
- 42688589 ve 42190810 derleme.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v141

| Ölçü | VA204 | VA205 |
|---|---|---|
| Kenar | 1104 | **1108** (+4) |
| Düğüm | 594 | **597** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 84227.8 > iştah 37403.2 > hipotalamus 31530.9 > leptin 24281.9 > POMC-AgRP 16957.4 > inflamasyon 14068.3.

## 5. AIKit iç-işleyiş bulgusu

38 uygulamanın ardından rule 7, kayıt tipi açısından bir olgunluğa erişti: bir düğüme eklenen kaynaklar artık rutin olarak üç kategoride geliyor — destekleyen mekanizma, sınır/karşı kanıt, ve yöntemsel not (EPMC 503, tek kayıt GET). Graf bunların hepsini ayrı kenar tipleriyle tutuyor. "Kaynak sayısı" tek başına bu zenginliği yansıtmıyor; raporlarda tip dağılımını okumak gerekiyor.

## 6. VA44 → VA205 zinciri

VA44–VA204 → **VA205: ürik asit 13→16 kaynağa çıkarıldı (multi-omik mekanizma, nedensellik belirsizliği PARTIAL, 44.609 kadınlı kohort); 1108 kenar/597 düğüm; matris v141**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va205_urik_kaynak2.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
