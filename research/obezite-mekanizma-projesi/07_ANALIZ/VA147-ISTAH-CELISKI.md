# VA147 — İştah çelişki denetimi: iki absans korundu; insan tokluk verisi; matris v83

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; takip çalışması bulmak geçmiş ölçümü değiştirmez.

## 1. Denetim

`mek:istah_davranis` (4 pozitif + 2 absans tipi) hedeflendi:

- **NCT03032120** `REGISTERED_NO_RESULTS` — portakal suyu postprandiyal leptin/iştah kaydı. EPMC'de yayını **bulunamadı**; kenar korundu.
- **PMID 26184340** `NEAR_MISS_PROTOCOL` — "meyve şekeri" etiketinin **algılanan sağlıklılığa** etkisi; yem alımı ölçülmemiş.

İkinci absans için bir **davranışsal takip** bulundu: **PMID 41245416**, aynı etiket temasında Becker–deGroot–Marschak açık artırmasıyla **ödeme istekliliği** ölçüyor. Ama bu, 26184340'ın ölçtüğü şeyi değiştirmiyor; `NEAR_MISS_PROTOCOL` kenarı **korundu**. Yani "bir konuda sonraki bir çalışma davranış ölçtü" ile "önceki çalışma davranış ölçtü" ayrı tutuldu.

## 2. Yeni insan kanıtları

| PMID | Tür | Bulgular |
|---|---|---|
| **30326587** | **İNSAN, n=77** | Çift-kör crossover: sükroz vs isomaltulose; tokluk VAS + sonraki enerji alımı + plazma glukoz 0/1/2 saat |
| **41057614** | **İNSAN RCT, n=341** | SWEET: tatlandırıcı ikamesi, ad libitum alım, kilo ve bağırsak mikrobiyotası (1 yıl) |
| 41245416 | İNSAN | Şekersiz etiketlerin ödeme istekliliğine etkisi |
| 34339507 | İnsan derlemesi | 50 kontrollü nadir şeker çalışması |

`mek:istah_davranis → mek:bagirsak_beyin_ekseni` köprüsü SWEET çalışmasından kuruldu.

## 3. Graf ve matris v83

| Ölçü | VA146 | VA147 |
|---|---|---|
| Kenar | 785 | **791** (+6) |
| Düğüm | 396 | **400** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 36439.6 > leptin 15494.4 > hipotalamus 15194.1 > **iştah 14589.9** > POMC-AgRP 10932.4 > iddia2263 6841.8. İştah, POMC-AgRP'yi 3.658 puan geçti.

## 4. Dürüst kısıt

- Hiçbir yeni kayıt saf fruktoz koluna sahip değil; sükroz/isomaltulose/tatlandırıcı çalışmaları.
- Absans kenarları korundu; "yayın bulunamadı" yokluk kanıtı değil, erişim sınırı.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

VA145'te bir kayıt absansının **yanlış yorumunu** düzelttik; VA147'de ise doğru bir absansın **geçerliliğini koruduk**, çünkü davranışsal bir takip çalışması bulunsa bile bu, önceki çalışmanın ölçümünü değiştirmiyor. Yani kural iki yönlü çalışıyor: hem hatalı absansı düzeltmek hem de doğru absansı korumak. Bir sonraki çalışma, öncekinin kapsamını genişletmez.

## 6. VA44 → VA147 zinciri

VA44–VA146 → **VA147: iştah absansları denetlendi (ikisi de korundu), insan tokluk/ödeme istekliliği/RCT kanıtları eklendi; 791 kenar/400 düğüm; matris v83**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va147_istah_celiski.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
