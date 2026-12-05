# T773 — Ç-14b tasarımı ön-kaydedildi: termonötralite × indüklenebilir Nrf2 + çift mutant

#Nrf2 #termoneutralite #sicaklik #FGF21 #C14b #tasarim

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2996 (D9) | Ç-14b borcu (T692) | Tasarım **ön-kaydedildi**; D bileşeni hükme bağlandı | 0 |

## K13 kartının sonucu
Ö1 **tuttu** — termonötral faktöriyeli bulunamadı (üst kümeler derleme/fitokimyasal; T692'nin 0-hit sorgusu yazım çeşitleriyle de boş). Ö2 **kısmen tuttu** — adipose-specific Nrf2 knockdown var (Zhao 2025 PMID 41601924, inflamasyon sonlanımı) ama indüklenebilir DIO faktöriyeli yok. Ö3 **tuttu** — tasarım hazır; D bileşeni hükme bağlandı. En çok yanlış çıkmasını beklediğim Ö1 tuttu.

## Arama kaydı (Europe PMC REST + PMC tam metinleri; 2026-12-05)
- K13 kartı aramadan ÖNCE yazıldı (scratch/k13-c14b.md); öngörüler sabitlendi.
- Odaklı geçişler: (Nrf2/NFE2L2) + thermoneutral + obesity → 138 hit (üst küme derleme); housing/ambient temperature + Nrf2 → 638 hit (fitokimyasal kümesi); Nrf2 + obesity + "30°C" → 695 hit; inducible + adipocyte + Nrf2 KO → 3366 hit (bibliyometrik/derleme); Nrf2×Fgf21 çift-KO → 1306 hit (derlemeler).
- K5 aleyhte ayrı geçiş: "Nrf2 knockout" + obesity + room temperature/standard housing → 130 hit; en yakın birincil Zhao 2025 PMID 41601924 (adipose-specific knockdown özeti okundu: cGAS-STING/inflamasyon; indüklenebilir/termonötral kol yok).
- Bileşen D: PMC3581189 tam metni tarandı — "housed" 1 geçiş (sıcaklık değeri YOK), "22°C/room temperature/ambient" 0, "°C" yalnızca 95/4/−80 protokol adımları → **bildirilmemiş doğrulandı**. PMC3507999 → **HTTP 500, erişilemedi** (T692 ile birebir aynı durum; "yok" yazılmadı).
- K12b: 5 PMID pmid.ps1 ile doğrulandı (20089859, 23017736, 28209760, 23238296, 41601924) — 5 bulundu, 0 geri çekilme.

## Tasarım özeti (ön-kayıtlı)
- A: sıcaklık (22 vs 30°C) × genotip (WT/konstitütif KO) × HFD; birincil yağ kütlesi + glukoz toleransı; Nqo1/Hmox1 doğrulaması şart.
- B: Adipoq-CreERT2 indüklenebilir adiposit-KO vs konstitütif global KO (araç kontrolleri); 30°C alt-küme ikincil.
- C: Nrf2-KO×Fgf21-KO çift mutant (FGF21 mediasyonu, iki dal ön-tanımlı). Dışlama: sıcaklık günlük doğrulanmazsa koşul geçersiz.

## Kendi hatalarım
Yok — Ö2 kısmen tuttu diye Zhao 2025'i "eşdeğer" saymadım (sonlanım inflamasyon, tasarım indüklenebilir faktöriyel değil); PMC3507999'un 500'ü ikinci kez "yok" diye yazılmadı.
