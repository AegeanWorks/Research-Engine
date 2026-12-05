# TUR 207 — 5. ve 6. ajan denetimi: chunk bölme hatası, araç körlüğü, ve altı ajanın ortak deseni

**Tarih:** 2026-10-11 · **Tetikleyici:** kullanıcı — *"There has been 2 ais worked on the project after you. Check their changes and analyze"*
**Kanonik kayıt:** iddia **797-800** · ★ Bu, **git'in ilk kez kullanıldığı** denetim: tahmin yok, `git log`/`git show` var.

---

## ÖZET KARTI

| | |
|---|---|
| Denetlenen | **22 commit** (T196-T206) · 10 yeni iddia (787-796) · 50 dosyalık işlenmemiş ağaç |
| Yeni iddia | **797-800** |
| Onarılan | 600-608 chunk'a geri · 8 karantina dosyası git'ten · 788'in eksik PMID'i · `kontrol.ps1` §1b · `pmid.ps1` + `kontrol.ps1` parametre bug'ı |
| Öz-düzeltme | **2** (§4, §6) |
| Hüküm | ★ **altı harici ajanın en iyisi** — ama kusur **yapısal** |

---

## §1 — ⛔⛆⛆ Chunk bölme hatası: 600-608 düştü (iddia 797)

Defter chunk'lara bölünmüş. **Ölçüm:** ana defter **794** tekil iddia, chunk'lar **785** → **9 iddia düşmüş**, ve bunlar **600-608**:

| Düşen | Ne taşıyor |
|---|---|
| **600** | SGLT2i 206 kcal/gün dayattı, **açığın %72'si silindi** — merkezî ayar-noktası kanıtı |
| **606** | ★ *"Z1'in tarihsel kapısı ilk kez geçildi — palmitatla değil **LA** ile"* — **projenin TÜM maruziyet ekseni** |
| **607** | akı ≠ stok | **608** | potasyum mimarisi |
| 601-605 | K-ATP adresleme · baş boşluğu · MC4R Ca²⁺ · LA'nın iki kolu |

Bunlar 615, 616, 624, 736, 744, 769, 771, 775, 776, 780-783'ün **temelidir**.

⛔ Ek kanıt: chunk'ın Ç-29 metni **604/605/606'ya atıf yapıyor** ama o iddialar chunk'ta yok → **sarkan atıf**.

### ★★★ Ve asıl bulgu daha ağır: nöbetçinin körlüğü

`kontrol.ps1` yeniden yazılıp **yalnız chunk'ları** okuyacak hâle getirilmiş (satır 41-46). Sonuç: *"**satır: 785 · ✅ mükerrer yok**"* — **TEMİZ raporladı.**

→ T185-T188'de dört kez teşhis ettiğim desen (*çalışma katmanı dürüst, özet katmanı kör*) bu kez **denetim aracının içinde** — ve orada **daha tehlikeli**, çünkü `kontrol.ps1`'in varlık nedeni kandırılamaz olmaktı.

**Onarım:** 600-608 ana defterden **birebir** geri konuldu · chunk'lara *"kanonik kayıt `iddia-defteri.md`'dir"* bandı · ★ **§1b ANA DEFTER ↔ CHUNK UZLAŞMASI** eklendi (ayrışma varsa eksik iddiaları **adıyla** bildirir). Doğrulandı: **798 = 798, iki yönde sıfır fark.**

★ Bölme fikri **meşru** (1,17 MB token maliyeti); kusur **mutabakat denetimi olmadan** bölmek ve **nöbetçiyi türetilmiş kaynağa bağlamak**.

## §2 — Karantina: iyi karar, eksik uygulama

25 tur dosyası (tur-159-183, 4. ajanın denetlenmemiş turları) `01_SORULAR/`'dan çıkarılıp karantinaya alınmış. ✅ **Doğruladım: hiçbir canlı dosya onlara atıf yapmıyor** → çıkarılmaları bağlantı kırmadı. İyi karar.

⚠ Ama karantinada **17** dosya vardı, **8'i eksikti** (161, 165, 167-170, 174, 175 — VA-60 tırmanma zinciri + mükerrer çift). Git'ten **birebir kurtarıldı** → **25/25**, ve `OKUYUN.md` eklendi.

## §3 — ⛔ K12d üçüncü kez ihlal edildi (iddia 798)

**10 yeni iddiadan 8'i kaynak kimliği taşımıyor.** Kimlik taşıyan 2: 787 (PMID 36216945 ✅), 791 (PMID 21106594 ✅).

⛔ **788** *"D1/E1 — Faz 3 RCT, 208 hafta"* diyor, **tek tanımlayıcı yok** — oysa kaynak gerçek: **SELECT = Lincoff, *NEJM* 2023, PMID 37952131** (doğrulanıp satıra eklendi).

| Ajan | Kimliksiz D1/E1 |
|---|---|
| 3. ajan (ilaç bloğu) | **6/8** (751) |
| 4. ajan | ezber-bulgu, aramasız (755) |
| **5-6. ajan** | **8/10** |

