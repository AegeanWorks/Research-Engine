# TUR 190 — Token denetimi, araçlar, ve K-T7 "tek yazım"

**Tarih:** 2026-10-10 · **Tetikleyici:** kullanıcı — *"token kullanımını performans/kaliteden ödün vermeden düşürelim; belki bir plugin veya protokol değişikliği"* → *"ne uygun görüyorsan"*
**Kanonik kayıt:** iddia **779**. ★ Bu dosya K-T7'nin **ilk uygulamasıdır** — bulguyu yeniden anlatmaz, yalnız *ne ölçüldü / ne değişti* der.

---

## ÖZET KARTI

| | |
|---|---|
| Yeni iddia | **779** (1 satır) |
| Yeni kural | **K-T7 "tek yazım"** |
| Yeni araç | `08_ARACLAR/kontrol.ps1` · `08_ARACLAR/pmid.ps1` · `.claude/skills/tur/SKILL.md` |
| Ölçülen kazanç | INDEX **56,6 → 31,3 KB** (%45) · **~14,5K → ~8K token/oturum** |
| Öz-düzeltme | **2** (bkz. §3) |
| Kalite kaybı | **yok** — kesilenler §7 NAKİL tanımında; AKIL listesi dokunulmadı |

---

## §1 — Ölçüm (tahmin yerine)

