# Tur 522 — Florent 2020 tezi tam metni: HAL bot-engeli, sonuç hükmü verilmedi (İddia 2022–2024)

`#LEPTOB` `#HAL` `#tam-metin` `#bot-engeli` `#K12g`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t522.md`](../scratch/k13-t522.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** T519'da özeti okunan PI tezinin (HAL tel-04117239v1) **tam metnini okuma girişimi** — T517/T518'de tam metnin özetten fazla veri içerdiği gösterilmişti.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK — ilaç adı yalnızca kaynak künyesinde geçer.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2022–2024 (3) | 0 | 0 — LEPTOB açık kalır | 0 (Ö1/Ö3 belirsiz) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Tam metinde sayısal sonuç yok | **Belirsiz — test edilemedi:** HAL `fileMain_s` URL'si (`tel-04117239/document`) ve üç alternatif (`hal.science/...`, `v1/document`, `api.archives-ouvertes.fr/file/...`) **bot koruması (Anubis) HTML'i** döndürdü; PDF indirilemedi → **hüküm verilmedi** | ⚠ **Belirsiz** |
| **Ö2** | Protokol detayları var | **Kısmen:** theses.fr API'den yeni **künye/kurum** alanları alındı (aşağıya bakın); tam metin detayına erişilemedi | ⚠ **Kısmen** |
| **Ö3** | Fare/insan karışması yok | **Belirsiz:** tam metin okunamadı → test edilemedi | ⚠ **Belirsiz** |

## §2 — Yeni künye alanları (theses.fr API)

- **NNT:** 2020LILUS031 · **Tez DOI'si:** `10.70675/6a69793bzd639z47c3z8784zce017624cd82` (doi.org → theses.fr sayfasına çözülüyor, alternatif PDF değil).
- **Yazar:** Vincent Florent · **Yöneticiler:** Marc **Baroncini** ve Vincent **Prévot** (LEPTOB study director'i, T509).
- **Laboratuvar:** Lille Neuroscience et Cognition (**U1172**) · **Disiplin:** Neurosciences · **Durum:** soutenue, 22/06/2020.
- **Anahtar kelimeler:** hypothalamus, energy homeostasis, anorexia, obesity, **IRM**, **tanycytes** — LEPTOB'un görüntüleme + tanycit mekanizması kapsamıyla uyumlu.
- HAL tam metin aramasında `LEPTOB` → **0 hit** → terim indekslenmiş metinde görünmüyor (kesin değil; metadata/özet tabanlı arama olabilir).

## §3 — Hüküm

- **LEPTOB açık kalır.** Tam metin erişilemediği için «sonuç var/yok» hükmü **verilmedi** (K12g: 403/bot engeli negatif kanıt değil — T514 CTIS, T515 Cloudflare, T520 Zenodo dersleri).
- T519'da özet düzeyinde edinilen tek doğrudan durum kanıtı («**Les recrutements pour cette seconde étude sont en cours**», 2020) korunur; tez tarihi (22 Haz 2020) ile LEPTOB ilk kaydı (Tem 2020) arasındaki kronoloji bunu destekler.
- Diğer borçlar (VA-44, 740, T495, SINTER, VA-159) değişmedi.

## §4 — Ne değişti

- **İddia 2022–2024** eklendi; türetilmiş dosyalar yenilendi.

## §5 — Kalibrasyon

Bu turda yeni bilimsel veri **eklenmedi**; katkı (i) tez künyesinin/kurum ağının belgelenmesi ve (ii) tam-metin kanalının güvenilmezliğinin kaydedilmesidir. Ders: bir kaynak bulunsa bile **erişim katmanı** ayrı bir doğrulama gerektirir — T517'de SfN PDF'i erişilebilirdi, burada HAL Anubis engeli nedeniyle erişilemedi; aynı kaynak sınıfı farklı erişilebilirlik gösterebilir.
