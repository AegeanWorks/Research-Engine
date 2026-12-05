# VA187 — FGF21 yeniden kaynakça çeşitlendi; matris v123

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; denetim sıfırdan, hiçbir "tükendi" yargısı devralınmadan.

## 1. Denetim

Bu turda önceki turların hiçbir sonucu devralınmadı; denetim graf dosyasından sıfırdan çalıştırıldı. Sonuç: 9 kaynaklı üç düğüm hâlâ vardı (`poliyol_yolu`, `ChREBP`, `FGF21`). Hedef `mek:FGF21` (15 kenar, **9 farklı kaynak**).

EPMC erişimi bu turda tarayıcı yerine doğrudan HTTPS GET ile yapıldı (tarayıcı tekrarlayan zaman aşımları verdi). Dört kaynak core abstract ile doğrulandı:

| PMID | Tür | Bulgular |
|---|---|---|
| **42401082** | **İnsan, yaşlı kadınlar** | Egzersizle FGF21/adiponektin değişimi; metabolik sendrom var/yok karşılaştırması |
| **42769059** | **İnsan, n=110 T2DM** | Plazma FGF21 ile intrakranial aterosklerotik stenoz ilişkisi |
| **42435974** | Derleme | FGF21 analogları MASH; β-klotho azalmasıyla FGF21 direnci |
| **42903659** | Fare | FGF21'in NAFLD'yi iyileştirmesi **cinsiyete ve diyet bileşimine bağlı** |

Sonuç: farklı kaynak sayısı **9 → 13**; 4 kenar eklendi.

## 2. Koşullu etki

42903659, FGF21'in etkisinin **cinsiyet ve diyet bileşimine bağlı** olduğunu gösteriyor — yani "FGF21 her bağlamda iyileştirir" iddiası desteklenmiyor. `PARTIAL_MEASUREMENT` olarak kaydedildi. Bu, VA177'de FGF21'in hipotalamus dışında etki ettiği bulgusuyla birlikte okunduğunda, düğümün artık iki ayrı sınır taşıyor: **anatomik** (ark beyin) ve **bağlamsal** (cinsiyet/diyet).

## 3. Dürüst kısıt

- 42769059 damar hastalığı odağı; FGF21'in metabolik rolü dolaylı.
- 42435974 tedavi odaklı derleme — §A.4 uyarınca mekanizma kanıtı olarak okundu, tedavi önerisi değil.
- 42401082 küçük yaşlı kadın kohortu; fruktoz yüklemesi yok.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v123

| Ölçü | VA186 | VA187 |
|---|---|---|
| Kenar | 1034 | **1038** (+4) |
| Düğüm | 538 | **542** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 69303.0 > iştah 31671.3 > hipotalamus 26314.2 > leptin 21279.2 > POMC-AgRP 15336.4 > inflamasyon 12091.5.

## 5. AIKit iç-işleyiş bulgusu

İki düzeltmeden (VA182, VA186) sonra bu turda farklı bir disiplin uygulandı: **denetim hiçbir önceki yargıyı devralmadan yeniden çalıştırıldı ve gerçekten yeni hedefler bulundu**. Ayrıca altyapı değişti: tarayıcı zaman aşımları nedeniyle EPMC erişimi doğrudan HTTPS GET'e geçti. Bu, sonucu etkilemedi — aynı EPMC core abstract verisi, farklı taşıma. Ama kayıt altında tutulmalı: doğrulama yöntemi değişirse, okunan kaynağın kimliği ve sürümü yeniden teyit edilmelidir.

## 6. VA44 → VA187 zinciri

VA44–VA186 → **VA187: denetim sıfırdan; FGF21 9→13 kaynağa çıkarıldı (iki insan kohortu, cinsiyet/diyet koşullu etki PARTIAL_MEASUREMENT); 1038 kenar/542 düğüm; matris v123**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va187_fgf21_kaynak2.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
