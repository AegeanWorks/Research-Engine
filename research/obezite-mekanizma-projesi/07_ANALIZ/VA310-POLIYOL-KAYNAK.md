# VA310 — Poliyol yolu kaynakça çeşitlendi (7. tur); matris v246

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; çift enzim baskısı, bağırsak metaboliti koruması ve kalsiyum null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA309-kanonik-v234.csv dosyasından sıfırdan hesaplandı. 29-kaynak katmanının **son düğümü poliyol_yolu** (46 kenar) kaldı; hedef bu düğüm seçildi (son doğrudan hedef VA292'de 26→29 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va310.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **43085071** (2026, Eur J Med Chem) | Diyabetik sıçan, çift ALR2/SDH inhibitörü 6l | Sorbitol/fruktoz azaldı, myo-inozitol geri geldi; karaciğer/bobrek koruması ve antioksidan etki. |
| **42792145** (2026, Antioxidants) | Sıçan adipoz, soursop bağırsak metabolitleri | Fruktoz kaynaklı poliyol aktivasyonu, glutatyon/glioksalaz bozulması ve LOX artışı doza bağlı geri döndü. |
| **43027891** (2026, IJMS) | Tavşan lens, DHP3 AR inhibitörü | Opaklık %89.1, sorbitol %57.48 azaldı **ama kalsiyum değişmedi**; docking-potent korelasyonu yok. |

Sonuç: farklı kaynak **29 → 32**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `polyol pathway+aldose reductase+oxidative`, `sorbitol+diabetic+not+inhibitor`, `aldose reductase+adipose+insulin`.
- **43085071** ve **42792145** çift enzim/bağırsak metaboliti korumasını gösterdi.
- **43027891** lens opaklığı/sorbitol azalmasına karşın kalsiyumun değişmediğini kaydetti → `MEASUREMENT_ABSENT`.
- 42926079, 42548485, 42940272, 41998215 zaten grafikte; derlemeler elendi.
- Bir sorgu HTTP 000, biri timeout verdi; aynı REST uç noktaları `curl.exe --max-time` ile EXT_ID üzerinden okundu — kanıt boşluğu yok.

## 4. Kopru ve sınırlar

- **Çift enzim:** 43085071 ALR2 ve SDH'yi birlikte baskılayıp sorbitol/fruktozu düşürdü → `mek:fruktoz` köprüsü; klinik değil deneysel.
- **Bağırsak–adipoz:** 42792145 soursop fermantasyon metabolitlerinin fruktoz adipotoksisitesini geri çevirdiğini gösterdi → `mek:fruktoz`, `mek:inflamasyon` köprüleri.
- **Kalsiyum null'u:** 43027891 güçlü lens korumasına karşın kalsiyum içeriğini değiştirmedi → `MEASUREMENT_ABSENT`.
- **Beşli açık:** sıçan/tavşan kompartmanları; insan + hipotalamus + poliyol + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (kalsiyum değişmedi; docking korelasyonu yok) |
| Ö3 — beşli açık | **Tuttu** (merkezi/iştah ölçümü yok) |
| Ö4 — diyabet/komplikasyon/adipoz | **Tuttu** (böbrek/adipoz/lens) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişim sorunları curl ile aşıldı) |
| Taban-oran (%30) | 9 adayın 9'u EPMC'de doğrulandı; 4'ü zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Sıçan/tavşan in-vivo ve ex-vivo modelleri; §A.4 korundu. 6l, soursop metabolitleri ve DHP3 deneysel bileşiklerdir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v246

| Ölçü | VA309 | VA310 |
|---|---|---|
| Kenar | 1923 | **1933** (+10) |
| Düğüm | 909 | **912** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 159706.7 > iştah 95491.5 > hipotalamus 73970.0 > leptin 44411.8 > inflamasyon 33227.1 > POMC-AgRP 27805.6.

## 8. AIKit iç-işleyiş bulgusu

143 uygulamanın ardından rule 7, poliyol yolunu tek bir 'diyabet komplikasyon yolu' anlatısından çıkarıyor: iki enzimin birlikte baskısı fruktoz/sorbitolü düşürüyor, bağırsak metabolitleri adipotoksisiteyi geri çeviriyor ve lens koruması kalsiyum değişmeden gerçekleşiyor. Bu turdan sonra 29-kaynak katmanı da bitti.

## 9. VA44 → VA310 zinciri

VA44–VA309 → **VA310: poliyol_yolu 29→32 kaynağa çıkarıldı (çift ALR2/SDH baskısı, bağırsak metaboliti koruması, kalsiyum null'u); 1933 kenar/912 düğüm; matris v246; 29-kaynak katmanı temizlendi**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va310_poliyol_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
