# TUR 209 — Türetilmiş dosya üretimi, künye gürültüsü ve çöküş çağlayanı nöbetçisi

**Tarih:** 2026-10-11 · **Tetikleyici:** kullanıcı — *"Ne uygun gördüysen onu yap"* (T208'de önerdiğim ①→③→② sırası)
**Kanonik kayıt:** iddia **804-808**

---

## ÖZET KARTI

| | |
|---|---|
| Yeni iddia | **804-808** |
| Kapanan borç | **VA-84** (chunk + indeksler artık üretiliyor) |
| Yeni araç | `08_ARACLAR/uret.py` · `08_ARACLAR/atif.py` · `08_ARACLAR/cokus.py` |
| Yeni denetim | `kontrol.ps1` **§12** (türetilmiş dosya tazeliği) · **§13** (çöküş çağlayanı) |
| Onarılan | `uret.py`'nin yanlış doğrulama özelliği · sayfa-numarası regex'i (3 yanlış pozitif) · §11'in ±5 tolerans kaçamağı |
| Öz-düzeltme | **4** — kendi aracımda dört ayrı kusur buldum (§2, §3, §4, §4b) |

---

## §1 — ① Türetilmiş dosyalar artık projeksiyon (iddia 804)

T207'de chunk'lardan **iddia 600-608 düşmüştü** ve `kontrol.ps1` hatayı **göremedi** — nöbetçi tam da bozulan dosyayı okuyordu (797). T208'de §1b ile *belirti* kapatıldı; bu turda **kök neden** kapatıldı.

Kök neden "elle bölme" değil, **iki canlı kaynağın var olmasıydı** — K-T1 *"tek ev"* ihlali.

**`08_ARACLAR/uret.py`:** kanonik kaynak **yalnız** `iddia-defteri.md`; 2 chunk + `iddia-defteri-index.md` + `claim-index.md` ondan üretilir, her birinin başına *"⛔ ÜRETİLMİŞTİR — ELLE DÜZENLEME YOK"* bandı konur. `--kontrol` kipi yazmadan karşılaştırır → `kontrol.ps1` **§12** her tur yeniden üretip diskle kıyaslar.

★ **Naif üretim defteri yok ederdi:** defter yalnız iddia satırı içermiyor — **10 başlık, 170 blockquote, 52 başka tablo satırı, 75 düz metin satırı** var. Bu yüzden bölme kuralı: *her satır, kendisinden önceki son iddia numarasının chunk'ına gider.* Böylece Ç-28/Ç-29 bölüm metinleri ilgili iddiaların yanında kalıyor.

**Canlı test:** `claim-index.md`'ye kasten bir satırsonu eklendi → §12 ayrışmayı yakaladı ve dosyayı **adıyla** söyledi.

## §2 — ★ Yanlış özelliği test etmek (iddia 805)

`uret.py`'nin ilk sürümü şunu test etti: *"chunk gövdelerinin birleşimi ana defteri birebir yeniden üretmeli."* **Test başarısız oldu ve üretimi doğru biçimde iptal etti** — ama kusur üretimde değil **testin kendisindeydi.**

Ana defterin fiziksel sırası **sayısal değil**:

| Satır | İddia |
|---|---|
| 1-489 | 1-500 |
| 490-586 | 501-597 (backfill) |
| **587-879** | **215-481** ← numarası küçük, dosyada sonra |
| 888+ | 600-807 |

Sıra 500 sınırını **3 kez** aşıyor → sayı-tabanlı bölme hiçbir zaman "bitişik dilim" olamaz.

→ Doğru özellik *"birleşim = orijinal"* değil, **"hiçbir satır kaybolmaz veya çoğalmaz"** (çok-küme korunumu).

★★★ Bu, iddia 800'ün (*"kurallar metinde yaşıyor, kodda yaşamıyor"*) **eşi ve tersi**: bir kural kodlanmış olsa da yanlış şeyi kodluyorsa koruma sağlamaz — ve yanlış test **"✅ geçti"** diyerek güvenlik yanılsaması üretir. **Yanlış özelliği test etmek, hiç test etmemekten daha yanıltıcıdır.**

## §3 — ⛔ Kendi aracım sayfa numaralarını iddia sandı (iddia 806)

Çöküş denetimi için `Bağlı` sütunundan iddia numarası çıkarmak üzere `\b([1-9]\d{1,2})\b` kullandım. **Eyleme dönük kümede %100 yanlış pozitif:**

| İddia | Sanılan atıf | Gerçek |
|---|---|---|
| 74 | "90" | *Endocrinology* 1976;98(1):84-**90** |
| 120 | "448" | *Nature* 2020;578(7795):444-**448** |
| 76 | "476" | *Metabolism* 1999;48(4):472-**476** |

⛔⛔ **Asıl bulgu:** aynı regex `uret.py`'nin `claim-index.md` üretimine **çoktan girmişti** — ürettiğim çapraz-atıf indeksi kendi hatamı 801 satıra yayıyordu.

**`08_ARACLAR/atif.py`:** markdown bağlantı, PMID/PMC/NCT, DOI gövdesi (`10\.\d{4,}/...`), `YYYY;CİLT(SAYI):SS-SS`, yıl, sayfa aralığı, cilt(sayı), yazar deseni, proje kodları **önce silinir**; kalan yalın sayılar atıf sayılır.

✅ **Doğrulama:** 3 yanlış pozitifin üçü de elendi · 775 ve 797'nin **4/4 + 4/4** gerçek atfı korundu · DOI sızıntısı (120 → `[10]`) kapatıldı.

★★★ 797 **araç körlüğüydü**; bu **araç hatasıdır**. Ortak ders: *"denetim aracı da denetlenmeli."*

## §4 — ③ Çöküş çağlayanı: sıfır bulgu, ve bunu neden kaydetmek gerekti (iddia 807)

Defterde *"bu iddianın dayanağı çöktü"* mekanizması yoktu: 671'in kaynağı influenza makalesi çıkınca ona bağlı **Ç-29'u elle aramak** zorunda kalmıştım.

**`cokus.py` + §13:** geçersiz kılınan her X için, X'i anan her Y'nin **Durum veya Aleyhte** sütununda şerh (`~~ ⛔ ◐ ⚠`) olmalı.

**Sonuç: 34 geçersiz iddia · onları anan 47 satır · şerhsiz 0.**

★★ **Ama "temiz" demeden önce testin boş olup olmadığını ölçtüm** — çünkü *"disiplin tutuyor"* ile *"test hiçbir şey ölçmüyor"* **aynı çıktıyı verir**:

| | |
|---|---|
| şerh taban oranı | **484/805 = %60** |
| bağımlı kümede | **47/47 = %100** |
| şans olasılığı | 0.60⁴⁷ ≈ **2×10⁻¹¹** |

→ Zenginleşme gerçek, test boş değil. Ölçüt *"satırın herhangi bir yeri"*nden **Durum/Aleyhte sütunu**na daraltıldı (taban %67→%60, bağımlı küme %100'de kaldı).

**İki yönlü sentetik sınama:**

| Sentetik satır | Beklenen | Sonuç |
|---|---|---|
| şerhsiz bağımlı | yakalanmalı | ✅ yakalandı |
| Durum/Aleyhte'de şerhli bağımlı | yakalanmamalı | ✅ geçti |
| şerh yalnız **iddia metninde** | yakalanmalı | ✅ yakalandı (daraltmanın kendi testi) |

★★★ **İlk denediğim ölçüt yanlıştı:** *"Y < X ise şerh ara."* İddia numarası yazım sırasıdır, ama **X'in çürütüldüğü tur, X'in yazıldığı turdan çok sonra olabilir** — o zaman Y > X olan satır da habersiz kalmış olur. Sıra varsayımı tamamen atıldı. (§2'nin aynı dersi, ikinci kez: önce *hangi özelliği* garanti ettiğini sor.)

→ §10 iki canlı ihlal buldu · §12 ayrışma buldu · **§13 hiçbir şey bulmuyor.** Bu bir kusur değil **bulgudur**: §13 bir hata bulucu değil, **gerileme nöbetçisi.**

⛔ **Yan bulgu — §11'in kendi kaçamağı:** AI-START-HERE *"798"* yazıyordu, gerçek **803**, fark **tam 5** → ±5 toleransım yüzünden **sessizce geçti**. `kontrol.ps1` bir **tur sonu** denetimi; tur sonunda giriş noktası güncel olmalı → tolerans **0**'a indirildi, eskime anında yakalandı.

## §4b — ★ Tolerans kaldırılınca altındaki birim hatası çıktı (iddia 808)

Tolerans 0'a inince §11 **hemen** alarm verdi: *"'Aktif iddia 805' yazıyor, gerçek max 807."* Ama dosya **doğruydu** — denetim yanlıştı: §11 dosyadan **iddia SAYISINI** okuyup gerçek **MAX** ile karşılaştırıyordu. Defterde boşluk var (**806 iddia, max 808**), yani bu iki büyüklük **eşit olmak zorunda değil** — ve ±5 toleransı tam bu farkı yutuyordu.

→ §11 yeniden yazıldı: `'Aktif iddia N (max M)'` biçiminden **iki sayı birlikte** ayrıştırılır, **her biri kendi karşılığıyla** kıyaslanır; `(max M)` kaybolursa bu da SORUN verir (sessiz ayrıştırma başarısızlığına karşı).

★★★ **Ders: gürültüyü bastırmak için konan her tolerans, bir hata sınıfını da bastırır.** Ama tolerans kötü bir araç değil — T208'in grandfather eşiği aynı mekanizmayı **doğru** kullanıyor. Fark: grandfather **bilinen ve sayılmış** bir borcu (31 satır) erteler; §11'in toleransı **bilinmeyen** bir hatayı gizliyordu.
→ **Ertelenen borç sayılır ve adlandırılır; bastırılan gürültü sayılmaz.**

★ Bu, bu turda kendi aracımda bulduğum **dördüncü** kusur: §2 yanlış özellik · §3 sayfa numarası · §4 tolerans kaçamağı · §4b birim hatası.

## §5 — Yapılmayan

| Kalem | Durum |
|---|---|
| ② Commit mesajı üreticisi | **başlanmadı** — ①/③ daha yüksek değerliydi |
| VA-86 · VA-87 · VA-88 · VA-89 | açık |
| 31 eski kaynaksız D1/E1 | grandfather eşiği 751'de bekliyor |
| 3. ajandan ~20 denetlenmemiş iddia | açık |

## §6 — Bütünlük

806 iddia (max 808) · mükerrer yok · §1b 806=806 uzlaştı · §10 eşik üstü temiz · §11 tazelik yeşil · §12 üretim güncel · §13 şerhsiz bağımlı yok.
