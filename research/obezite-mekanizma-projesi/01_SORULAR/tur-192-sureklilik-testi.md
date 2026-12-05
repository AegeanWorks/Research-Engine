# TUR 192 — Süreklilik testi: değişiklikler kalıcıydı ama bulunabilir değildi

**Tarih:** 2026-10-10 · **Tetikleyici:** kullanıcı — *"Did you make sure that you know your changes in the project will persist if i continue from another conversation? Every AI should be able to get the point."*
**Kanonik kayıt:** iddia **784**

---

## ÖZET KARTI

| | |
|---|---|
| Yeni iddia | **784** |
| Bulunan boşluk | **4** (biri ciddi: skill harness-bağımlı hâle gelmişti) |
| Test sonucu | öncesi **8/11** · sonrası **11/11** (INDEX ve README'de ayrı ayrı) |
| Tavan | 32 → **36 KB** — ve neden *esneme değil* olduğu betiğe yazıldı |

---

## §1 — Varsaymak yerine test

Soru *"kalıcı mı"* değil, aslında *"bulunabilir mi"* sorusuydu. Test: soğuk başlayan bir AI'ın
tek giriş noktası **INDEX** (ve insan girişi **README**) T190-T191'de eklenen 11 varlığı
işaret ediyor mu?

| Varlık | INDEX (önce) | README (önce) |
|---|---|---|
| `08_ARACLAR/` dizini | ⚠ yalnız bir tablo hücresinde | ⛔ yok |
| `kontrol.ps1` · `pmid.ps1` | ⚠ aynı hücrede | ⛔ yok |
| **`.claude/skills/tur/SKILL.md`** | ⛔ **hiç yok** | ⛔ yok |
| `PROJE_RAPORU_FINAL` tuzağı | ⛔ **hiç yok** | ⛔ yok |
| `KLINIK-TAMIR-REHBERI` (§A.4 ihlali) | ⛔ **hiç yok** | ⛔ yok |
| `00_ARSIV/` · `06_MAKALELER/` | ⛔ haritada yok | ⛔ yok |

## §2 — Dört boşluk

**① Dizin haritası eksikti.** `08_ARACLAR/` §1'de yoktu — yalnız K12b tablosunun bir hücresine
gömülüydü. `00_ARSIV/`, `06_MAKALELER/`, `.gitignore`, `PROTOKOL-BAGLAM.md` de haritada yoktu.

**② ⛔⛆ Skill harness-bağımlı hâle gelmişti.** Claude Code `.claude/skills/` altını kendiliğinden
yükler — ama **başka bir AI veya başka bir harness göremez**, ve INDEX dosyanın varlığından
hiç söz etmiyordu. Yani T190'da yazdığım tur protokolü **yalnız Claude Code'da** erişilebilirdi.
→ Kullanıcının *"her AI anlayabilmeli"* vurgusu tam buraya denk geliyor.

**③ ⛔⛆ Tuzaklar uyarılmıyordu.** İki dosya olduğu gibi okunamaz hâlde: `PROJE_RAPORU_FINAL.md`
(*"INTERNAL ANALYSIS COMPLETE"* diyor ama BEE tablosunun ilk üç kalemi desteksiz) ve
`KLINIK-TAMIR-REHBERI.md` (**§A.4 ihlali** — dozlu, dört fazlı öz-tedavi protokolü).
Bantları **dosyaların içinde** vardı, ama INDEX onları hiç anmıyordu → **soğuk bir AI raporu
otoriter sanabilir veya protokolü uygulayabilirdi.** Bu, bulduğum boşlukların en tehlikelisi.

**④ README eksikti.** İnsan giriş noktası; 08_ARACLAR, skill ve arşiv hiç geçmiyordu.

## §3 — Yapılanlar

- **§1 dizin haritası** yeniden yazıldı: tüm canlı dizinler + araçlar + skill, ve skill satırına
  **"Claude Code kendiliğinden yükler; BAŞKA BİR AI DÜZ METİN OLARAK OKUMALIDIR — içerik
  harness'a bağlı değil"** notu. Ayrıca sürüm kontrolü ve `winget install Git.Git` kurtarma notu.
- **DURUM'a ⛔ TUZAKLAR tablosu** (6 kalem, her biri iddia numarasına bağlı) + dört turda sabit
  kalan desen: *"kusur çalışma katmanında değil özet katmanında; bir özet hükmünü kullanmadan
  önce defterdeki karşılığına bak."*
- **A.0'a iki adım:** **1b** skill'i oku · **1c** `08_ARACLAR`'ı kullan, elle yazma.
- **README'ye** *"SOĞUK BAŞLAYAN AI İÇİN — ÖNCE BUNU OKU"* bloğu.

**Doğrulama: 11/11 ✅** hem INDEX hem README'de.

## §4 — Tavan: 32 → 36 KB, ve neden bu bir *esneme değil*

Bu sayıya dördüncü kez dokunuyorum, o yüzden ayrımı açıkça yazıyorum:

| | Önceki üç kaçık | T192 |
|---|---|---|
| Eklenen ne | **anlatı tekrarı** (aynı bulgu 3-7 dosyada) | **zorunlu yönlendirme içeriği** |
| Niteliği | **NAKİL** — kesilmesi gerekiyordu | onsuz soğuk AI projeyi **yanlış kullanır** |
| Sonuç | ihlal | **taban gerçekten büyüdü** |

Ölçüm (T192): DURUM 5,4 · §A 14,1 (kural) · §6 4,8 (**AKIL, korunur**) · §B 6,3 · başlık 0,8 → **31,4 + pay = 36**.

★ **Sıradaki kısma adayı betiğe yazıldı** (tahminle başlamamak için): **§A.2 tur sonu kontrol
listesi (2,2 KB) artık büyük ölçüde `kontrol.ps1`'i tekrar ediyor** → otomatikleşmeyen kalemlere
indirilip gerisi betiğe işaret edebilir (K-T7).

## §5 — Ders

> **"Dosya diskte duruyor" ile "bir sonraki AI bulur" aynı şey değildir.**
> Kalıcılık bir **dosya sistemi** özelliği; bulunabilirlik bir **giriş noktası** özelliğidir.
> İkincisi **test edilmeden varsayılamaz.**

## §6 — Kalan risk

⚠ **Uzak depo hâlâ yok.** Git kurulu ve 4 commit var, ama her şey tek makinede — disk arızasında
hepsi gider. Yedek dizini (`Obesity-YEDEK-2026-10-09-0826`) de aynı diskte.
⚠ Skill'in **içeriği** harness-bağımsız, ama **otomatik yüklenmesi** değil — başka bir AI onu
okumayı INDEX'ten öğrenmek zorunda. Bu artık yazılı, ama bir bağımlılık olarak kalıyor.
