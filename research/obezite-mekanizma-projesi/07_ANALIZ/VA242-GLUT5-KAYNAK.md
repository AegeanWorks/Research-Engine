# VA242 — GLUT5 kaynakça çeşitlendi (4. tur); matris v178

**Tarih:** 2026-11-28
**Kural:** Ledger'a yazmaz; insan bağırsak ölçümü, hipotalamik GLUT5-bağımsız mekanizma ve bağırsak-ağırlıklı nedensellik ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA241-kanonik-v166.csv dosyasından sıfırdan hesaplandı. 19 kaynaklı en düşük mek grubu: fMRI_food_cue (22 kenar), **GLUT5 (25 kenar)**, hipotalamik_gliosis (29), KHK (25), PET (22), poliyol_yolu (24), RS_fMRI (22). Hedef GLUT5 (son doğrudan hedef VA224). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va242.md.

## 2. Doğrulanan kaynaklar

EPMC core HTTPS GET (EXT_ID tek kayıt doğrulaması), abstract üzerinden:

| PMID | Tür | Bulgular |
|---|---|---|
| **39059468** (2024, Adv Med Sci) | İnsan, n=106 çocuk/ergen | Duodenal biyopsilerde obez çocukların GLUT5 proteini daha yüksek (0.027±0.009 vs 0.011±0.006); insülin direnci ve metabolik sendromla ilişkilendirildi. **Duodenum, kesitsel.** |
| **35806073** (2022, IJMS) | Fare ICV glukoz + SIM-A9 mikroglia | ICV glukoz hipotalamik Gdnf mRNA'yı artırdı; SIM-A9'da yüksek glukoz Gdnf'i artırdı; **GLUT5 inhibitörü bu artışı bloke etmedi** → GLUT5-bağımsız mekanizma. |
| **41224716** (2026, FEBS J) | Fare, bağırsağa özgü Slc2a5 KO | HFD + %10/25 fruktoz 8 hafta → bağırsak GLUT5 yükseldi, karaciğer hasarı oluştu; bağırsak-spesifik KO ve 2,5-AM MASLD hasarını azalttı. **Bağırsak/karaciğer, HFD+fruktoz.** |

Sonuç: farklı kaynak **19 → 22**; 6 kenar eklendi. 41224716 için `mek:DNL` kenarı **yazılmadı**: kaynak DNL ölçmedi, ölçülmemiş bir sonlanım uydurulamaz.

## 3. K5 — ayrı aleyhte arama

Dört ayrı sorgu: `GLUT5+independent+glucose`, `knockout+no effect`, `not required+fructose`, `deletion+did not`.
- `independent+glucose` sorgusu **35806073'u** getirdi: GLUT5 inhibitörü glukoz kaynaklı Gdnf artışını bloke etmedi. Bu, 'GLUT5 hipotalamik glukoz algısında gerekli' varsayımını doğrudan kıran bir sonuç → `MEASUREMENT_ABSENT`.
- Aynı havuzdaki 41408829 (BAT), 40500435/41843684 (mikroglia), 42519336 (derleme) zaten grafikteydi; tekrar sayılmadı.
- `not required` havuzunda 33762003 (GLUT5, KHK'den bağımsız proliferasyon) çıktı ama tümör kompartmanı; seçilmedi.

## 4. Kopru ve sınırlar

- **İnsan kolu:** 39059468 gerçek insan ölçümü ama **duodenum**; hipotalamus, leptın veya iştah ölçülmedi. `EVIDENCE_LINK` + `PARTIAL_MEASUREMENT` ile sınırlandı; 'GLUT5 obezitede artar' cümlesi bağırsakla sınırlı.
- **Hipotalamus koprusu:** 35806073 ICV glukozla hipotalamik Gdnf ölçtü → `mek:hipotalamus` düğümüne `EVIDENCE_LINK`; GLUT5 düğümüne ise `MEASUREMENT_ABSENT`. Tek kaynak, zıt iki iddia: glukoz etkisi var, GLUT5 aracılığı yok.
- **Nedensellik:** 41224716 bağırsak-spesifik KO ile nedensellik kuruyor ama sonlanım karaciğer hasarı; merkezi iştah devresine aktarım yapılmadı (K12e/K12g).
- **Beşli açık:** insan + hipotalamus + GLUT5 + fruktoz + iştah/leptin hiçbir kayıtta bir arada değil.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — karşı-yön/null | **Tuttu** (35806073 GLUT5-bağımsız; 41224716 KO koruyucu) |
| Ö3 — beşli açık | **Tuttu** (insan kolu duodenum, fare kolu glukoz/HFD) |
| Ö4 — periferik adaylar | **Tuttu** (bağırsak, karaciğer; merkeze aktarım yok) |
| En çok yanlış çıkması beklenen Ö1 | Tuttu; literatür tükenmedi |
| Taban-oran (%30) | 8 adayın 8'i EPMC'de doğrulandı; 4'ü zaten grafikte → üyeliği kontrolü yine belirleyiciydi |

## 6. Dürüst kısıt

Üç kaydın ikisi hayvan, biri insan ama bağırsak kompartmanında. §A.4 korundu; 2,5-AM uygulaması kaynakta yapılmış deneysel müdahaledir, protokol önerisi değil. Ledger'a yazılmadı.

## 7. Graf ve matris v178

| Ölçü | VA241 | VA242 |
|---|---|---|
| Kenar | 1287 | **1293** (+6) |
| Düğüm | 705 | **708** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 114486.9 > iştah 51932.9 > hipotalamus 43380.2 > leptin 30897.1 > POMC-AgRP 20562.3 > inflamasyon 19203.6.

## 8. AIKit iç-işleyiş bulgusu

76 uygulamanın ardından rule 7, ölçülmemiş sonlanım kenarı üretme tuzağını bir kez daha gösterdi: 41224716 için DNL kenarı yazılabilir görünüyordu ama kaynak DNL ölçmediği için kenar çıkarıldı. Rule 7'nin çıktısı 'daha çok kenar' değil, 'ölçülen ne varsa onun tipi' olmalı.

## 9. VA44 → VA242 zinciri

VA44–VA241 → **VA242: GLUT5 19→22 kaynağa çıkarıldı (insan duodenal GLUT5 artışı, hipotalamik glukoz-Gdnf'in GLUT5-bağımsızlığı, bağırsak-spesifik KO'nun karaciğer koruması); 1293 kenar/708 düğüm; matris v178**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va242_glut5_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
