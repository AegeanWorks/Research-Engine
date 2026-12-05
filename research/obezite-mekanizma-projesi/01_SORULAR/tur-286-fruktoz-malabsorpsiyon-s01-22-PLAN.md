# TUR 286: S01.22 — FRUKTOZ MALABSORPSİYONU (PLAN — Stage 1+2, uygulama yok)

`#s0122` `#malabsorpsiyon` `#nefes-testi` `#esik-doz`

**Tarih:** 2026-11-04 (plan)
**Hedef:** S01.22: Fruktoz malabsorpsiyon prevalansı ve eşik dozu nedir; nefes testi ile ayrılabilir mi? (S01.20-sonrası ikincil soru.)
**Durum:** SADECE PLAN (Stage 1 + Stage 2). Okuma swarm'ı başlatılmadı, kod yazılmadı, deftere yazılmadı. T285 (UPF/ED/HPF, paralel oturum) ile çakışma yok — kapsam GI-malabsorpsiyon ile sınırlı, ED-mediation/HPF-izolasyon/prospektif-kohort T285'indir.
**Operasyonel tanımlar (tanimlar.md'ye Stage 3'te işlenecek):**
- **Malabsorpsiyon:** fruktoz-yükü sonrası nefes-H2 artışı ≥20 ppm (metan-üreticilerde CH4; H2-üretmeyen ~%15 ayrı tutulur).
- **Eşik-doz:** tek-challenge fruktoz gramı (25g vs 50g protokolleri ayrı sütun; matriks-sabit).
- **Nefes-testi:** H2/CH4 nefes-testi geçerliği (semptom-korelasyonu ayrı, alım/obezite-korelasyonu ayrı).
- **Mekanizma-köprüsü:** malabsorpsiyon→GI-semptom (fenotip) vs malabsorpsiyon→alım/BMI (mekanizma) — iki hüküm ayrı yazılır (S01.20 hattı).
**İlgili iddialar:** S01.20 (GI-elendi) + S01.9/T284 (fruktoz-özgüllük kapandı; bu tur alt-mekanizma kalıntısı) + H03 1092–1096 (ledger-bağlı, yeniden-hesap YOK).
**Kapsam kilidi:** Yeni popülasyon sürücüsü iddia edilmez; yeni VA açılmaz (VA-188'e not düşülür). Z1/Z2 uygulanmaz.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 1'de yazıldı, kilitli)

### Ö1 — Malabsorpsiyon yaygındır ama doz-bağımlı: 25–50g yükte yetişkin pozitifliği yüksek, düşük-dozda düşük · güven: orta (%55) · doğrulama ölçütü: nefes-testi kohortlarında doz-tabakalı prevalans (Fig/Tab)
### Ö2 — Eşik-doz ~25g: 50g-challenge malabsorpsiyon oranı 25g'dan belirgin yüksek · güven: orta (%50) · doğrulama ölçütü: doz-karşılaştırmalı ≥1 kontrollü-challenge
### Ö3 — Malabsorpsiyon GI-semptomu öngörür ama habitual alımı/BMI'yi öngörmez (S01.20 hattı) · güven: orta-yüksek (%65) · doğrulama ölçütü: semptom-pozitif + alım/BMI-null ayrışmış ≥1 çalışma
### Ö4 — Null/aleyhte BULUNACAK: nefes-pozitifliği ile habitual-fruktoz-alımı/BMI ilişkisiz · güven: orta (%55) · doğrulama ölçütü: K5 ayrı geçişte ≥1 ayarlı-null serisi
### Ö5 — Nefes-testi + doz-eşiği + semptom-alım ayrışmasıyla kısmi kapanış + VA-188 notu · güven: orta (%50) · doğrulama ölçütü: tur sonunda S01.22 hükmü + VA-188 not-satırı
### En çok yanlış çıkmasını beklediğim: Ö2 (~25g eşik) — protokoller heterojen (doz/matris/H2-eşiği farklı); tek-eşik sayısı çökebilir.
### Taban-oran tahmini: S01-sınıfı ~%25–30; ≥1 öngörünün yanlış çıkması normaldir.
### FALSİFİKATÖR: Nefes-pozitif vs negatif gruplarda ayarlı habitual-fruktoz-alımı/BMI farkı YOKSA → malabsorpsiyon obezite-mekanizması olarak ÖLÜR (semptom-fenotipi kalır). Tersi: pozitiflerde alım/BMI yüksek + doz-yanıtlı → mekanizma adayı dirilir (S01.20 yeniden açılır).

