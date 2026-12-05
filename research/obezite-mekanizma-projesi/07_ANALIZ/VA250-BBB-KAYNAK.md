# VA250 — BBB kaynakça çeşitlendi (4. tur); matris v186

**Tarih:** 2026-11-28
**Kural:** Ledger'a yazmaz; açık BBB null sonucu, Notch mekanizması ve fruktoz+stres etkileşimi ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA249-kanonik-v174.csv dosyasından sıfırdan hesaplandı. 20 kaynaklı kalan mek grubunda **BBB** (24 kenar) vardı; hedef BBB seçildi (son doğrudan hedef VA221). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va250.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **40418654** (2025, Endocrinology) | Fare, kronik HFD | Obezite/hiperinsülinizm var **AMA** BBB bozulması yok; insulin/leptin/ghrelin taşınması değişmedi. Hipotalamusta leptinin lüminal bağlanması arttı, diğer beyin bölgelerinde azaldı. |
| **40186867** (2025, Cell Reports) | Fare, kısa süreli HFD | Hipotalamik endotelde Notch sinyali hızla azaldı, Glut1 ve glukoz alımı düştü; NotchIC bunları geri çevirdi, kaveol/BBB geçirgenliğini azalttı, hipotalamik insulin taşınmasını düşürdü. |
| **35565849** (2022, Nutrients) | Fare, %10 fruktoz + kronik stres | BBB ZO-1/claudin-5/okludin azaldı, hipokampal nörogenez geriledi; bağırsak kaynaklı SCFA'lar hasarı geri çevirdi. |

Sonuç: farklı kaynak **20 → 23**; 9 kenar eklendi (üç ayrı köprü).

## 3. K5 — ayrı aleyhte arama

Dört ayrı sorgu: `unchanged`, `not altered`, `leptin transport+no`, `fructose+damage`.
- `not altered` havuzunda **40418654** çıktı: bu seride BBB için en açık null sonuçlardan biri → `MEASUREMENT_ABSENT`.
- `leptin transport+no` havuzunda 30283080/29748097 (obez farelerde leptin taşınmasının sağlam olduğunu gösteren çalışmalar) görüldü; aynı yöndeki kanıt tekrar üretilmedi.
- `fructose+damage` havuzunda 35565849 seçildi; 33205422 (fruktoz+BBB hasarı) zaten grafikteydi, tekrar sayılmadı.

## 4. Kopru ve sınırlar

- **Üç köprü:** 40418654 leptinin lüminal bağlanmasını ölçtü → `mek:leptin`; 40186867 hipotalamik glukoz alımını ölçtü → `mek:hipotalamus`; 35565849 bağırsak SCFA'larını ölçtü → `mek:bagirsak_beyin_ekseni`. Tek turda BBB düğümü üç farklı komşuya bağlandı.
- **Null'un anlamı:** 40418654 BBB bozulmasını hiperglisemi olmadan bulamadı. 'Obezite BBB'yi bozar' cümlesi artık hiperglisemi/varlık koşuluna bağlı (`MEASUREMENT_ABSENT`).
- **Mekanizma:** 40186867 kısa süreli diyet geçişinde Notch'u belirledi; uzun süreli HFD kayıtlarıyla yan yana duruyor, `PARTIAL_MEASUREMENT`.
- **Beşli açık:** üçü de hayvan; insan + hipotalamus + BBB + fruktoz + iştah/leptin hiçbir kayıtta bir arada yok.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (40418654 BBB/taşıma null; 40186867 koruyucu Notch) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — yöntem/kompartman | **Tuttu** (hepsi hayvan, Evans blue/Notch/SCFA katmanları) |
| En çok yanlış çıkması beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 5 adayın 5'i EPMC'de doğrulandı; 2'si zaten grafikte |

## 6. Dürüst kısıt

Hayvan çalışmaları; fruktoz-a özgü olan yalnızca 35565849 ve o da kronik stresle birlikte. §A.4 korundu; NotchIC/SFCA uygulamaları kaynaklarda yapılmış deneysel müdahaleler, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v186

| Ölçü | VA249 | VA250 |
|---|---|---|
| Kenar | 1343 | **1352** (+9) |
| Düğüm | 729 | **732** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 118901.8 > iştah 56918.8 > hipotalamus 46955.4 > leptin 33204.4 > POMC-AgRP 21286.3 > inflamasyon 19863.2.

## 8. AIKit iç-işleyiş bulgusu

84 uygulamanın ardından rule 7, tek bir düğümün aynı turda üç farklı komşuya yazabildiğini gösterdi: 9 kenar, 3 kaynak. Kaynak sayısı 3 artsa da graf yapısı 9 yeni ilişki kazandı; 'kaç kaynak' ile 'kaç bağlantı' ayrı ölçüler.

## 9. VA44 → VA250 zinciri

VA44–VA249 → **VA250: BBB 20→23 kaynağa çıkarıldı (hiperglisemisiz obezitede BBB null, hipotalamik Notch mekanizması, fruktoz+stres hasarının SCFA ile geri dönüşü); 1352 kenar/732 düğüm; matris v186**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va250_bbb_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
