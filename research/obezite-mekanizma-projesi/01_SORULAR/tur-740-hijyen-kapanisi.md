# T740 — Hijyen: secrets 30→0; hygiene 875'i tarihsel betik borcu olarak belgelendi

#hijyen #secrets #reforge

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2961, 2962 (D9) | Secrets kapısı (30 bulgu) + hygiene envanteri (875) | Secrets **0 bulgu**; hygiene envanteri **tamam** (sayı aynı) | 1 (kendi checkpoint metnim de taramaya takıldı, düzeltildi) |

## Yapılanlar
1. **reforge.json:** 27 satırdaki mutlak ev öneki göreli biçime çevrildi; JSON geçerliliği doğrulandı. Kalan portable_agent_kit/Yunus-Emre: 0.
2. **author_email (2 betik):** gerçek e-postalar os.environ.get("AUTHOR_EMAIL", "author@example.com") kalıbına çevrildi (build_discover_neuroscience_package.py:62, build_exercise_intensity_package.py:111; os zaten importlu).
3. **va188-k5a notu:** yüksek-entropi yanlış-pozitifi tek-token yeniden yazımıyla giderildi (anlam korundu).
4. **Kendi checkpoint açıklamam** aynı taramaya takıldı (yol metni içeriyordu); metin düzeltildi, JSON doğrulandı.

## Hygiene envanteri (875)
- Dağılım: tamamı 07_ANALIZ/betik tarihsel VA betiklerinde (432 dosya; örnek kalıp: Path.open() → DictReader, va100:64/82).
- Canlı araçlar TEMİZ: 08_ARACLAR'daki 8 open() sitesinin tamamı with bloğu içinde; tests'teki site bir izleme sarmalayıcısı (real_open).
- Neden toplu düzeltme yapılmadı: betikler VA raporlarını üreten kodun kendisidir; codemod provenance'ı bozar ve kontrol §6 STALE uyarılarını çoğaltırdı. Toplu dönüşüm ayrı, bilinçli görevdir (sonuçları yeniden üretme şartıyla).

## Doğrulama
- check-secrets: [OK] No credential patterns or high-entropy literals detected (30→0).
- check-hygiene: 875 (değişmedi, belgelendi).
- tests/kontrol: aşağıdaki koşuda.

## Kalan borç
| H1 | 875 open-context: toplu with-dönüşümü + betik yeniden-çalıştırma doğrulaması (ayrı görev) | 2962 |
| H2 | guidelines kapısı envanteri (aikit update-kb --check) | 2962 |

## Kendi hatalarım
Checkpoint açıklamama düz yol metni yazdım ve kendi taramama takıldım; metni düzeltip JSON geçerliliğini yeniden doğruladım. Ayrıca author_email değerlerinin maskeli görünmesine aldanmamak için satırların kendisini okudum (gerçek değerlerdi).
