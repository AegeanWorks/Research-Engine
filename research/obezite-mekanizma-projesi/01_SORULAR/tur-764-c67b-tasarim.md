# T764 — Ç-67b tasarımı ön-kaydedildi: kuşak×varış-yaşı×süre ölçümlü kohort

#kusak #gocmen #VA193 #C67b

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2987 (D9) | Ç-67b borcu (T734/VA-193) | Tasarım **ön-kaydedildi** (uygulama bekliyor) | 0 |

## K13 kartının sonucu
Ö1 **tuttu (başlık düzeyinde)** — eşdeğer tam-ayrışmalı ölçümlü kohort bulunamadı (generation+arrival 0 hit; age-at-migration+duration+cohort 0 hit). Ö2 **boş** — Add Health başlıkları var (PMID 36765017 komşuluk/davranış; 36931036 ağ analizi) ama tam-ayrışma/meǧerül DXA tasarımı başlıktan doğrulanamıyor; eşdeğer sayılmadı. Ö3 **tuttu** — Ç-67b artık "tasarım hazır, uygulama bekliyor" durumunda. En çok yanlış çıkmasını beklediğim Ö1 tuttu.

## Arama kaydı (Europe PMC REST; 2026-12-05)
- K13 kartı aramadan ÖNCE yazıldı (scratch/k13-c67b.md); öngörüler sabitlendi.
- Aleyhte geçişler: immigrant generation + age at arrival + obesity → **0 hit**; age at migration + duration + body mass + cohort → **0 hit** (ilk deneme zaman aşımı, tekrar başarılı); Add Health + immigrant generations + weight → 2 hit (başlık düzeyi, iddiasız).

## Tasarım özeti (ön-kayıtlı)
- Tam faktöriyel: kuşak (1/1,5/2/2,5/3) × varış-yaşı (0-12/13-17/18+) × süre (yıllık); boş hücreler önceden raporlu.
- Ölçümlü boy/kilo/DXA; gönderen-ülke + göç-öncesi SES; seçim düzeltmesi (akraba karşılaştırması/ters-ağırlıklandırma).
- Birincil: aynı varış-yaşı bandında süre-gradientinin kuşaklar arası karşılaştırması; ikincil: aynı sürede varış-yaşı etkisi.
- Öngörüler: (i) çevresel → tek eğri; (ii) gelişimsel → varış-yaşı baskın; (iii) seçim → düzeltme söndürür.

## Kendi hatalarım
Yok — Gong/Ullmann/Buttenheim kimlikleri T734 doğrulamasına dayandırıldı (tekrar yok); Add Health başlıklarından tam-ayrışma çıkarmadım.
