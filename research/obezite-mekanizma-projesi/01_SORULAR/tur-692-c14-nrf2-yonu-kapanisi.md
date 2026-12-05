# T692 — Ç-14 kapanışı: Nrf2 yönü bir rejim farkıdır; sıcaklık öngörüsü açık kalır

#Nrf2 #KEAP1 #sulforafan #FGF21 #C14 #termoneutralite

| Yeni iddia | Şerh düşülen | Kapanan çelişki | Öz-düzeltme |
|---|---|---|---|
| 2818, 2819, 2820 (D1/E2 + D9) | Ç-14 (açık çelişki satırı), Tur 41 sıcaklık öngörüsü | **Ç-14 KAPANDI** · açık çelişki 44→43 | 1 (Ö1 kısmen yanlış: sıcaklık bildirilmiyor) |

## K13 kartının sonucu
Ö1 **kısmen yanlış** — A tarafı (Pi 2010, PMID 20089859) doğrulandı ama Zhang 2012 (PMID 23017736) KO korumasını çürüttü ve erişilebilir tam metinlerde (PMC3581189) kafes sıcaklığı bildirilmiyor. Ö2 **tuttu** — Nagata 2017 (PMID 28209760): glukorafanin etkisi Nrf2-KO'da yok. Ö3 **tuttu** — aleyhte birinciller var (Zhang 2012; Xue 2013 PMID 23238296 ob/ob'de kötüleşme). Ö4 **tutmaydı** — sıcaklık kapanışın dayanağı yapılamadı; dayanak rejim farkı (konstitütif yokluk vs akut aktivasyon). "En çok yanlış çıkmasını beklediğim" Ö1 kısmen yanlış çıktı. 4 PMID doğrulandı, 0 geri çekilme.

## Arama kaydı (Europe PMC REST; 2026-12-05)
- `Nrf2 + knockout + energy expenditure + obesity` → 6 (Nagata 2017, Mat1a-ASO 2022, BMB 2021); `glucoraphanin + Nrf2 + steatosis` → 4; `sulforaphane + obesity + Nrf2` → 32; `Nrf2 deficiency + diet-induced obesity` → 1 (Zhang 2012); `AUTH:"Pi J"` → 4 (Pi 2010 PMID 20089859 asıl A tarafı).
- Tam metin: PMC3581189 (111 KB) okundu — "°C" yalnızca protokol adımları (95/4/−80°C), **kafes sıcaklığı yok**. PMC3507999 XML → 500/timeout → **erişilemedi** (K12f; "yok" yazılmadı).
- K5 aleyhte ayrı geçiş: `Nrf2 + thermoneutral` → 27 (kümes ısı stresi, obezite değil); `Nrf2 + obesity + 30°C` → **0 hit** (başarılı sorgu) → termonötral Nrf2-obezite deneyi bulunamadı.
- K12b: 4 PMID → 4 bulundu, 0 geri çekilme.

## Ne değişti
- Ç-14 Kural 7 ile şerhlendi: açık çelişki → **KAPANDI** (rejim farkı).
- Tur 41'in sıcaklık öngörüsü bulgu gibi kullanılamaz — **test edilmemiş öngörü** olarak işaretlendi (Ç-14b).
- Açık çelişki 44→43.

## Açılan borçlar
| Ç-14b | Termonötralitede (30°C) Nrf2-KO HFD deneyi; doku-özgü/indüklenebilir Nrf2 modelleri; Nrf2-KO×Fgf21-KO çift mutant | 2819, 2820 |

## Kendi hatalarım
Ö1'de "yöntemlerde 22°C bildirilir" varsaydım; erişilebilir tam metinlerde kafes sıcaklığı hiç bildirilmiyor ve diğer tam metin API 500/timeout verdi. İki erişim başarısızlığını da "veri yok" diye değil "erişilemedi/bildirilmiyor" diye kaydettim — kapanışı sıcaklığa değil rejim farkına dayandırdım.
