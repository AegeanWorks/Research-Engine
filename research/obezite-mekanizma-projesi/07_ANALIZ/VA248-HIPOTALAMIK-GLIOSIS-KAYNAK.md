# VA248 — Hipotalamik gliosis kaynakça çeşitlendi (4. tur); matris v184

**Tarih:** 2026-11-28
**Kural:** Ledger'a yazmaz; maruziyet özgüllüğü, gliosisın iyileştirici yönü ve geri dönüşüm ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA247-kanonik-v172.csv dosyasından sıfırdan hesaplandı. 19 kaynaklı kalan tek mek düğümü **hipotalamik_gliosis** (29 kenar) idi; hedef bu düğüm seçildi (son doğrudan hedef VA227). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va248.md.

## 2. Doğrulanan kaynaklar

EPMC core HTTPS GET (EXT_ID tek kayıt doğrulaması), abstract üzerinden:

| PMID | Tür | Bulgular |
|---|---|---|
| **38273035** (2024, Int J Obes) | Çocuk n=306 (ABCD) | Anne **diyabeti** in utero maruziyeti MBH/amigdala T2 oranını artırdı (β=0.05, p=0.02), adipoziteden bağımsız; anne **hipertansiyonu** anlamlı değil (p=0.13). |
| **40741982** (2025, Am J Physiol Cell Physiol) | Obez fare, time-restricted feeding | TRF glukoz toleransını belirgin iyileştirdi **ama** hipotalamik gliosis belirteçlerini artırdı; sistemik/ICV BHB ne gliosis ne glukozu değiştirdi; yem alımında geçici azalma. |
| **37053049** (2023, Am J Physiol Endocrinol Metab) | Erkek fare ORX+HFHS + insan n=41 | Androgen eksikliği MBH astrogliosisini artırdı; santral DHT önledi (T kısmi); insanlarda MBH gliosis plazma lipitleriyle pozitif ilişkili. |

Sonuç: farklı kaynak **19 → 22**; 7 kenar eklendi.

## 3. K5 — ayrı aleyhte arama

Dört ayrı sorgu: `reversible`, `not associated`, `paradoxically`, `MBH gliosis+children`.
- `reversible` sorgusu 24914942 (HFD gliosisinin geri dönebilirliği) sonucunu getirdi; bu kayıt zaten grafikte, tekrar sayılmadı.
- `not associated` havuzunda **40741982** çıktı: gliosis artarken glukoz iyileşiyor → 'gliosis her zaman zararlı' anlatısı bu kayıtla kırıldı.
- 37572666 (mikroglia NF-κB azaltılması kiloyu düşürüp glukozu kötüleştiriyor) aynı paradoksun başka bir örneği; ayrı kenar üretilmedi.
- `MBH gliosis+children` havuzunda 38273035 seçildi; 36095276/34734493 aynı kohort ailesi, üretilmedi.

## 4. Belirsizlik kataloğu

- **Maruziyet özgüllüğü:** 38273035 anne diyabetinde gliosis var, hipertansiyonda yok → `PARTIAL_MEASUREMENT`. 'Gestasyonel stres gliosis yapar' cümlesi maruziyet türüne bağlı.
- **İyileştirici yön:** 40741982 glukoz iyileşirken gliosis artıyor → `ANIMAL_MECHANISM` + `PARTIAL_MEASUREMENT` yerine zıt yön açıkça kaydedildi; BHB uygulaması etkisiz → `MEASUREMENT_ABSENT`. Aynı kayıt geçici yem azalması ölçtüğü için iştah düğümüne de yazdı.
- **Geri dönüşüm/cinsiyet:** 37053049 santral DHT ile astrogliosis önlendi; yalnızca erkek fareler ve insan korelasyonu (n=41) → `PARTIAL_MEASUREMENT`.
- **Beşli açık:** insan çocuk kohortu var ama fruktoz maruziyeti, leptin ve iştah ölçülmedi.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (TRF gliosis↑/glukoz iyileşirken gliosis↑; BHB null; HTN-exposed null) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — fruktoz-a özgü olmayan adaylar | **Tuttu** (maternal DM, HFD/TRF, androgen eksikliği; K12g) |
| En çok yanlış çıkması beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 5 adayın 5'i EPMC'de doğrulandı; 3'ü seçildi; 40240914 zaten grafikteydi |

## 6. Dürüst kısıt

İnsan kanıtı MRI korelasyonları, deneysel kanıt farelerde; hiçbiri fruktoz maruziyeti ölçmedi. §A.4 korundu; DHT/BHB uygulamaları kaynaklarda yapılmış deneysel müdahaleler, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v184

| Ölçü | VA247 | VA248 |
|---|---|---|
| Kenar | 1330 | **1337** (+7) |
| Düğüm | 723 | **726** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 117600.9 > iştah 56311.8 > hipotalamus 45979.4 > leptin 32401.2 > POMC-AgRP 21065.0 > inflamasyon 19761.8.

## 8. AIKit iç-işleyiş bulgusu

82 uygulamanın ardından 19 kaynaklı mek grubu tamamlandı. Rule 7 bu turda 'iyileşme ile birlikte artan gliosis' ve 'aynı annenin farklı maruziyetlerinde farklı sonuç' kategorilerini ekledi. Düğüm artık tek bir 'gliosis kötüdür' cümlesine indirgenemiyor.

## 9. VA44 → VA248 zinciri

VA44–VA247 → **VA248: hipotalamik gliosis 19→22 kaynağa çıkarıldı (maternal diyabet özgüllüğü, TRF'te gliosis artışıyla glukoz iyileşmesi ve BHB null, androgen eksikliğinde santral DHT ile geri dönüşüm); 1337 kenar/726 düğüm; matris v184**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va248_gliosis_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
