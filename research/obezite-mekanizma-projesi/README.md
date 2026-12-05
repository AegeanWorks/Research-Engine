# Obezite Mekanizma Projesi

<!-- aegean:media:start -->
<p align="center"><img src="assets/social-preview.png" alt="Obezite-Mekanizma-Projesi social preview" width="100%"></p>
<p align="center"><a href="LICENSE"><img src="https://img.shields.io/badge/license-ASL--1.1-1c7ed6" alt="License"></a> <a href="https://github.com/AegeanWorks/AIKit"><img src="https://img.shields.io/badge/AIKit-integrated-6f42c1" alt="AIKit Integrated"></a></p>
<!-- aegean:media:end -->


Mekanistik yaklaşım: tetikleyici mekanizmaları bulmak, güncel artışı üreten **spesifik, tarihlenebilir değişiklikleri** tanımlamak, müdahale noktalarını çıkarmak.

**Temel ilke:** Yorum değil veri. Yazarın sonucu iddiadır; veri figürlerdedir. Yorumu biz yaparız.

---

## Dosya düzeni

| Yol | Ne işe yarar |
|---|---|
| [GUIDELINE.md](GUIDELINE.md) | **Önce bu okunur.** Epistemik kurallar, zamansal filtre, kanıt kodlama sistemi, katman haritası, gözlem protokolü |
| [INDEX.md](INDEX.md) | **AI için giriş noktası.** Bölüm A: bağlayıcı çalışma protokolü + tur sonu kontrol listesi. Bölüm B: tüm dosyaların açıklamalı haritası, ID sistemleri, **operasyonel bilgi bankası** (NHANES tuzakları, laboratuvar çağları, istatistik konvansiyonları), durum panosu |
| [01_SORULAR/soru-haritasi.md](01_SORULAR/soru-haritasi.md) | Açık sorular ve öncelik sırası; her tur buradan başlar |
| [02_LITERATUR/iddia-defteri.md](02_LITERATUR/iddia-defteri.md) | Projenin tuttuğu tüm aktif iddialar + kanıt kodu + fikir değişikliği günlüğü |
| [02_LITERATUR/veri-aciklari.md](02_LITERATUR/veri-aciklari.md) | Arandı ama yok — deney tasarımının girdisi |
| [02_LITERATUR/tanimlar.md](02_LITERATUR/tanimlar.md) | Operasyonel tanımlar; tanımsız terim kullanılmaz |
| [02_LITERATUR/kayitlar/](02_LITERATUR/kayitlar/) | Çalışma kayıtları (bir makale = bir dosya) |
| [03_HIPOTEZLER/aday-mekanizma-envanteri.md](03_HIPOTEZLER/aday-mekanizma-envanteri.md) | 30 aday sürücünün Z1–Z7 skor tablosu |
| [03_HIPOTEZLER/kartlar/](03_HIPOTEZLER/kartlar/) | Hipotez kartları (canlı dosyalar) |
| [04_GOZLEMLER/](04_GOZLEMLER/) | Kişisel gözlem kayıtları |
| [05_DENEYLER/](05_DENEYLER/) | Tasarlanan / yürütülen deneyler |
| [07_ANALIZ/](07_ANALIZ/) | **İstatistiksel analiz ortamı** — ham veri indirme, ağırlıklı analiz, raporlar. ⚠ `veri/` git dışıdır (~6 GB, yeniden indirilebilir); `cikti/` versiyonludur (iddiaların kanıt kaydı) |
| [VA34 kapsam denetimi](07_ANALIZ/VA34-RAPOR.md) | 2005–2018 ilk gün `924`/düşük şeker vekili ve biyokimya eşleşmesi; [yedi dönem tekrar üretim komutu](scratch/k13-va34-yedi-donem-uc-uca.md); ağırlıksız sayımlar nüfus prevalansı değildir |
| [VA17D kod sıralaması denetimi](scratch/k13-va17d-ilk10.md) | İki CDC dönemiyle tekrar üretim ve tüketici-koşullu payda sınırları |
| **[08_ARACLAR/](08_ARACLAR/)** | ★ **T190'da eklendi — elle yazmak yerine bunları kullan.** `kontrol.ps1` = tur sonu bütünlük denetimi tek komutta · `pmid.ps1` = kaynak kimliği + **otomatik geri-çekilme taraması** (K12b) |
| [.claude/skills/tur/SKILL.md](.claude/skills/tur/SKILL.md) | ★ Tur işleyiş sırası · K13 kart formatı · defter satırı formatı · **dört harici ajanda bulunan hata tipleri kontrol listesi**. Claude Code kendiliğinden yükler; **başka bir AI düz metin olarak okumalıdır** |
| [00_ARSIV/](00_ARSIV/) | Kural 7 gereği taşınan metinler — **silinmez, birebir korunur** |
| [99_SABLONLAR/](99_SABLONLAR/) | Çalışma kaydı, hipotez kartı, gözlem kaydı şablonları |