---

## 2. ARAMA KÜMELERİ (tekrarlanabilir, tarih-damgalı 2026-11-04)

| # | Veritabanı | Tam sorgu dizesi | Filtre | Beklenen | Ne aranır |
|---|---|---|---|---|---|
| L1 | Europe PMC REST | `TITLE_ABS:(fructose) AND TITLE_ABS:(malabsorption OR breath OR "hydrogen breath") AND TITLE_ABS:(prevalence OR dose OR threshold)` | 2010–2026 | ~80–150 | Doz-tabakalı prevalans (25g vs 50g; H2-eşiği Fig/Tab) |
| L2 | Europe PMC REST | `TITLE_ABS:(fructose) AND TITLE_ABS:(breath) AND TITLE_ABS:(symptom OR intake OR BMI OR obesity)` | 2010–2026 | ~60–120 | Semptom-alım/BMI ayrışması (S01.20 köprüsü) |
| K5-ALEHTE | Europe PMC REST (AYRI GEÇİŞ) | `TITLE_ABS:(fructose) AND TITLE_ABS:(malabsorption) AND TITLE_ABS:(null OR "no association" OR "not associated" OR "no difference")` | 2010–2026 | ~30–80 | En güçlü alım/BMI-null; adversarial brifingli |
| K5b | Europe PMC REST (AYRI GEÇİŞ) | `TITLE_ABS:("breath test") AND TITLE_ABS:(validity OR reproducibility OR methane OR "non-producer")` | 2010–2026 | ~40–80 | Test-geçerliği (H2-üretmeyenler, tekrarlanabilirlik) |

Dalga planı: Dalga-A (L1+L2, bağımsız kayıtlar) → Dalga-B (K5/K5b, ZORUNLU ayrı) → Dalga-C (S01.20-köprü eşleşmesi, ana-oturum).

---

## 3. PARALEL vs ANA-OTURUM AYRIMI

**Paralel swarm (bağımsız, paylaşımlı dosya yok):**
- Her araştırma alt-ajanı = TEK makale veya TEK arama-dizesi + `99_SABLONLAR/calisma-kaydi.md` + "figürler + supplementler, asla abstract".
- Çıktı = `02_LITERATUR/kayitlar/2026-s01-22-*.md` (chat özeti değil, dosya).
- Counter-evidence swarm'ı ayrı brifingli (K5).

**Ana-oturumda kalır (devredilmez):** Defter yazımı (≤400 krk, D/E + aleyhte) · S01.22-hükmü · sentez (09_SENTEZ) · DURUM · S01.20-köprü eşleşmesi · stale-check.

---

## 4. DOKUNULACAK DOSYALAR (kapalı liste)

- YENİ: `01_SORULAR/tur-286-*.md` (bu planın Stage-3 devamı).
- YENİ: `02_LITERATUR/kayitlar/2026-s01-22-*.md` (şablondan, makale başına bir).
- GÜNCELLE: `02_LITERATUR/iddia-defteri.md` (kanonik; chunk'a elle yok; yeni no diskteki max'tan, şu an 1149).
- GÜNCELLE: `02_LITERATUR/tanimlar.md` (malabsorpsiyon/eşik-doz/nefes-testi).
- NOT: `02_LITERATUR/veri-aciklari.md` VA-188 satırına S01.22-notu (yeni VA YOK).
- ŞERH (gerekirse): `01_SORULAR/soru-haritasi.md` §C (S01.22 satırı).
- ÜRET (Stage 3 sonrası zorunlu): `python 08_ARACLAR/uret.py` + sentez üretici; elle chunk yok.

---

## 5. DOĞRULAMA KOMUTLARI (GATE'ler — Stage 4'te çalışır)

