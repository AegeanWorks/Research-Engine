# VA179 — Serebral kan akımı düğümü kaynakça çeşitlendi; matris v115

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; ölçüm yöntemi çeşitliliği, kaynak çeşitliliğinin bir parçası.

## 1. Hedef

Yedinci kural ≥8 eşiğinde on ikinci kez uygulandı ve **son 4-kaynaklı düğümü** temizledi: `mek:CBF` (9 kenar, **4 farklı kaynak**). Dört kaynak EPMC core abstract ile doğrulandı — hepsi CBF'yi doğrudan ölçüyor:

| PMID | Tür | Bulgular |
|---|---|---|
| **42755846** | **İnsan, n=70** | 3T ASL MRI; normal-kilo/overweight/obez spektrumunda CBF, fonksiyonel ve beyaz madde mikroyapı anormallikleriyle birlikte |
| **42642765** | **İnsan, n=28** | WEPCAST MRI; T2D+obezitede BBB su geçirgenliği ve **global CBF** birlikte ölçüldü |
| **41712301** | **İnsan, n=81** | Hiperinsülinemik klamp + pCASL MRI; T1D'de bozulan nörovasküler–endokrin eşleşme |
| **42733142** | Sıçan | Hipotalamik SON'da tuz kaynaklı nörovasküler eşleşme (two-photon + PO₂); kalp yetmezliği NVC'yi yeniden programlıyor |

Sonuç: farklı kaynak sayısı **4 → 8**; 5 kenar eklendi. Graf **998 kenara** ulaştı.

## 2. Ölçüm yöntemi çeşitliliği

Bu turda dört kaynak CBF'yi dört farklı yöntemle ölçtü: **3D ASL** (42755846), **WEPCAST** (42642765), **pCASL + klamp** (41712301) ve **two-photon + PO₂** (42733142). Kaynak sayısı artarken ölçüm modu da çeşitlendi — bu, rule 6'nın (kanıt tipi) rule 7 ile (kaynak) etkileştiği nadir bir durum. 42642765 ayrıca `mek:BBB` düğümüne de bağlandı.

## 3. Kapsam sınırı

42733142 hipotalamusun supraoptik çekirdeğinde nörovasküler eşleşmeyi gösteriyor — ama **kalp yetmezliği** modelinde, fruktoz değil. `ANIMAL_MECHANISM` olarak eklendi ve kapsam sınırı kaydedildi. VA177/VA178'de olduğu gibi, merkezî iddiaya mesafeli bir kaynak dürüstçe sınırlandırıldı.

## 4. Graf ve matris v115

| Ölçü | VA178 | VA179 |
|---|---|---|
| Kenar | 993 | **998** (+5) |
| Düğüm | 506 | **510** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 61611.4 > iştah 28796.9 > hipotalamus 21980.5 > leptin 19992.7 > POMC-AgRP 14385.8 > inflamasyon 11341.8.

## 5. Dürüst kısıt

- Üç insan birincil kayıt, bir sıçan mekanizma çalışması.
- Hiçbiri fruktoz yüklemesi içermiyor; CBF ölçüm yöntemi olarak kullanıldılar.
- §A.4 korundu; ledger'a yazılmadı.

## 6. AIKit iç-işleyiş bulgusu

On iki uygulamanın sonunda ≥8 eşiğindeki 4-kaynaklı düğümler kalmadı. Kuralın bu eşikteki ömrü de tamamlandı; sırada 5-kaynaklı `mek:DNL` ve `mek:poliyol_yolu` var. Daha da önemlisi: bu tur kaynak çeşitliliğinin **ölçüm çeşitliliğini de** kapsayabileceğini gösterdi. Aynı değişkeni (CBF) dört farklı yöntemle ölçen çalışmalar, tek yöntemin tekrarlanmasından daha güçlü bir destek — ama yine de kanıtın *konusu* (metabolik hastalıkta CBF) değil, *şekli* hakkında.

## 7. VA44 → VA179 zinciri

VA44–VA178 → **VA179: CBF 4→8 bağımsız kaynağa çıkarıldı (dört farklı ölçüm yöntemi, üç insan çalışması); 998 kenar/510 düğüm; matris v115**.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va179_cbf_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
