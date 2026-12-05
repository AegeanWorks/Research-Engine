# DÜZELTME 2026-11-06 — T426–T431 VA-ataması YANLIŞ (tur-dosyası + ledger VA-etiketleri geçersiz; kanıtlar Fig-düzeyinde AYAKTA)

Tarih: 2026-11-06 · Kaydeden: gece-gündüz vardiyası, öz-denetim · Kapsam: turlar T426, T427, T428, T429, T430, T431 (iddialar 1688–1711, 24 satır, 6 commit)

## Ne oldu
T426–T431 turları, doğrulanmamış bir devir-notundaki (sabah-raporu pickup zinciri) VA-eşleşmesiyle planlandı;
02_LITERATUR/veri-aciklari.md (Tur 282, 2026-11-04 — kanonik VA-kaydı) ile karşılaştırılmadı. Sonuç: 6 turun VA-etiketi YANLIŞ.
Tur dosyaları + ledger satırlarındaki `VA-18x` ibareleri bu 6 tur için GEÇERSİZDİR.

| Tur | Dosyadaki VA-etiketi | Gerçek içerik (Fig-düzeyi, geçerli) | Kayıt VA tanımı | Hüküm |
|---|---|---|---|---|
| T426 | VA-184 | BPA-kohort-üçlüsü (Hoepner/Trasande/Lee) + K5-null | VA-184 = kronik stres/kortizol | ETİKET GEÇERSİZ; kanıt ayakta |
| T427 | VA-185 | Pestisit-karışımı (Warner-BKMR + HELIX-BWQS + K5) | VA-185 = BMR/REE | ETİKET GEÇERSİZ; kanıt ayakta |
| T428 | VA-186 | Triklosan-kohort-üçlüsü + K5-null | VA-186 = LA akısı/oksilipin | ETİKET GEÇERSİZ; kanıt ayakta |
| T429 | VA-187 | Alev-geciktirici (Erkin + K5-null) | VA-187 = rafine tahıl/glisemik yük | ETİKET GEÇERSİZ; kanıt ayakta |
| T430 | VA-188 | Kalıcı-pestisit (kohort-5 + K5-null) | VA-188 = fruktoz | ETİKET GEÇERSİZ; kanıt ayakta |
| T431 | VA-189 | PFAA (kohort-üçlü + K5-null) | VA-189 = protein oranı | ETİKET GEÇERSİZ; kanıt ayakta |

## Neden kanıtlar silinmedi
- 24 iddia satırı Fig/Tab-düzeyi gerçek kayıtlardır (spot-check geçti); D/E + aleyhte dolu; K12d temiz; mükerrer-YOK.
- Ledger append-only'dir: silme, kontrol-projeksiyonlarını + test-sayılarını bozar. Satırlar KALIR.
- Kısmi kapsam-çakışması vardır (T426-BPA ↔ T425-VA-183-BPA; T430-pestisit ↔ T400-VA-173-POP; T431-PFAA ↔ T399-VA-170-PFAS):
  aynı Fig'e ikinci iddia yazılmadı (K-T7 korundu; çift-kayıt-kontrolü her turda temiz).

## Bundan sonra nasıl atıf yapılır
- 1688–1711 arası satırlar **VA-184..189 kanıtı olarak ANILMAZ**; `T42x §5 (VA-etiketi geçersiz, bkz. bu düzeltme)` diye anılır.
- Gerçek VA-184 (stres/kortizol), VA-185 (BMR/REE), VA-186 (LA-akısı), VA-187 (rafine-tahıl),
  VA-188 (fruktoz), VA-189 (protein) turları AÇIK kalır; revival listeleri geçerlidir.
- T424 (VA-182-ftalat) ve T425 (VA-183-BPA) DOĞRU etiketlidir (registry ile uyumlu); bu düzeltmenin dışındadır.
- Kök-neden: tur-dosyası önce yazıldı, ledger sonra yazıldı; max-id bayattı (4 kez tekrarlandı: T413/T417/T429/T431).
  Kalıcı kural: **ledger-satırı ÖNCE yazılır, çift-kayıt-kontrolü koşulur, tur-dosyası SONRA yazılır.**

## Etkilenen dosyalar (değişiklik YOK — kayıt amaçlı liste)
- 01_SORULAR/tur-426-va184-seri.md, tur-427-va185-seri.md, tur-428-va186-seri.md,
  tur-429-va187-seri.md, tur-430-va188-seri.md, tur-431-va189-seri.md (başlıklarındaki VA-etiketleri geçersizdir)
- 02_LITERATUR/kayitlar/va18[4-9]-*.md, va19[0-9]-*.md (T426–T431 kayıtları; Fig-içerik geçerli, VA-etiketi geçersiz)
- 02_LITERATUR/iddia-defteri.md iddialar 1688–1711 (satırlar kalır; yukarıdaki atıf kuralı geçerlidir)
