# VA123 — Son kavram düğümleri: SREBP-1c, ACC, DNL, G6PC; matris v59

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; tek kaynak, tam metin alıntılı.

## 1. Kavram envanteri tamamlandı

VA121'de dört kavramın düğüm olmadığı raporlanmıştı. Tek bir tam metin kaynak — **PMID 41196673 / PMC12687463** ("Molecular mechanisms of MASLD: functional analysis of glucose and fructose metabolism pathways", 2025) — dördünü de doğrudan içeriyor:

| Kavram | Tam metin alıntısı |
|---|---|
| **SREBP-1c** | "`…activate sterol response element binding protein-1c (SREBP-1c)`" |
| **ACC** | "`ChREBP regulates expression of all enzyme genes involved in the DNL pathway… acetyl-CoA carboxylase (ACC), fatty acid synthase (FASN)…`" |
| **DNL** | "`Mechanisms of hepatic insulin resistance and de novo lipogenesis in the development of MASLD`" |
| **G6PC** | "`…through FoxO1 to decrease activities of glucose-6-phosphatase (G6PC)…`" |

Ek olarak aynı kaynak "`hexosamine pathway **O-GlcNAc modification of GCK and ChREBP**`" diyerek VA120'de kurulan heksosamin↔ChREBP köprüsünü bir kez daha tam metinle doğruluyor. İkincil kaynak PMID 27669460'ın özeti G6PC'nin fruktoz kaynaklı glukoz üretimindeki rolünü destekliyor.

## 2. Kurulan zincirler

Yeni düğümler: `mek:SREBP-1c`, `mek:ACC`, `mek:DNL`, `mek:G6PC`.

Önemli kapanış: **`mek:ACC → mek:malonyl-CoA`** kenarı, VA97–VA99'da kurulan AMPK/ACC/malonyl-CoA zincirini yeni lipit düğümlerine bağlıyor. Yani merkezî mekanizma artık tek bir kopuk parça değil:

```
SREBP-1c / ChREBP → DNL → ACC → malonyl-CoA → AMPK → POMC-AgRP
                       ↑
                    fruktoz
G6PC ← ChREBP (fruktoz kaynaklı glukoz üretimi)
```

⚠ Kaynak bir **derleme**; ifadeler literatür özeti, yeni deney sonucu değil.

## 3. Graf ve matris v59

| Ölçü | VA122 | VA123 |
|---|---|---|
| Kenar | 501 | **513** (+12) |
| Düğüm | 288 | **293** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 22783.7 > leptin 8794.8 > hipotalamus 8648.3 > POMC-AgRP 7500.8 > iddia2263 5240.2 > iştah 5237.7. İştah ile iddia2263 neredeyse eşitlendi (2 puan).

## 4. Dürüst kısıt

- Dört kavram tek bir derlemenin tam metninden; bağımsız çoğaltma yok.
- 54 PMID'siz atıf eseri hâlâ doğrulanamıyor — kavram envanteriyle ilgisi yok.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

VA114'te poliyol, VA121'de ChREBP/FGF21/ürik asit, VA122'de KHK ve şimdi VA123'te SREBP/ACC/DNL/G6PC: **her seferinde eksiklik, verinin yokluğundan değil doğru sorgunun ve tam metin erişiminin bulunmamasından kaynaklandı.** Kavram envanteri raporları olmasaydı bu düğümler hiç aranmayacaktı. Yani "haritada yok" ifadesi, "literatürde yok" ile karıştırılmaya en yatkın olan ölçü.

## 6. VA44 → VA123 zinciri

VA44–VA122 → **VA123: son kavram düğümleri eklendi (SREBP-1c, ACC, DNL, G6PC); ACC→malonyl-CoA zinciri kapandı; 513 kenar/293 düğüm; matris v59**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va123_lipid_dugumleri.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (ham kaynak JSON'u girdi olarak saklanır).
