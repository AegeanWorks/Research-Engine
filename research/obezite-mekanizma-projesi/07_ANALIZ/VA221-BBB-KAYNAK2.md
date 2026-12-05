# VA221 — BBB kaynakça çeşitlendi (2. tur); matris v157

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; aynı bariyer farklı hücre ve cinsiyette farklı değişiyor.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:BBB` 16 kaynaklı en düşük gruptaydı. EPMC tek kayıt HTTPS GET (timeout/503 sonrası) ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **41310161** | Fare ob/ob | Tek çekirdek RNA-seq, hipokampal nörovasküler ünite; obezite BBB geçirgenlik genlerini **cinsiyet ve hücre tipine özgü** değiştiriyor |
| **40159510** | **İnsan** | PET ile moleküler BBB geçirgenliğini ölçen yöntem; metabolik disfonksiyonda kullanım |
| **42451112** | İnsan derleme | Diyet iltihap indeksi (DII) ile bağırsak geçirgenliği ve BBB bütünlüğü kaybı |

Sonuç: farklı kaynak sayısı **16 → 19**; 5 kenar eklendi.

## 2. Hücre ve cinsiyet

41310161, aynı bariyerin obezitede **cinsiyete ve hücre tipine göre farklı** değiştiğini gösteriyor — endothelial ve mikroglial hücreler daha belirgin. `PARTIAL_MEASUREMENT` olarak kaydedildi: "BBB geçirgenliği arttı" cümlesi tek başına yetmiyor, **hangi hücre ve hangi cinsiyet** gerekiyor.

40159510 hem BBB hem **PET_beyin_metabolizma** düğümüne kenar yazdı — ölçüm yöntemi köprüsü (yerel hedef, küresel etki).

## 3. Dürüst kısıt

- 41310161 hayvan; 40159510 yöntem geliştirme; 42451112 derleme.
- Doğrudan fruktoz yüklemesi yok; kapsam notu kaydedildi.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v157

| Ölçü | VA220 | VA221 |
|---|---|---|
| Kenar | 1170 | **1175** (+5) |
| Düğüm | 642 | **645** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 97258.6 > iştah 42999.2 > hipotalamus 37144.2 > leptin 26694.7 > POMC-AgRP 18377.8 > inflamasyon 16084.7.

## 5. AIKit iç-işleyiş bulgusu

54 uygulamanın ardından, belirsizliklerin birikimi artık düğüm başına bir liste hâlini aldı: BBB için zaman (403/404 numaralı akut kayıtlar), ölçüm yöntemi (WEPCAST, PET), yön (42985128), cinsiyet/hücre tipi (41310161). Her yeni kaynak iddiayı basitleştirmiyor, **koşullandırıyor**. Graf bunu ayrı tip etiketleriyle tutuyor; tek bir "BBB hasarı" cümlesi mümkün değil.

## 6. VA44 → VA221 zinciri

VA44–VA220 → **VA221: BBB 16→19 kaynağa çıkarıldı (cinsiyet/hücre özgü obezite NVU, insan PET yöntemi, DII); 1175 kenar/645 düğüm; matris v157**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va221_bbb_kaynak2.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
