# VA322 — ürik_asit kaynakça çeşitlendi (11. tur); matris v258

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; insan hücre mekanizması, fare fibroz ekseni ve ters-yön MR ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA321-kanonik-v246.csv dosyasından sıfırdan hesaplandı. 31-kaynak katmanında yalnızca **ürik_asit** (50 kenar) kaldı; hedef ürik_asit seçildi (son doğrudan hedef VA303'te 28→31 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va322.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **40681749** (2025, Sci Rep) | İnsan karaciğer hücreleri, CRISPR urikaz | Atasal urikaz eklendi; hücre içi ürat düştü ve fruktoz kaynaklı TG artışı **önlendi**. |
| **42717509** (2026, Adv Sci) | Fare, genetik çoklu-vuruş hiperurisemi | Ürik asit NLRP3'ü aktive etti; GPX3 baskılandı, VCAM1+ Profib PT arttı; VCAM1 antikoru/selenyum fibrozu azalttı. |
| **42991583** (2026, Int J Hypertens) | İnsan, çift yönlü MR | SUA→HTN OR=1.215 **ama** HTN→SUA de OR=1.018; BMI %27.3 aracılık etti. |

Sonuç: farklı kaynak **31 → 34**; 8 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ayrı sorgu: `uric acid+fructose+knockout+liver`, `uric acid+not+cardiovascular risk+mendelian`, `serum uric acid+obesity+cohort+incident`.
- **42991583** etkinin ters yönde de (HTN→SUA) işlediğini gösterdi → karşı-yön/ters nedensellik.
- **43092846** süksinat takviyesinin XOD aktivitesini ve ürik asit üretimini artırdığını kaydetti → karşı manipülasyon.
- **40681749** ürikaz varlığının fruktoz TG artışını engellediğini verdi → mekanistik yön.
- 43016920, 42336330, 41555787, 41973151, 41525196, 42190810, 41998215 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **İnsan hücre mekanizması:** 40681749 ürikazın fruktoz kaynaklı trigliserid üretimini önlediğini gösterdi → `mek:fruktoz` köprüsü; in vitro, sistemik etki kurmaz.
- **Böbrek fibrozu:** 42717509 çözünür ürik asidi NLRP3/GPX3-VCAM1 ekseniyle ilişkilendirdi → `mek:inflamasyon` köprüsü; selenyum/antikor deneyseldir.
- **Ters yön MR:** 42991583 ilişkinin çift yönlü olduğunu ve BMI'nin aracılık ettiğini gösterdi → karşı-yön kaydı; gözlemsel/genetik, mekanizma kurmaz.
- **Beşli açık:** insan karaciğer hücre kültürü, fare böbrek ve MR kohortları; hipotalamus + ürik asit + fruktoz + iştah/leptin aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (ters yön MR; süksinat takviyesi karşı manipülasyon) |
| Ö3 — beşli açık | **Tuttu** (merkezi hipotalamik ölçüm yok) |
| Ö4 — karaciğer/böbrek/kohort | **Tuttu** (üçü de bu kompartmanlarda) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 7'si zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan hücre kültürü, fare modeli ve MR kohort analizleri; §A.4 korundu. CRISPR urikaz eklemesi, VCAM1 antikoru/selenyum ve süksinat deneysel uygulamalardır, öneri değil; MR gözlemsel nedensellik analizidir. Ledger'a yazılmadı.

## 7. Graf ve matris v258

| Ölçü | VA321 | VA322 |
|---|---|---|
| Kenar | 2046 | **2054** (+8) |
| Düğüm | 945 | **948** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 170413.8 > iştah 103546.6 > hipotalamus 80123.0 > leptin 45810.8 > inflamasyon 37031.1 > CBF 28767.4.

## 8. AIKit iç-işleyiş bulgusu

155 uygulamanın ardından rule 7, ürik_asit'i tek bir 'fruktozun zararlı ürünü' anlatısından çıkarıyor: urikaz geri eklenince fruktoz trigliserid etkisi kayboluyor, ürik asit böbrekte NLRP3/VCAM1 fibrozunu sürüyor ve nedensellik hipertansiyondan ürik asite de işliyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA322 zinciri

VA44–VA321 → **VA322: ürik_asit 31→34 kaynağa çıkarıldı (insan urikaz hücresi, fare NLRP3/GPX3-VCAM1, ters-yön MR; fruktoz/iltihap köprüleri); 2054 kenar/948 düğüm; matris v258**. 31-kaynak katmanı artık boş.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va322_urik_asit_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