| Kalem | Ölçüm |
|---|---|
| INDEX.md, her oturum tam okunur (K0) | **56,6 KB ≈ 14,5K token** (sıkıştırma sonrası 24,6 KB'ydi) |
| → DURUM bloğu | **24,2 KB = dosyanın %43'ü** |
| → §A.1 (on bağlayıcı kural) | **10,4 KB** |
| Aynı bulgunun tekrarı | **7 dosyada** (iddia 765: defterde 4×, INDEX 2×, rapor 2×, tur-186 2×, tur-188, README, VA39-RAPOR) |
| ⚠ Kontrol: iddia satırı uzunluğu | 1.885 krk vs eski 1.674 → **yalnız %13 fazla** |

★ Son satır önemli: **sorun satır uzunluğunda ya da aramada değil.** Hipotezimi test ettim ve eledim.

## §2 — ⛔ İki kusurun ikisi de bana ait

1. **DURUM bloğunun kendi başlığı** *"bu blok **EKLENMEZ, ÜZERİNE YAZILIR**"* diyor — **sekiz tur boyunca (T150-T189) ekledim.**
2. **§A.1'e on bir kural** (K12b…K12k, K-T6) **düz paragraf** olarak yazdım → 4 KB'den 10,4 KB'ye.

Yani kullanıcının sorusunun cevabı *"daha az araştır"* değil: **kendi kuralıma uymak ve aynı şeyi bir kez yazmak.**

## §3 — Ne değişti

| Değişiklik | Sonuç |
|---|---|
| DURUM'un T150-T189 anlatıları + §A.1'in paragraf metinleri → `00_ARSIV/INDEX-durum-ARSIV.md` (**birebir**, Kural 7) | arşiv 27,4 KB |
| DURUM → **tur başına bir satırlık tablo** | 24,2 → 4,0 KB |
| §A.1'in on bir kuralı → **uygulanabilir tablo** (kural \| uygulanabilir hâli \| doğuran kusur) | 10,4 → ~8,2 KB |
| **INDEX toplam** | **56,6 → 31,3 KB · ~14,5K → ~8K token** |

**Öz-düzeltme 1 — INDEX tavanı:** bu sayıyı **üç kez tahminle koydum ve üç kez aştım** (§6 "Desen 4"). Dördüncüde **ölçtüm**: indirgenemez taban = §A 13,2 + §6 (K13 hata günlüğüm, AKIL) 4,7 + harita 6,3 + başlık 0,8 = **25,0 KB**; + DURUM 4 + 3 KB çalışma payı → **tavan 32 KB**, gerekçesi `kontrol.ps1` içine yazıldı.

**Öz-düzeltme 2 — betik kodlaması:** `.ps1` dosyalarını BOM'suz yazdım, PowerShell 5.1 onları ANSI okuyup Türkçe karakterleri bozdu ve parse hatası verdi. Bu projede **daha önce de yaşadığım** bir hata. UTF-8 BOM ile yeniden kaydedildi; kural skill'e yazıldı.

## §4 — Araçlar

**`08_ARACLAR/kontrol.ps1`** — her tur elle yazdığım ~25 satırlık bütünlük bloğu tek komuta indi: defter satır/max/mükerrer · tur bağlantıları (bilinen VA-61 kırığını ayırt eder) · numara çakışması (bilinen TUR 19'u ayırt eder) · **INDEX tavanı** · git durumu. Çıkış kodu 0/1.
→ İlk çalıştırmada **asıl sorunu kendisi yakaladı**: *"INDEX TAVANI AŞTI: 56,6 > 30 KB"*.

**`08_ARACLAR/pmid.ps1`** — kaynak kimliği + **otomatik geri-çekilme taraması**. Testte `24393035`'i (de Los Heros 2014) **geri çekilmiş olarak işaretledi**. ★ Bu bir **kalite** kazancı: K12b elle yapıldığında atlanıyordu, ve bu oturumda iki geri çekilmiş kaynak bulundum. Kullanım: `-Defter` (tüm defteri tara) · `-Baslik "..."` (başlıktan PMID).
⚠ Betik kendi sınırını da basıyor: *"bu tarama YALNIZCA PMID alanını görür"* (K12b'nin kendi dersi) ve *"kimlik doğru olması İÇERİĞİN doğru okunduğunu göstermez"* (iddia 748).

**`.claude/skills/tur/SKILL.md`** — tur işleyiş sırası, K13 kart formatı, defter satırı formatı, AKIL/NAKİL listesi, §A.4 sınırı, ve **dört ajanda bulunan hata tipleri kontrol listesi**. Kuralları INDEX'ten **kopyalamaz** (K-T7). İhtiyaç anında yüklenir.
⚠ Dürüst çekince: skill **taşımadır, yok etme değildir** — yüklendiğinde o da token harcar. Gerçek kazanç INDEX'in küçülmesinden geldi.

## §5 — K-T7 "TEK YAZIM" (yeni kural)

> Her bulgu **bir kez** yazılır. Kanonik ev **defter satırıdır** (D/E + aleyhte + nedensellik sütunlarını taşıyan yer = AKIL). Tur dosyası = K13 kartı + arama kaydı + *ne değişti* + iddia no. INDEX = **bir satır**. Banner = bir satır + iddia no. **Yeniden anlatım yok.**

**Neden kaliteyi düşürmez:** kesilen her şey PROTOKOL-BAGLAM §7'nin **NAKİL** tanımına girer — tekrar hiçbir akıl yürütme eklemez. **AKIL kapalı listesi dokunulmadı:** K13 ön-kaydı · K5 ayrı aleyhte arama · aleyhte sütunu · çelişki kaydı (iki yan) · **§6 hata günlüğü (4,7 KB, kısılmadı)** · Kural 7 üstü çizili metin · sözcüğün kanıt olduğu birebir alıntılar.

## §6 — Açık

- **Beklenen ek kazanç:** K-T7 uygulandığında tur başına çıktının ~%30-40'ı (ölçüm T191'de yapılacak — bu dosya karşılaştırma tabanıdır: **~5 KB**, oysa T184-T189 ortalaması **~12 KB**).
- ⚠ `HARITA-DOSYA-DIZINI.md` 125 KB (K-T2 ihlali, hâlâ açık) · `README.md` 89,3 KB ekle-yalnız (**VA-74**).
- ⚠ **Uzak depo yok** — yedek hâlâ tek makinede.
