# TUR 193 — Uzak yedek kuruldu, gizlilik ölçümle doğrulandı

**Tarih:** 2026-10-10 · **Tetikleyici:** kullanıcı — *"I have logged in to Github, if you are going to publish it should be private"* → *"Her şey private"*
**Kanonik kayıt:** iddia **785**

---

## ÖZET KARTI

| | |
|---|---|
| Yeni iddia | **785** |
| Depo | `github.com/Aegean-E/obezite-mekanizma-projesi` — **private** |
| Push | 5 commit · **532 dosya** · HEAD `ab04407` |
| Gizlilik | **ölçüldü**, iddia edilmedi (aşağıda) |
| Kapanan risk | **tek-disk** veri kaybı (T190-T192'de 3 kez uyarılmıştı) |

---

## §1 — Neden gerekliydi

T190, T191 ve T192'de üç kez şu uyarıyı yazdım: *"uzak depo yok → her şey tek makinede."*
Ve yedek dizini (`Obesity-YEDEK-2026-10-09-0826`) **aynı diskteydi** — yani bir disk arızası
~3 haftalık birikimin **tamamını** götürürdü. Yayınlamanın riski değil, **yedeksizliğin** riski
asıl problemdi.

## §2 — Yapılanlar

`gh` CLI kurulu değildi → `winget install GitHub.cli`. Kimlik doğrulama **cihaz-kodu akışıyla**
yapıldı (kullanıcı tarayıcıda onayladı): hesap `Aegean-E`, kapsam `repo`.
Depo `--private` ile oluşturulup push edildi.

## §3 — ★ Gizlilik: iddia değil ÖLÇÜM

| Kontrol | Sonuç |
|---|---|
| `private` | **true** |
| `visibility` | **private** |
| **Anonim erişim (token'sız `curl`)** | **HTTP 404** — dışarıdan depo *yok gibi* görünüyor |
| `fork` sayısı | **0** |
| İşbirlikçi | **1** — ve o da sahibin kendisi (`Aegean-E`, admin) |
| Yerel ↔ uzak HEAD | `ab04407` = `ab04407` ✓ |
| `07_ANALIZ/veri` sızıntısı | **0 dosya** (`.gitignore` çalıştı) |

★ 404 testi önemli: `private: true` alanına güvenmek yerine **dışarıdan gerçekten erişilemediği**
bağımsız olarak doğrulandı.

## §4 — Yayın öncesi içerik incelemesi (kullanıcıya sunuldu)

**Giden kişisel sağlık verisi — 22 dosya:**
`G00`-`G20` + `KLINIK-TAMIR-REHBERI.md`. İçerik: cinsiyet, yaş, boy, 8 obezite döngüsü,
BMI zirvesi, **meslek (hekim/nöroloji)**; tirzepatid (G02/G03/G06), **retatrutid (G17)**,
SGLT2i (G18), ketojenik (G04), antioksidan denemesi (G10), NAC/GlyNAC (G20).

⚠ **Her commit'te gerçek ad + e-posta kalıcı olarak gömülü** — geçmiş yeniden yazılmadıkça
silinemez. Yani bu, **adı belirli bir hekimin kendi ilaç kullanım geçmişi**.

✅ **Temiz çıkanlar:** gerçek API anahtarı **yok** (yalnız USDA'nın herkese açık `DEMO_KEY`'i);
ham veri (~6 GB) `.gitignore` ile dışlanmış.

**Seçenek (B) sunuldu ve reddedildi:** `04_GOZLEMLER/` dışlanarak tıbbi verinin yalnız diskte
kalması. Kullanıcı **(A) her şey private** dedi. ★ Gerekçe makul: defterde **22 satır** G##
dosyalarına bağlanıyor ve n-of-1 gözlemler projenin **girdisidir** (R18b/D8-E1) — yani kısmi
yedek, eksik yedektir.

## §5 — Kalan riskler

⚠ **Private ≠ gizli.** Veri GitHub sunucularında durur; eklenen her işbirlikçi görür; hesap
kurtarma yoluyla erişilebilir.
⚠ **Commit metadata'sı geri alınamaz** (ad/e-posta).
⚠ **Tek nokta artık GitHub hesabının kendisi** → 2FA açık olmalı. **Doğrulanmadı → VA-82.**
⚠ `has_issues: true` — private depoda önemsiz, istenirse kapatılabilir.

---

## §6 — Sertleştirme ve sürekli nöbetçi (iddia 786)

**Sertleştirildi:** `has_issues` → **false** · `has_projects` → **false** · `has_wiki` → false.
`allow_forking` **değiştirilemedi (HTTP 422)** — ★ eksiklik değil: GitHub o ayarı yalnız
*organizasyon* deposunda değiştirtir; kişisel private depoda fork **yalnızca erişimi olanlarca**
yapılabilir, ve işbirlikçi yalnız sahip. Yan kanal temiz: **deploy key 0 · webhook 0 · davet 0**.

**★ Asıl iş — nöbetçi.** `kontrol.ps1`'e **§6 UZAK DEPO GÜVENLİĞİ** eklendi. Her turda:

| Koşul | Davranış |
|---|---|
| `private` değil | ⛔ **SORUN** — *"DEPO PUBLIC! 22 kişisel sağlık dosyası var"* |
| işbirlikçi > 1 | ⛔ SORUN |
| deploy key / webhook > 0 | ⛔ SORUN |
| uzak depo yok | ⛔ SORUN |
| yerel ≠ uzak HEAD | ⚠ *git push* |

→ **Gizlilik artık tek seferlik doğrulama değil, sürekli koşul.** Bir kaza veya başka bir ajan
depoyu public yapabilir; nöbetçi bunu bir sonraki turda yakalar.

## §7 — ⚠ 2FA: burada bir şey uydurmadım

`gh api user` → `two_factor_authentication: **null**`.

★ **`null` "kapalı" demek DEĞİL, "okuyamıyorum" demektir.** Bu alan `user` kapsamı gerektirir;
token'ımızda `gist, read:org, repo` var. Bunu *"2FA kapalı"* diye raporlamak, T150-T188'de başka
ajanlarda denetlediğim **doğrulanmamış hüküm** hatasının aynısı olurdu.

Nöbetçi bu yüzden **üç** durumu ayırıyor: açık ✅ / kapalı ⛔ / **okunamadı ⚠ "KAPALI SAYMA"**.

⛔ **Sert sınır:** GitHub'da **2FA'yı API ile etkinleştirmek mümkün değildir** — TOTP/passkey
kurulumu zorunlu olarak etkileşimlidir. Bu adım **yapısal olarak kullanıcıya aittir**:
`github.com/settings/security`.

⚠ Commit metadata'sındaki ad/e-posta geri alınamaz. `git filter-repo` ile geçmiş yazılabilir ama
**yıkıcıdır** ve defterde kayıtlı commit hash'lerini (785: `ab04407`) geçersiz kılar → önerilmez.
