# VA188 — ChREBP yeniden kaynakça çeşitlendi; matris v124

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; nedensel kanıt, ilaç önerisi değildir.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; 9 kaynaklı `mek:ChREBP` hâlâ listedeydi. EPMC HTTPS GET ile core abstract doğrulaması, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **41973151** | Fare + insan HK2 hücresi | **ChREBP-β**, fruktoz kaynaklı renal tübül bozukluğunu ATF4/ER stresi ve mitokondriyal disfonksiyonla artırıyor |
| **43024666** | Fare + insan hücre | ChREBP, diyabetik böbrek hastalığının **nedensel sürücüsü**; genetik ablasyon ve küçük molekül inhibisyonu koruyucu |
| **42644248** | Fare | Hepatosit ChREBP'i ApoM baskılayarak kardiyak remodeling yapıyor (organlar arası etki) |

Sonuç: farklı kaynak sayısı **9 → 12**; 3 kenar eklendi.

## 2. Ret

**42509861** (kafe kabuğu/fruktoz, sıçan) doğrulandı ama core abstract'ta **ChREBP geçmiyor** — yalnızca SGLT1/GLUT2/GLUT5 ve tat reseptörleri. Düğüme eklenmedi. Aynı disiplin VA166, VA170, VA176 ve VA184'te de uygulanmıştı.

## 3. Dürüst kısıt

- 43024666 genetik ablasyon ve D-532 inhibitörü içeriyor; bu bir **mekanizma kanıtı**, §A.4 uyarınca tedavi önerisi değil.
- 41973151 fruktoza özgü, bu turun en doğrudan kaydı.
- 42644248 kardiyak remodeling; hipotalamus/iştah iddiasına uzak.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v124

| Ölçü | VA187 | VA188 |
|---|---|---|
| Kenar | 1038 | **1041** (+3) |
| Düğüm | 542 | **545** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 70584.8 > iştah 31874.7 > hipotalamus 26392.6 > leptin 21357.9 > POMC-AgRP 15419.0 > inflamasyon 12171.4.

## 5. AIKit iç-işleyiş bulgusu

Bu turda iki farklı kanıt sınıfı bir arada: 41973151 **fruktoz spesifik** bir mekanizma, 43024666 ise **nedensel** (knockout + inhibitor). Ama ikisi de böbrek; projenin merkezî hipotalamus/iştah eksenine uzak. ChREBP düğümü giderek **karaciğer–böbrek–kalp ekseninin** düğümü hâline geliyor — bu bir kusur değil, grafiğin gerçek kapsamını yansıtıyor. Kaynak yoğunluğu kuralı, merkezî iddiayı güçlendirmediği halde düğümü doğru bir şekilde tanımlıyor.

## 6. VA44 → VA188 zinciri

VA44–VA187 → **VA188: ChREBP 9→12 kaynağa çıkarıldı (fruktoz-spesifik ChREBP-β + nedensel knockout; ilgisiz özet ret); 1041 kenar/545 düğüm; matris v124**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va188_chrebp_kaynak2.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
