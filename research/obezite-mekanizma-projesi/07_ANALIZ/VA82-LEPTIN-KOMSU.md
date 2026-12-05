# VA82 — Leptin çalışmasının alıntı mahallesi; matris v18

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Yeni arama yönü: alıntı mahallesi

VA81'de bulunan insan fruktoz→leptin çalışması (PMID 15181085) **kendisi de bir düğüm** olduğu için alıntı mahallesi tarandı:

- Europe PMC `/MED/15181085/citations` → **hitCount 452** (ilk 100 kayıt okundu)
- Semantic Scholar DOI alıntıları → **100+ kayıt** (başlık düzeyi)
- Üç indeksin alıntı sayıları farklı (450 / 452 / 100+) — yine **sayı yokluğu kanıtı değil**.

## 2. Üçüncü ledger'da eksik insan çalışması

Mahallede **PMID 33352724** (Sigala et al., *Nutrients* 2020, PMC7765993) dikkat çekti ve tam metni okundu:

- **131 genç yetişkin**, 2 hafta, çift-kör, 25% enerji gereksinimi **fruktoz / glukoz / HFCS / sukroz / aspartam** içeceği.
- **24 saatlik plazma leptin AUC** (RIA, 29 postprandiyal örnek), **ad libitum büfe yem**, **vücut ağırlığı** — aynı protokol.
- Sonuç: fruktoz-SB 24h leptin AUC'yu **−13.6 ng/mL×24h (p=0.0006)** düşürdü; sukroz artırdı. Ad libitum enerji alımı fruktozda +9% arttı.
- **Ama** leptin değişimi ile yem (r²=0.010, p=0.25) veya kilo (r²=0.0003, p=0.84) değişimi ilişkili **değil**; yazarlar hipotezi desteklemediğini söylüyor.
- **CNS ölçümü YOK** → bu bir üçlü değil, **fruktoz+leptin+iştah davranışı** çalışması.
- `grep 33352724` ledger ve register'da **0 hit** — **üçüncü indeksleme atlaması** (25941364 yanlış indekslenmiş, 15181085 ve 33352724 hiç yok).

Diğer mahalle kayıtları: 33508421 ve 32524664 derleme (`REVIEW_LINK`), 40526287 fare (`ANIMAL_MECHANISM`), 36678346 sıçan hipotalamik proteomik — 2247'nin notunda zaten anılıyor, tekrar eklenmedi.

## 3. Graf ve matris v18

| Ölçü | VA81 | VA82 |
|---|---|---|
| Kenar | 135 | **142** (+7) |
| Düğüm | 138 | **142** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Yeni düğümler `EVIDENCE_LINK` ile `mek:fruktoz`/`mek:leptin`/`iddia:2263`'e, ayrıca **33352724 → 15181085 `CITATION_LINK`** ile iki fruktoz-leptin kanıt akışı arasında bağlantı kuruldu. Betweenness: iddia 2263 **3045** > POMC-AgRP 2604 > fruktoz 2543.5 > leptin 1743.2 > hipotalamus 1501.5.

Matris **v18** — üçlü satırı `+PMID 33352724 (human fructose+leptin+intake, NO CNS, ledger missing)` notunu taşıyor.

## 4. Dürüst kısıt

- 452 alıntının yalnızca ilk 100'ü okundu (sayfa boyutu); kalanı `NON_ANSWER` değil, **taranmadı**.
- 33352724 randomize değil (gruplar eşleştirilmiş); yazarlar bunu limitation olarak belirtiyor — rapora aynen yansıtıldı.
- K12e/K12g korundu; §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA82 zinciri

VA44–VA81 → **VA82: leptin çalışmasının alıntı mahallesi tarandı (EPMC 452 / SS 100+); tam metinden üçüncü ledger-eksik insan çalışması PMID 33352724 çıktı (2 hafta fruktoz, 24h leptin AUC −13.6, ad libitum +9%, CNS yok, leptin-yem ilişkisi yok); 142 kenar/142 düğüm; matris v18 üçlü hücresi DOLU**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va82_leptin_komsu.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
