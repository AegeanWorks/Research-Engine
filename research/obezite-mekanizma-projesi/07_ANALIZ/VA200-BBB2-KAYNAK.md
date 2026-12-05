# VA200 — BBB kaynakça çeşitlendi (200. tur); matris v136

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; 1 saatlik akut etki, 21 günlük kronikten farklı.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:BBB` 13 kaynaklı en düşük düğümdü. EPMC HTTPS GET ile core abstract doğrulaması, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **40381494** | Fare | **Akut** yüksek-yağ/yüksek-şeker diyet, **1 saat** içinde bölgesel BBB kaçağı; doksorubisin geçişi artıyor |
| **41710590** | Fare | 12 hafta yüksek glisemik diyet; hipokampal mikrovasküler transkriptom, kurkumin modülasyonu |
| **42196588** | Fare | İnsülin ve GLP-1 reseptör agonistleri birbirlerinin BBB geçişini karşılıklı değiştiriyor |

Sonuç: farklı kaynak sayısı **13 → 16**; 4 kenar eklendi.

## 2. Yeni zaman ölçeği

40381494, BBB kaçağının **1 saat** içinde başladığını gösteriyor — seride görülen en kısa süreli etki. Karşılaştırma:

- **1 saat** (bu tur, 40381494): akut BBB kaçağı
- **5 dakika** (VA162, 42258747): insan hipotalamik fMRI yanıtı
- **0/30/180 dakika** (VA157, 42908474): hücre içi STAT3/ETV6
- **3/7/14/28 gün** (VA163, 42345444): hipotalamik kemokin profili
- **12/24/48 hafta** (VA199, 40076869): karaciğer HCC
- **21 hafta** (VA182, 41525196): fruktoz + p-AMPK

`TEMPORAL_CONTEXT` kenarı eklendi. Aynı değişkenin (BBB geçirgenliği) farklı zaman ölçeklerinde farklı davranması, "ne zaman ölçüldü?" sorusunun ne kadar temel olduğunu bir kez daha gösteriyor.

## 3. Dürüst kısıt

- Üç kaynak da hayvan; insan BBB verisi bu turda yok.
- 42196588 ilaç taşıma mekanizması; §A.4 tedavi önerisi değil.
- 41710590 kurkumin müdahalesi; mekanizma kanıtı.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v136

| Ölçü | VA199 | VA200 |
|---|---|---|
| Kenar | 1086 | **1090** (+4) |
| Düğüm | 579 | **582** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 79650.1 > iştah 35994.1 > hipotalamus 30750.5 > leptin 23137.4 > POMC-AgRP 16532.1 > inflamasyon 13735.3.

## 5. AIKit iç-işleyiş bulgusu

200 turun özeti: başlangıçta "hangi bağlantılar eksik?" diye soran süreç, zamanla "hangi bağlantıların hangi koşullarda geçerli olduğu?" sorusuna dönüştü. Rule 7'nin 33 uygulaması, kaynak sayısını artırırken aynı zamanda **iddianın kapsamını daralttı** — her yeni kayıt bir sınır, karşı kanıt veya zaman ölçeği getirdi. Graf büyüdükçe daha kesin değil, **daha ayrıntılı** hâle geldi. Bu, "daha fazla veri = daha fazla kesinlik" varsayımının aksini gösteren uzun vadeli bir gözlem.

## 6. VA44 → VA200 zinciri

VA44–VA199 → **VA200 (200. tur): BBB 13→16 kaynağa çıkarıldı (1 saatlik akut kaçak, 12 haftalık transkriptom, insülin/inkretin taşıma); 1090 kenar/582 düğüm; matris v136**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va200_bbb2_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
