# Tur 500 — Korgan 2021 ön-baskısı hâlâ yayınlanmadı: iddia 740'ın derecesi D3/E3 kalıyor (İddia 1956–1958)

`#Korgan2021` `#on-baski` `#AgRP` `#E_GABA` `#registry-tazelik`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t500.md`](../scratch/k13-t500.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** T494'te yapılan DOI/title kontrolünün taze tekrarı — «yayınlandı mı?» sorusu.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi yok.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 1956–1958 (3) | **740** (tarih damgası eklendi, derece **değişmedi**) | 0 | 0 (Ö1/Ö2 tuttu) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Dergi yayını yok | **`DOI:10.1101/2021.05.31.446473` → 1 hit: PPR350265, `pubType: Preprint`, `commentCorrection: []`** — yani «Preprint of» çapraz atfı bile yok; T494 ile aynı | ✅ **Tuttu** |
| **Ö2** | Başlık/yazarla farklı yayın yok | Başlık sorgusu yine yalnızca PPR350265; `AUTH:"Korgan AC" AND TITLE_ABS:AgRP` → 3 kayıt, **ikisi ön-baskı**, biri zaten bilinen kardeş çalışma PMID 36725979 (2023, *Int J Obes*) | ✅ **Tuttu** |
| **Ö3** | Yayın gelse AgRP kolu yükselirdi | Yayın gelmedi → **740'ın derecesi D3/E3 olarak korunur**; moleküler kol D1/E2 (Heubl 2017, Friedel 2015, T487) değişmez | ✅ **Koşullu doğru** |

## §2 — Yeni tarama kayıtları (2026-11-21, Europe PMC API)

| Sorgu | Hit | Sonuç |
|---|---|---|
| `DOI:10.1101/2021.05.31.446473` | **1** | PPR350265 · 2021 · **Preprint** · çapraz atıf **yok** |
| `TITLE:"High-fat diet induced loss of GABAergic inhibition"` | **1** | aynı kayıt |
| `AUTH:"Korgan AC" AND TITLE_ABS:AgRP` | **3** | **PPR1123462** (2025, *Preprint*: «Aging reveals divergent responses of AgRP/NPY neurons to diet in male and female mice»); PMID **36725979** (2023, *Journal Article* — bilinen kardeş); PPR350265 |
| `AgRP AND GABAergic AND excitability AND 2024-2026` | **1** | PMID **41039657** (2026, *Journal Article*: «Topiramate Enhances GABAergic Tone to Orexigenic NPY/AgRP Neurons») — **Korgan preprintinin yayını DEĞİL**, ayrı mekanizma hattı |

## §3 — Hüküm

- **İddia 740'ın derecesi değişmiyor: D3/E3** (AgRP kolu, 6 yıllık ön-baskı) + **D1/E2** (yayınlanmış kardeş çalışma). R18c gereği ön-baskı tek dayanak olamaz; 683, 722, 729 bu tek kaynağa dayanmaya devam ediyor.
- Yeni 2025 ön-baskısı (PPR1123462) **aynı konu değil** — AgRP/NPY'nin diyet yanıtında yaş/cinsiyet ayrışması; ilgili ama 740'ın E_GABA hükmünü desteklemiyor.
- PMID 41039657 (topiramate → AgRP GABAerjik ton) **komşu kanıt**, fakat 740'ın «HFD → KCC2/NKCC1 ile E_GABA depolarizasyonu» hükmünü test etmiyor; aleyhte sütuna **karışıklık yaratmamak için** ayrı kayıt olarak bırakıldı.
- T495'teki insan iPSC-AgRP perforated-patch tasarımı hâlâ **verisiz** — bu tur onu da değiştirmedi.

## §4 — Ne değişti

- **İddia 740**: kaynak sütununa T500 tarih damgası (`hasResults` yok, DOI→Preprint, 0 çapraz atıf) eklendi; **derece aynı**.
- **İddia 1956–1958** eklendi; türetilmiş dosyalar yenilendi.

## §5 — Açılan borçlar / kendi hatalarım

| Borç | Durum |
|---|---|
| Korgan 2021 dergi yayını | ⛔ **yok** — periyodik takip (T494 → T500) |
| 683/722/729 AgRP kolu | ⛔ D3/E3 ön-baskıya dayanmaya devam ediyor |
| T495 iPSC-AgRP E_GABA tasarımı | ⛔ veri yok |
| VA-44 / LEPTOB / SINTER | ⛔ değişmedi |

**Kalibrasyon:** Ö1/Ö2/Ö3 doğru çıktı; T498'den sonra ikinci temiz tur. «Yayın yok» hükmü bu kez DOI + başlık + yazar + çapraz-atıf dörtlüsüyle desteklendi — tek sorguya dayanmıyor.