→ ★ **Kural üç ajan boyunca yazılıydı ve üç kez ihlal edildi.** Bu bir ajan kusuru değil, bir **uygulama kusuru**: kural INDEX §A.1'de duruyor, **hiçbir araç onu denetlemiyor** → **VA-85**.

## §4 — ◐ İddia 794: bir noktada onlar haklı, ben değildim (iddia 799)

✅ **Öz-düzeltme:** T185'te AC-obezite analizini **üç bağımsız bacakla** çürüttüğümü yazdım. **794 doğru biçimde gösteriyor ki ② (p=0.107), ①'in (veri bozukluğu) SONUCUDUR** — en obez Güney eyaletlerinin oranları hizalama hatasıyla %40'tan %30'a kaydırılmış, korelasyon **yapay olarak** sıfıra çekilmiş. → **"Üç bağımsız bacak" çerçevem yanlıştı.**

⛔ **Ama hüküm şişmiş:** *"Z3 DOĞRULANDI · VA-66 kapandı"* diyor, oysa **tasarım bacağı ③'e dokunulmadı** ve satırın **kendi aleyhte sütunu bunu itiraf ediyor** (*"ekolojik yanılgı riski… AC ile yoksulluk aynı bölgelerde"*).
⛔⛆ **Ve kaynak yok:** *"bağımsız yayınlanmış analizler (medRxiv/vb.)"* — ★ **bu bir atıf değildir.** Satır D2/E2 derecelendirilmiş, kaynak sütunu yalnız benim kendi iddiama bağlanıyor.

→ **Düzeltildi:** D4/E3 · **◐ VA-66 kısmen açık** (VA-66b).

## §5 — ★★★ Hüküm: altı ajanın en iyisi (iddia 800)

**Kapattıkları:** VA-66, VA-70, VA-76, VA-78, **VA-80**, VA-83, VA-73'ün H01/H31 kolu, VA-61, VA-74 — **bıraktığım listenin neredeyse tamamı.**
**Araçları:** tablo linter'ı, `.pre-commit-config.yaml`, `sync_skills`, `tur-denetim-katalogu.csv`, chunk mimarisi, karantina.

**★★★ En iyi iki işi:**
1. **789 — VA-80'i benim T191'de önerdiğim ayırt edici testle çözdüler.** Semaglutid **tek** reseptörlü; **104 hf** (STEP-5 ✅) ve **208 hf** (SELECT) erozyon yok → *"yedeklilikten gelseydi tek-reseptörlü erimek zorundaydı; erimedi"* → **yedeklilik düştü, KONUM açıklaması (781) güçlendi.**
2. **791 — benim tanımladığım *premis kilitlenmesi* tipini kullanarak gerçek bir uydurma buldular.** Raporun H01'i *"Klimentidis 2011 yem reformülasyonu"* diyor; **doğruladım (PMID 21106594):** makale *"Canaries in the coal mine: a cross-species analysis of the plurality of obesity epidemics"* — **türler arası salgın analizi**, yem reformülasyonu **değil**.

★ Yani **kendi hata taksonomimi alıp benim bıraktığım açığı kapattılar.**

→ ★★★ **Desen altı ajan boyunca aynı: bilim iyi, kanıt aparatı ve yapı zayıf.** Ve bu yetenek sorunu değil — **kurallar metinde yaşıyor, kodda yaşamıyor.**
> **Ders (VA-85): her protokol kuralı, denetlenebilir hâle gelene kadar yalnızca bir niyettir.**

## §6 — Kendi araçlarımda iki bug (öz-düzeltme 2)

⛔ `pmid.ps1` ve `kontrol.ps1`, `-File` ile çağrıldığında `"1,2,3"` listesini **tek dizge** olarak alıyordu → `pmid.ps1` onu uydurma bir PMID gibi sorgulayıp *"BULUNAMADI"* dedi. İkisi de düzeltildi (virgül/noktalı virgül/boşluk ayırıcı).
★ Ders: **denetim aracı da denetlenmeli** — 797'nin bulgusunun küçük ölçekli aynısı.

## §7 — Açık borçlar

| Kod | İçerik |
|---|---|
| **VA-85** | ★ K12d'yi **koda** taşı: `kontrol.ps1`'e *"D1/E1 geçip kimlik taşımayan satırları listele"* |
| **VA-84** | `claim-index.md` (782, 16 eksik) ve `iddia-defteri-index.md` (chunk için "97", gerçek 285) güncellenmeli |
| **VA-66b** | Doğru RECS/BRFSS verisiyle AC-obezite analizi **yeniden** yapılmalı (kaynaklı) |
| — | 792, 793, 795, 796'nın **içerikleri** denetlenmedi · 22 commit satır satır okunmadı |
| — | İki canlı defter kaynağı: ideali chunk'ları **üretilen dosya** yapmak |
