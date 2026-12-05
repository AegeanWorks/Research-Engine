# VA257 — CBF kaynakça çeşitlendi (4. tur); matris v193

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; kumulatif metabolik yük, cinsiyet hormonu null'u ve çoklu karşılaştırma sınırı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA256-kanonik-v181.csv dosyasından sıfırdan hesaplandı. 21 kaynaklı mek grubunda **CBF** (33 kenar) vardı; hedef CBF seçildi (son doğrudan hedef VA236). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va257.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42972888** (2026, Diabetes Obes Metab) | İnsan n=1233 Kailuan | Kumulatif metabolik yük (SKB, glukoz, LDL, BMI, CRP) ile tüm beyin ve bölgesel CBF **daha düşük**, beyin hacmi daha düşük, CSVD yükü daha yüksek. |
| **40886675** (2025, J Diabetes Complications) | İnsan n=215 Look AHEAD | Postmenopozal kadınlarda saptanabilir testosteron beyin hacmi/ICV oranıyla ilişkili (yaş/BMI ile zayıfladı); **estradiol veya testosteron CBF ile ilişkili değil**, erkeklerde hiçbir beyin ölçümüyle ilişki yok. |
| **42157314** (2026, Alz Res Ther) | İnsan n=1894 Kailuan | Metabolik parametre değişkenliği düşük CBF ve MoCA ile ilişkili; çoklu karşılaştırma sonrası **yalnızca total WM CBF** anlamlı kaldı ve arabuluculuk gösterdi. |

Sonuç: farklı kaynak **21 → 24**; 6 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `sex hormones+not`, `metabolic burden+no`, `CBF+fructose+human`, `obesity+unchanged`.
- `sex hormones+not` havuzunda **40886675** çıktı: hormonlar CBF'yi öngörmüyor → `MEASUREMENT_ABSENT`.
- `CBF+fructose+human` **0 hit** verdi; bu, merkezi iddiadaki insan CBF+fruktoz boşluğunun doğrudan arama kanıtı.
- 42628375/38914735/41327603 zaten grafikte; tekrar sayılmadı.

## 4. Belirsizlik kataloğu

- **Kumulatif yük:** 42972888 tek bir maruziyet değil, beş metabolik değişkenin faktör analiziyle bileşimi ölçtü → `PARTIAL_MEASUREMENT`; 'fruktoz CBF'yi düşürür' cümlesi bu kayıtla desteklenmez.
- **Hormon null:** 40886675 cinsiyet hormonlarının CBF ile ilişkisini bulmadı; sadece beyin hacminde zayıf bir ilişki var → aynı kaynakta `EVIDENCE_LINK` + `MEASUREMENT_ABSENT`.
- **Çoklu karşılaştırma:** 42157314 birçok bölgede etki bulup düzeltme sonrası tek bölge bıraktı; 'CBF her yerde azalır' hükmü bu istatistiksel sınırla `PARTIAL_MEASUREMENT`.
- **Beşli açık:** üçü de insan ama hipotalamus, fruktoz ve iştah/leptin bir arada ölçülmedi.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (40886675 hormon-CBF null; 42157314 düzeltme sonrası tek bölge) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — ASL/PET yöntem sınırı | **Tuttu** (ASL-CBF ölçümleri; fruktoz-a özgü maruziyet yok) |
| En çok yanlış çıkması beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 6 adayın 6'sı EPMC'de doğrulandı; 3'ü zaten grafikte |

## 6. Dürüst kısıt

Kohortlar korelasyonel; metabolik yük bileşik bir değişken. §A.4 korundu; müdahale önerisi yok. Ledger'a yazılmadı.

## 7. Graf ve matris v193

| Ölçü | VA256 | VA257 |
|---|---|---|
| Kenar | 1396 | **1402** (+6) |
| Düğüm | 750 | **753** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 123554.5 > iştah 61230.0 > hipotalamus 51833.1 > leptin 34491.0 > POMC-AgRP 21895.0 > inflamasyon 20374.7.

## 8. AIKit iç-işleyiş bulgusu

90 uygulamanın ardından rule 7, CBF'yi tek bir 'obezite kan akışını düşürür' hükmünden çıkarıyor: bileşik metabolik yük, cinsiyet hormonu null'u ve istatistiksel düzeltme sonrası bölge daralması aynı düğümde ayrı tiplerle duruyor. İnsan fruktoz+CBF araması 0 hit.

## 9. VA44 → VA257 zinciri

VA44–VA256 → **VA257: CBF 21→24 kaynağa çıkarıldı (kumulatif metabolik yük, hormon-CBF null, WM-CBF arabuluculuğu); 1402 kenar/753 düğüm; matris v193**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va257_cbf_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
