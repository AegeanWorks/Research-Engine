# VA69 — Üçlü kanıt BULUNDU: kendi ledger'ımızda

**Tarih:** 2026-11-22
**Kural:** Ledger'a yazmaz (bulgu raporlandı, yamalanmadı).

## 1. Bulgu

27 dış arama "insan fruktoz+CNS+leptin/iştah üçlüsü yok" dedi. **Ama çalışma ledger'daydı:**

- **PMID 25941364** — Luo et al. 2015, PNAS (PMC4443321).
- Ledger'ın **iddia 2091**'i bu çalışmayı zaten kayıtlı — ama yalnızca **CNS+iştah** bileşeni için.
- Bu turda **tam metin doğrulaması**: aynı 24 gönüllü, çift-kör crossover, **plazma leptin Luminex ile ölçüldü** (0/30/60 dk, AUC), aynı protokolde fMRI + iştah VAS + yemek-seçim görevi de var.
- Yani üç bileşen **tek insan protokolünde ölçüldü**.

## 2. Sonuç — önemli kalibrasyon

Bu, **"ölçüldü" hücresini doldurur, pozitif nedensellik kanıtı değildir**:

- **Leptin AUC**: fruktoz vs glukoz arasında **fark YOK** (nötr sonuç).
- **Beyin**: fruktozda yemek ipuçlarına daha güçlü yanıt (görsel korteks, sol OFC).
- **İştah**: fruktozda daha yüksek açlık/istek ve gecikmeli paraya karşı anında yemek tercihi.

K12g korundu: hiçbir çalışmalar-arası birleştirme yapılmadı; üç bileşen **aynı çalışmadan**.

## 3. AIKit iç-işleyiş bulgusu

Bu, projenin kendi bilgi tabanıyla ilgili gerçek bir bulgudur ve ayrı bir rapora yazıldı:
`reports/AIKIT-GAP-RECORD-OVERSIGHT-TRIAD-2026-11-22.md`.

Özet: boşluk kaydı (2091↔2263 bağlantısı yok), bileşen bazlı indeksleme,
dış aramaların iç ledger'ı sorgulamaması, ve 27 null aramanın "yok" kanıtı sanılması.

## 4. Matris v6 ve graf

`VA69-matris-v6.csv` — **"TÜM ÜÇÜ BİRLİKTE" hücresi artık DOLU** (iddia 2091 / PMID 25941364).
`VA69-yapi.csv` — `TRIAD_EVIDENCE` kenarı eklendi; düğüm/kenar sayıları yeniden üretildi.

Betweenness (önce → sonra): leptin 755 → **788**, iddia 152 668 → 690, POMC-AgRP 611, boşluk kaydı iddia 2263 557 → **605**. Yeni kanıt merkezîliği biraz daha artırdı.

## 5. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va69_ucu_buldum.py
```

Ledger'a yazmaz; 3 çıktıyı deterministik olarak yeniden üretir.
