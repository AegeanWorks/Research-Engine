# VA76 — Alıntı-indeks çakışması çözüldü; matris v12

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Dört yeni arama

| # | Uç nokta | Sonuç | Karar |
|---|---|---|---|
| 32 | Europe PMC `CITES:PMC4443321` | 0 hit | NON_ANSWER |
| 33 | Semantic Scholar `/paper/PMID:25941364/citations` | **HTTP 429** | RATE_LIMIT — yokluk değil |
| 34 | OpenAlex `/works/doi:10.1073/pnas.1503358112` | **W1854089373, `cited_by_count=136`** | **INDEX_CONFLICT_RESOLVED** |
| 35 | OpenAlex `filter=cites:W1854089373` (+leptin/hipotalamus) | **HTTP 429** | RATE_LIMIT — 136 alıntının içeriği okunamadı |

## 2. Çözülen NON_ANSWER — ama dikkatle

VA75'te `CITES:25941364` → 0 hit "yokluk değil" diye kaydedilmişti. Bu tur **aynı makalenin OpenAlex kaydı** bulundu: DOI `10.1073/pnas.1503358112` → `W1854089373`, **136 alıntı**, 2015–2026 arası yıllık dağılım (2018'de 22, 2020'de 17…), `cited_by_api_url` mevcut.

Yani:

✅ **Europe PMC'nin 0 hit'i bir indeks sınırıydı; makalenin alıntıları var.** VA75'teki NON_ANSWER kısmen çözüldü.

⚠ **Ama 136 alıntının hiçbiri okunamadı** — OpenAlex'in alıntı-listesi uç noktası 429 döndü. Dolayısıyla "bu 136 arasında yeni bir insan üçlü çalışması var mı?" sorusu **açık kalıyor**. Bunu "yok" olarak yazmak K12f/K12g ihlali olur; raporda açıkça NON_ANSWER/RATE_LIMIT olarak bırakıldı.

## 3. Grafe etki

OpenAlex kimliği `OPENALEX:W1854089373`, `EVIDENCE_LINK` ile **iddia:2091**'e (VA69 üçlü kanıtı) bağlandı:

| Ölçü | VA75 | VA76 |
|---|---|---|
| Kenar | 115 | **116** |
| Düğüm | 121 | **122** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Betweenness: **POMC-AgRP 2006.5** > iddia 2263 **1936** > leptin **1851** > iddia 152 1533.5 > fruktoz 1489.5 > hipotalamus 874. Yeni düğüm, üçlü kanıt studiesinin kimlik doğrulamasını güçlendirdiği için dolaylı olarakorda daha merkezi hale geldi.

Matris **v12** — iddia 2091 satırı artık `OpenAlex W1854089373 (136 citations)` notunu taşıyor.

## 4. Dürüst kısıt

- 429 yanıtları oran sınırıdır, **veri yokluğu değil**; hiçbir sonuç "çalışma yok" olarak yorumlanmadı.
- OpenAlex `cited_by_count` bir sayıdır; alıntıların niteliği doğrulanmadı.
- K12e/K12g ve §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA76 zinciri

VA44–VA75 → **VA76: Europe PMC CITES=0 çakışması OpenAlex'te 136 alıntı olarak çözüldü; 2 yeni 429 NON_ANSWER olarak kaydedildi; OpenAlex kimliği grafe bağlandı; 116 kenar/122 düğüm; matris v12 üçlü hücresi DOLU**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va76_alinti_indeksi.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
