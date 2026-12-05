# VA197 — CBF kaynakça çeşitlendi (3. tur); matris v133

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; yüksek kalorili diyetin "koruyucu" çıktığı model de var.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:CBF` 12 kaynaklı en düşük gruptaydı (VA179 ve VA186'dan sonra üçüncü tur). EPMC HTTPS GET ile core abstract doğrulaması, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **42554911** | Fare | Obezitenin **başlama yaşı ve süresi** serebral perfüzyonu farklı etkiliyor; erken başlangıç kortikal perfüzyon ve hipokampal damar karmaşıklığını azaltıyor |
| **42321267** | Fare Apoe−/− | Hiperlipidemi, RIPK1 yoluyla hipokampal iltihap ve damar kaybı yapıyor |
| **41017546** | Sıçan TgF344-AD | **Yüksek kalorili diyet**, AD sıçanlarında hipokampal CBF eksikliklerini **düzeltiyor** |

Sonuç: farklı kaynak sayısı **12 → 15**; 5 kenar eklendi.

## 2. Karşı kanıt

41017546, "obezite biliş için risk faktörüdür" anlatısına karşı: aynı yüksek-kalorili diyet bu AD modelinde nörovasküler kuplajı iyileştiriyor. `ANIMAL_MECHANISM` ile birlikte `PARTIAL_MEASUREMENT` olarak kaydedildi. §A.4 uyarınca bu bir diyet önerisi değil; bağlama özgü bir mekanizma gözlemi.

Bu, serinin CBF düğümündeki iç gerilimi artırıyor: VA179'ta obeziteyle perfüzyon azalması, VA186'da insülin duyarlılığı, burada ise yüksek kalorinin düzeltmesi. Üç farklı bağlam, tek bir "CBF azalır" özetine indirgenemez.

## 3. Zaman boyutu

42554911, obezitenin **ne zaman başladığı** ve **ne kadar sürdüğü**nin sonucu değiştirdiğini gösteriyor — VA162–163, VA194 ve VA190'daki zaman temasının CBF kolundaki karşılığı. `TEMPORAL_CONTEXT` kenarı eklendi.

## 4. Graf ve matris v133

| Ölçü | VA196 | VA197 |
|---|---|---|
| Kenar | 1072 | **1077** (+5) |
| Düğüm | 570 | **573** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 76671.8 > iştah 35492.6 > hipotalamus 30254.4 > leptin 22765.5 > POMC-AgRP 16240.7 > inflamasyon 13075.1.

## 5. Dürüst kısıt

- 42554911 ve 42321267 hayvan; 41017546 sıçan AD modeli. Bu turda insan verisi yok.
- 41017546 müdahale içeriyor; §A.4 tedavi önerisi değil.
- §A.4 korundu; ledger'a yazılmadı.

## 6. AIKit iç-işleyiş bulgusu

30 uygulamanın ardından rule 7 hâlâ yeni bilgi üretiyor ama çıktılar gittikçe **karşı kanıt ve bağlam ayrımı** biçiminde: AMPK (3 okuma), CBF (3 okuma), GLP1R devreleri, CB1 yolları. Kuralın değeri artık "daha çok kaynak" değil, **tek bir düğümün altında yatan farklı mekanizmaları ayırmak**. Graf, her okumayı ayrı kenar tipiyle tutuyor.

## 7. VA44 → VA197 zinciri

VA44–VA196 → **VA197: CBF 12→15 kaynağa çıkarıldı (obezite başlangıç yaşı, hiperlipidemi RIPK1, yüksek kalorili diyetin koruyucu çıktığı karşı kanıt); 1077 kenar/573 düğüm; matris v133**.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va197_cbf3_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
