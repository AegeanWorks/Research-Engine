# VA306 — CB1 kaynakça çeşitlendi (7. tur); matris v242

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; periferik antagonist, obezite/T2D ayrımı ve taurin koruması ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA305-kanonik-v230.csv dosyasından sıfırdan hesaplandı. 29-kaynak katmanında **CB1** (47 kenar) vardı; hedef CB1 seçildi (son doğrudan hedef VA288'de 26→29 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va306.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42965085** (2026, ACS Omega) | İnsan/fare hücre modeli, 24a | Kalıcı yüklü, nanomolar CB1 antagonisti insulin-stimule Akt fosforilasyonunu geri getirdi, lipolizi artırdı; rimonabant ile karşılaştırılabilir. |
| **42831899** (2026, Diabetologia) | Fare+insan VAT/SAT | 2-AG viseral yağda 1.9 kat fazla; **T2D, obezitenin kendisi değil** iltihap/lipit yolu genlerini düzenledi. |
| **41867680** (2026, Front Nutr) | HFD fare + 3T3-L1, taurin | eCB-CB1 baskısıyla lipojenik genler düştü, lipolitik genler arttı; yağ birikimi azaldı. |

Sonuç: farklı kaynak **29 → 32**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `CB1 receptor+obesity+liver`, `cannabinoid receptor 1+adipose+insulin`, `CB1 antagonist+not+weight loss`.
- **42965085** periferik antagonizmin merkezi yan etki olmadan etkili olduğunu gösterdi.
- **42831899** yalnızca obezitenin değil, insulin direncinin belirleyici olduğunu kaydetti → `MEASUREMENT_ABSENT`.
- 42135988 derleme olduğu için elendi; 42559446, 42776350, 42158822, 42513202, 42414306, 42196303 zaten grafikte.

## 4. Kopru ve sınırlar

- **Periferik hedef:** 42965085 CB1'in merkeze girmeden adiposit insulin sinyalini düzeltebildiğini gösterdi → hücresel model, `PARTIAL_MEASUREMENT`.
- **Obezite≠T2D:** 42831899 viseral endokannabinoid üretiminin obeziteyle değil insulin direnciyle ilişkili olduğunu gösterdi → `MEASUREMENT_ABSENT` + `mek:inflamasyon`, `mek:DNL` köprüleri.
- **Taurin:** 41867680 eCB-CB1 eksenini baskılayıp lipogenezi azalttı → `mek:DNL` köprüsü; koruyucu yön.
- **Beşli açık:** insan viseral doku ve fare/hücre modelleri; hipotalamus ve fruktoz ölçülmedi → beş bileşen bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (obezite tek başına belirleyici değil) |
| Ö3 — beşli açık | **Tuttu** (hipotalamus/fruktoz yok) |
| Ö4 — karaciğer/adipoz/CNS | **Kısmen tuttu** (adipoz/hücre; karaciğer/CNS bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | 9 adayın 9'u EPMC'de doğrulandı; 6'sı zaten grafikte, 1'i derleme elendi |

## 6. Dürüst kısıt

İnsan doku explantları, fare ve hücre kültürü; §A.4 korundu. 24a ve taurin deneysel uygulamalardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v242

| Ölçü | VA305 | VA306 |
|---|---|---|
| Kenar | 1877 | **1887** (+10) |
| Düğüm | 897 | **900** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 156078.2 > iştah 93530.3 > hipotalamus 73937.2 > leptin 43684.7 > inflamasyon 31754.7 > POMC-AgRP 27520.5.

## 8. AIKit iç-işleyiş bulgusu

139 uygulamanın ardından rule 7, CB1'i tek bir 'merkezi iştah reseptörü' anlatısından çıkarıyor: periferik blokaj adiposit insulin sinyalini düzeltebiliyor, viseral endokannabinoid artışı obeziteden çok insulin direncine bağlı ve taurin CB1-lipogenez eksenini baskılıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA306 zinciri

VA44–VA305 → **VA306: CB1 29→32 kaynağa çıkarıldı (periferik antagonist, obezite/T2D null'u, taurin koruması; iltihap/DNL köprüleri); 1887 kenar/900 düğüm; matris v242**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va306_cb1_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
