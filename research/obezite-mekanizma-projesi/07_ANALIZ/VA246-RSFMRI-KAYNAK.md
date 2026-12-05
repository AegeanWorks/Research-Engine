# VA246 — RS-fMRI kaynakça çeşitlendi (3. tur); matris v182

**Tarih:** 2026-11-28
**Kural:** Ledger'a yazmaz; boylamsal yeme davranışı öngörüsü, adaptif bağlantı artışı ve küçük etki büyüklüğü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA245-kanonik-v170.csv'den sıfırdan hesaplandı. 19 kaynaklı kalan mek grubunda **RS_fMRI** (22 kenar) vardı; hedef bu düğüm seçildi (son doğrudan hedef VA216). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va246.md.

## 2. Doğrulanan kaynaklar

EPMC core HTTPS GET (EXT_ID tek kayıt doğrulaması), abstract üzerinden:

| PMID | Tür | Bulgular |
|---|---|---|
| **39877891** (2025, Int J Clin Health Psychol) | Çocuk n=90, 1 yıllık izlem | rs-fMRI + spDCM: aşırı kilolu çocuklarda sağ hipokampus→sol postcentral inhibitif etki güçlü, ters yön zayıf; bu örüntü 1 yıl sonraki BMI ve **yeme-yaklaşma davranışını** öngördü. |
| **41128009** (2025, Obesity) | Kadın n=60 abdominal obezite | Güçlü iştah alt tipinde frontoparietal/angular FC azaldı; **orta iştah alt tipinde DMN–FPN FNC arttı** (adaptif yorum). Kesitsel, yalnızca kadın. |
| **42780438** (2026, Front Aging Neurosci) | İnsan n=223 orta yaş MetS | DMN içi bağlantıda mütevazı azalma (partial η²=0.035); abdominal obezite ve düşük HDL öne çıktı; yaş/cinsiyet etkileşimleri. |

Sonuç: farklı kaynak **19 → 22**; 8 kenar eklendi.

## 3. K5 — ayrı aleyhte arama

Dört ayrı sorgu: `no significant`, `appetite+no differences`, `DMN+increased connectivity`, `MetS+modest`.
- `no differences` havuzunda 40893427 (SCFA–mezolimbik rsFC ilişkisi yok) çıktı ama bu kayıt VA175'ten beri grafikte; tekrar sayılmadı.
- `appetite` havuzunda **41128009** çıktı: orta iştah grubunda bağlantı artışı, güçlü iştah grubunda azalma. Tek bir 'obezite bağlantıyı azaltır' hükmü bu kayıtla kırıldı.
- `modest` sorgusu **42780438'i** getirdi; etki büyüklüğü kayda açıkça yazıldı.

## 4. Kopru ve sınırlar

- **Zaman ve davranış:** 39877891 boylamsal; `TEMPORAL_CONTEXT` yazıldı. Aynı kayıt hipokampus ve iştah düğümlerine de `EVIDENCE_LINK` yazdı (yeme-yaklaşma davranışı ölçüldü).
- **Adaptif yön:** 41128009 orta iştah grubunda bağlantı artışı → `PARTIAL_MEASUREMENT`; cinsiyet ve kesitsel tasarım korundu.
- **Küçük etki:** 42780438 partial η²=0.035; 'MetS beyni bozar' genellemesi bu etki büyüklüğüyle sınırlandı (`PARTIAL_MEASUREMENT`).
- **Beşli açık:** üçü de insan ama hiçbirinde fruktoz maruziyeti veya hipotalamik rs-fMRI ölçümü yok.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (41128009 adaptif artış; 42780438 küçük etki) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — fruktoz-a özgü olmayan adaylar | **Tuttu** (MetS/obezite maruziyeti; K12g) |
| En çok yanlış çıkması beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 5 adayın 5'i EPMC'de doğrulandı; 3'ü seçildi; 29593582 zaten grafikteydi |

## 6. Dürüst kısıt

Bağlantı ölçümü, yeme alımının yerine geçmez; yalnızca 39877891'de davranış ölçüldü. §A.4 korundu; müdahale önerisi yok. Ledger'a yazılmadı.

## 7. Graf ve matris v182

| Ölçü | VA245 | VA246 |
|---|---|---|
| Kenar | 1315 | **1323** (+8) |
| Düğüm | 717 | **720** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 116006.9 > iştah 54597.9 > hipotalamus 45651.7 > leptin 31942.7 > POMC-AgRP 20898.9 > inflamasyon 19376.9.

## 8. AIKit iç-işleyiş bulgusu

80 uygulamanın ardından rule 7, aynı bağlantı ölçümünün üç farklı okunuşunu ayırıyor: boylamsal davranış öngörüsü, adaptif artış ve küçük etki büyüklüğü. 'FC azaldı/arttı' başlığı tek başına iddia gücü taşımıyor.

## 9. VA44 → VA246 zinciri

VA44–VA245 → **VA246: RS-fMRI 19→22 kaynağa çıkarıldı (hipokampal etkili bağlantı yeme-yaklaşmayı öngörüyor, orta iştahta adaptif artış, MetS'te mütevazı DMN azalması); 1323 kenar/720 düğüm; matris v182**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va246_rsfmri_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