> ### ⛔⛆ SOĞUK BAŞLAYAN AI İÇİN — ÖNCE BUNU OKU
> Bu projede **dört harici AI** çalıştı ve T150-T191 denetimlerinde ciddi kusurlar bulundu.
> **Tek kanonik kayıt [02_LITERATUR/iddia-defteri.md](02_LITERATUR/iddia-defteri.md)'dir**;
> canlı durum ve **⛔ TUZAKLAR tablosu** [INDEX.md](INDEX.md)'in DURUM bloğundadır.
> İki dosya **olduğu gibi okunamaz**: `PROJE_RAPORU_FINAL.md` (denetlenmemiş taslak — BEE
> tablosunun ilk üç kalemi desteksiz) ve `04_GOZLEMLER/KLINIK-TAMIR-REHBERI.md` (**§A.4 ihlali**
> — dozlu öz-tedavi protokolü). İkisinin de başında denetim bandı var.
> ★ **Ve dört turda sabit desen:** kusur çalışma katmanında değil **özet katmanındaydı** —
> betikler/makaleler/envanter kendi sınırlarını dürüstçe yazmış, **rapor onları silmiş.**
> → **Bir özet hükmünü kullanmadan önce defterdeki karşılığına bak.**

---

## Bir literatür turu nasıl işler (GUIDELINE §5.1)

```
1. Soru yaz          → 01_SORULAR/soru-haritasi.md
2. Öngörünü yaz      → hipotez kartı §2 (okumadan önce, K13)
3. Arama kaydı       → tam sorgu dizesi + tarih (tekrarlanabilir olmalı)
4. Oku               → figür ve supplement düzeyinde, abstract düzeyinde değil
5. Çıkar             → 02_LITERATUR/kayitlar/ (şablon: 99_SABLONLAR/calisma-kaydi.md)
6. ALEYHTE ARA       → zorunlu ayrı tur (K5)
7. Sentezle          → hipotez kartı + Z skorları + iddia defteri güncellenir
8. Tur sonu denetimi → hangi iddiam zayıfladı / hangi öngörüm yanlış çıktı /
                       hangi aleyhte veriyi buldum? Üçü de boşsa tur yetersizdir.
```

## Bir kayıt açmadan önce sorulacak üç soru

1. **Hangi model sistemi, hangi doz?** → D/E kodu (GUIDELINE §3)
2. **Bu, "daha çok yendi / daha az harcandı" ile mi bitiyor?** → Öyleyse henüz mekanizma katmanına inilmemiştir (§0.3)
3. **Bu mekanizma doğru olsa bile, güncel artışı açıklar mı?** → Z1–Z7 (§2). Mekanizma ≠ sürücü.

---

## What's Inside

```text
obezite-mekanizma-projesi/
├── .agents/
├── .aikit/
├── .claude/
├── .gitignore
├── .pre-commit-config.yaml
├── assets/
├── 00_ARSIV/
├── 01_SORULAR/
├── 02_LITERATUR/
├── 03_HIPOTEZLER/
├── 04_GOZLEMLER/
├── 06_MAKALELER/
├── 07_ANALIZ/
├── 08_ARACLAR/
├── 09_SENTEZ/
├── 99_SABLONLAR/
├── add_linter.py
├── AI-START-HERE.md
├── GUIDELINE.md
├── HARITA-DOSYA-DIZINI.md
├── INDEX.md
├── LICENSE
├── LICENSES/                 <- REUSE license texts
├── REUSE.toml                <- Machine-readable SPDX metadata
├── ASSETS.md                 <- Asset/data manifest: what the license covers
├── OPERASYONEL-BILGI-BANKASI.md
├── PROJE_RAPORU_FINAL.md
├── PROTOKOL-BAGLAM.md
├── README.md
├── COMMERCIAL.md
├── scratch/
└── tests/
```

## Cold-Start Quick Reference

- **Runtime Prerequisites**: Python 3.11 or newer; analysis scripts also need `pandas`, `numpy`, `pyreadstat` and `requests`.
- **Canonical Regression Shield Gate**:
```bash
python -m unittest discover -s tests -v
```
- **Project gates**: `python aikit.py check obezite-mekanizma-projesi` from the AIKit checkout.
- **Read first**: [GUIDELINE.md](GUIDELINE.md), then [INDEX.md](INDEX.md).
- **Task state**: `.aikit/` holds the ledger, decisions and project guidelines; do not hand-edit the ledger.

## Durum

Canlı durum ve tur kayıtları [INDEX.md](INDEX.md) içinde tutulur. README'nin önceki ayrıntılı
tur günlüğü, birebir korunmak üzere
[00_ARSIV/DURUM-KAYDI-2026-10-22.md](00_ARSIV/DURUM-KAYDI-2026-10-22.md) dosyasına taşındı.

**Canlı durum (2026-10-25):** Son tur **T240** · Aktif iddia: **939** (1-481+600-941) · Çelişki: **9 açık** (11 çözüldü). Ayrıntı: [INDEX.md](INDEX.md)

<!-- aegean:brand-assets:start -->
## 🎨 Brand Assets

> **AI-Generated Brand Artwork.** The banner and logo are **AI-generated brand assets**. They are illustrative and may not literally depict every feature or the full project scope.
<!-- aegean:brand-assets:end -->

## 📜 License

Free for non-commercial research and teaching under the Aegean Science License 1.1 (ASL-1.1); see [LICENSE](LICENSE). It allows publication, reproducibility sharing, text/data mining and non-commercial ML training. Commercial or industry-sponsored use needs the Aegean Commercial License 1.0 (ACL-1.0); see [COMMERCIAL.md](COMMERCIAL.md).

<!-- aegean:screenshots:start -->
## Screenshots

<a href="https://github.com/AegeanWorks/Obezite-Mekanizma-Projesi/commit/34f96d4"><img src="assets/screenshots/2026-11-03-mekanizma-modeli.png" alt="Hipotalamik mekanizma modeli raporu"></a>

*commit `34f96d4` · 2026-11-03 · viewport 1440x2400 · full mechanism report; absolute-path caption fixed*
<!-- aegean:screenshots:end -->
