# VA290 — RS-fMRI kaynakça çeşitlendi (8. tur); matris v226

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; mütevazı etki, merkezi/genel obezite ayrımı ve aracılık analizi ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA289-kanonik-v214.csv dosyasından sıfırdan hesaplandı. 26-kaynak katmanında **RS_fMRI** (35 kenar) vardı; hedef RS_fMRI seçildi (son doğrudan hedef VA273'te 23→26 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va290.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42058712** (2026, Front Nutr) | n=776 genç yetişkin, dinamik FC | BMI ile görsel ağ baskın FC durumunun süresi ilişkili **ama etkiler mütevazı**; düğüm verimliliği değişkenliği azaldı. |
| **41213081** (2025, Aging Dis) | n=89 yaşlı, merkezi/genel obezite | **Merkezi** obezite ağ ayrışmasını azalttı, **genel obezite etkilemedi**; insulin direnci aracılık etti; kesitsel. |
| **40510501** (2025, Front Nutr) | HCP n=198 obez vs n=291 kontrol | rDLPFC/sol insula ICC ve fALFF anormal; FC BMI→yürütücü işlev ilişkisini kismen aracılık etti; noradrenalin/dopamin reseptör dağılımıyla ilişkili. |

Sonuç: farklı kaynak **26 → 29**; 7 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `resting-state fMRI+obesity+connectivity 2025-2026`, `rsFC+metabolic syndrome`, `rs-fMRI+no significant+BMI`, `rs-fMRI+test-retest+reliability`.
- **41213081** genel obezitede ağ etkisi olmadığını bildirdi → `MEASUREMENT_ABSENT` (yalnız merkezi obezite etkili).
- **42058712** ilişkileri 'mütevazı' olarak nitelendirdi → `PARTIAL_MEASUREMENT`.
- 42780438, 42129352, 41443331, 41128009, 39877891 zaten grafikte; 42415272 güvenilirlik sınırı VA273'te işlendi.
- Baskı ÖNCESİ 'test-retest reliability' kayıtları PMID'siz olduğu için elendi.

## 4. Kopru ve sınırlar

- **Mütevazı etki:** 42058712 büyük kohortta anlamlı ama küçük BMI-ağ dinamikleri ilişkisi verdi → tek başına güçlü iddia için `PARTIAL_MEASUREMENT`.
- **Merkezi≠genel:** 41213081 yalnızca abdominal yağın ağ ayrışmasını bozduğunu, genel obezitenin etkilemediğini gösterdi → bu ayrım ölçüm düzeyinde `MEASUREMENT_ABSENT`.
- **Aracılık:** 40510501 FC değişikliklerinin BMI ile yürütücü işlev arasında kısmi aracı olduğunu kaydetti → `PARTIAL_MEASUREMENT`; reseptör dağılımı korelasyonları moleküler katman ekledi.
- **Beşli açık:** üçü de insan kortikal/ağ rs-fMRI; hipotalamus ve fruktoz ölçülmedi → beş bileşen bir arada yok (K12e). Bu turda yeni köprü eklenmedi.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (genel obezite null'u; mütevazı etki) |
| Ö3 — beşli açık | **Tuttu** (hipotalamus/fruktoz yok) |
| Ö4 — kortikal/ağ ölçüm | **Tuttu** (üçü de kortikal/ağ düzeyi) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 10 adayın 10'u EPMC'de doğrulandı; 5'i zaten grafikte, baskı öncesi kayıtlar elendi |

## 6. Dürüst kısıt

İnsan kesitsel MRI kohortları; §A.4 korundu. Nedensellik çıkarılamaz; reseptör dağılımı korelasyonları dolaylı kanıttır. Ledger'a yazılmadı.

## 7. Graf ve matris v226

| Ölçü | VA289 | VA290 |
|---|---|---|
| Kenar | 1704 | **1711** (+7) |
| Düğüm | 849 | **852** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 144701.4 > iştah 78683.2 > hipotalamus 65423.8 > leptin 42051.1 > inflamasyon 28698.0 > POMC-AgRP 26306.8.

## 8. AIKit iç-işleyiş bulgusu

123 uygulamanın ardından rule 7, rs-fMRI için üç katmanı ayırıyor: büyük kohortta mütevazı dinamik FC ilişkileri, merkezi ama genel olmayan obezitenin ağ ayrışmasını bozması ve FC'nin BMI–biliş ilişkisindeki kısmi aracılığı. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA290 zinciri

VA44–VA289 → **VA290: RS-fMRI 26→29 kaynağa çıkarıldı (mütevazı dinamik FC, merkezi/genel obezite ayrımı, kısmi aracılık); 1711 kenar/852 düğüm; matris v226**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va290_rsfmri_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