```powershell
# proje kökü: projects/obezite-mekanizma-projesi
python -m unittest discover -s tests -v
powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1
python 08_ARACLAR\pmid.ps1 -Defter
```

```bash
# kit kökü: portable_agent_kit
python aikit.py check obezite-mekanizma-projesi
```

---

## 6. RİSKLER

- **Protokol heterojenliği:** doz (25/50g) + matriks + H2-eşiği (10/20 ppm) + zaman-penceresi farklı → tek "prevalans" sayısı K12e-tipi ikame üretir; protokol-sütunu ayrı tutulur.
- **H2-üretmeyenler (~%15):** negatiflik malabsorpsiyon-yokluğu değildir; CH4-ölçümsüz çalışma tavanlanır (D3).
- **Antibiyotik/laksatif/probiyotik confound'u:** nefes-H2'yi kaydırır; arındırılmamış kohort KORELE-tavanında kalır.
- **S01.20-ikincillik:** GI-mekanizma elendi; bu tur semptom-fenotipini mekanizma gibi yazmaz (vektör-hüküm yasağı).
- **T285-çakışma yasağı:** ED-mediation/HPF-izolasyon/prospektif-kohort T285'indir; bu tur o dosyalara DOKUNMAZ, o kayıtları alıntılamaz (eşzamanlı-oturum sınırı, T284 §5 emsali).
- **Paralel çakışma:** Stage 3 öncesi `git status --short` + `git log --oneline -3` zorunlu; iddia-no diskten (max 1149), planda rezerve edilmez.

---

## 7. STAGE 2 DOĞRULAMA (planın plana karşı denetimi — 2026-11-04)

- **K5 ayrı geçiş mi?** EVET — K5/K5b Dalga-B olarak ayrı dalga. K5'siz kapanış yok.
- **Operasyonel tanım var mı?** EVET — malabsorpsiyon/eşik-doz/nefes-testi/köprü-ayrımı bu dosyada tanımlı; `tanimlar.md` Stage 3'te güncellenir.
- **Chunk planı doğru mu?** EVET — indeks-önce; kanonik-önce; chunk'a elle yazı yok; iddia-no Stage 3'te diskten.
- **Paralel demetler gerçekten bağımsız mı?** EVET — kayıt dosyaları çakışmaz (`2026-s01-22-*` ad-uzayı T285'ten ayrı); ledger/sentez/köprü ana-oturumda; K5 brifingi ayrı; T285 dosya/kayıtlarına dokunulmaz.
- **Trigger-vs-background ayrımı?** AÇIK — yeni tetikleyici iddiası yok; S01.20-sonrası alt-mekanizma kalıntı-sınamasıdır. Z1/Z2 uygulanmaz; "sürücü" dili yasak.
- **Yanlış varsayımlar:** (a) doz-protokollerinin birleştirilebilir olduğu varsayımı — heterojenlik tek-eşiği çökertebilir (Ö2 en-zayıf); (b) nefes-pozitifliğin alım-vekil olduğu varsayımı — S01.20'ye göre köprü yoktur, varsayım test-nesnesidir; (c) H2-eşiğinin standard olduğu varsayımı — 10/20 ppm + CH4 farkı tavanlama gerektirir.
- **Daha ucuz alternatifler:** (a) yalnız mevcut GI-kayıtlarını yeniden okumak — doz-eşiği sorusunu §10c'ye göre kapatmaz; (b) VA-196/197 kohort peşine düşmek — prospektif-gecikmeli, S01.22'yi bloke eder; (c) T285'e katılmak — ayrı oturumun turudur, çakışma yasağı var.
- **Revizyon:** kapsam "prevalans + eşik-doz + test-geçerliği" olarak daraltıldı; T285-dokunmazlık kuralı eklendi; yeni-VA yasağı kondu (VA-188 notu); iddia-no rezervasyonu yasaklandı.

**Stage 2 hükmü:** Plan GUIDELINE §0–§3 + INDEX §A'ya uygun; K5 ayrı; tanımlar kilitli; chunk/ledger ayrımı temiz; tetikleyici iddiası yok; eşzamanlı-tur çakışması yok. **Burada DURDURULDU — uygulama Stage 3'e bırakıldı (swarm başlatılmadı).**
