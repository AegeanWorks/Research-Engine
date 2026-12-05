# VA80 — Qeios preprint tam metni doğrulandı; matris v16

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz; §A.4 (doz/tedavi önerisi yok).

## 1. OpenAlex rotası — kullanıcıya bağlı engel

Üç rota denendi: doğrudan `filter=cites:W1854089373`, `mailto=` nazik havuz, ve `r.jina.ai` okuyucu önbelleği. **Üçü de HTTP 429.** Önbellek rotasının açık mesajı:

> *"Keyless requests from this client, across every network it uses, share one free daily budget, and it is used up (resets at midnight UTC). Use a free API key."*

Yani **136 OpenAlex alıntısının doğrudan okunması, yalnızca kullanıcı tarafından sağlanabilecek bir API anahtarına bağlı**. Bu, veri yokluğu değil; erişim engeli olarak kaydedildi (`VA80-openalex-durum.csv`). Diğer iki indeksin tam küme farkı VA79'da zaten hesaplanmıştı (74 paylaşılan, 4 benzersiz PMID).

## 2. Qeios KHK–poliyol preprint'i TAM METİN OKUNDU

DOI `10.32388/r2nfg9` → `qeios.com/read/R2NFG9` (367 satır). Doğrulanan içerik:

| İddia | Konum | Statü |
|---|---|---|
| KHK, düzenlenmemiş stokiyometrik ATP/Pi "lavabo"; dışsal + içsel fruktoz birleşir | §1.4, §3.1 | Kurulmuş biyokimya (KHK→ADP→AMP→ürik asit kolu) |
| İnsan beyni glukozdan poliyol yoluyla fruktoz üretir (AR→sorbitol→SDH) | §3.2 | **Birincil kaynak atıflı** (PMID 28239653, ¹³C NMR) |
| **Hipotalamik** poliol akışı → yerel içsel fruktoz → "endokrin triyaj" (kisspeptin/GnRH, motivasyon) | §3.2, §4.3 | **HİPOTEZ — güven katmanı 3** |
| Normal glisemide tokluk sonrası hipotalamik enerji algısının gerçekten bozulup bozulmadığı | §3.2 | **Açık empirik soru** — "remains an open empirical question" |
| Leptin / aynı protokolde insan üçlüsü | — | **YOK** — hipotez makalesi, birincil protokol yok |

⚠ Bu preprint ** kanıt değil, hipotez sentezi**. Tam metni okunduktan sonra kenar tipi `PREPRINT_MECHANISM` → **`HYPOTHESIS_LINK`** olarak yükseltildi; `mek:fruktoz`, `mek:hipotalamus` ve `iddia:2263`'e bağlandı.

**En çarpıcı bağlantı:** preprint'in kendi açık empirik sorusu — *"postprandial normoglycemic excursions ... sufficiently impair hypothalamic energy sensing?"* — **projenin merkezi boşluk kaydıyla (2263) aynı soruyu soruyor**. Yani bağımsız bir hipotez makalesi, veri setinin 30+ turda ulaştığı yere ayrı bir yoldan gelmiş. Bu, yeni bir üçlü kanıt değil; **aynı boşluğun bağımsız teyidi**.

## 3. Graf ve matris v16

| Ölçü | VA79 | VA80 |
|---|---|---|
| Kenar | 128 | **130** (+2 hipotez kenarı, 1 tip yükseltmesi) |
| Düğüm | 133 | **134** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Betweenness: iddia 2263 **2767.8** > POMC-AgRP 2395 > fruktoz 2168.5 > leptin 1569 > hipotalamus 1217.8 > iddia 152 1178. Hipotalamus 6. → 5. sıraya çıktı; preprint'in hipotalamik poliol hipotezi bu düğümü merkeze çekti.

## 4. Dürüst kısıt

- Preprint hakemli değil (Qeios), kendi güven katmanları var; tier-3/4 iddialar kanıt sayılmadı.
- §A.4: makalede ilaç/bileşik önerileri geçiyor; bunlar rapora **alınmadı**, doz/tedavi önerisi yapılmadı.
- K12e/K12g korundu; üçlü kanıt hâlâ yalnızca PMID 25941364; ledger'a yazılmadı.

## 5. VA44 → VA80 zinciri

VA44–VA79 → **VA80: OpenAlex 136 kaydı API anahtarı gerektiği için erişilemedi (kullanıcıya bağlı engel); Qeios KHK-poliyol preprint'inin tam metni okundu, HYPOTHESIS_LINK olarak 3 kenarla grafe eklendi; kendi açık sorusu iddia 2263 ile örtüşüyor; 130 kenar/134 düğüm; matris v16 üçlü hücresi DOLU**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va80_preprint_tammetin.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
