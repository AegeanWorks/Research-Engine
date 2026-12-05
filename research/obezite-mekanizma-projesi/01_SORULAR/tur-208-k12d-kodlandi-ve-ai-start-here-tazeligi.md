# TUR 208 — K12d koda taşındı, AI-START-HERE tazelendi, yapısal değişiklikler denetlendi

**Tarih:** 2026-10-11 · **Tetikleyici:** kullanıcı — *"Read ai start here and check structural changes. You can also do this [VA-85]"*
**Kanonik kayıt:** iddia **801-803**

---

## ÖZET KARTI

| | |
|---|---|
| Yeni iddia | **801-803** |
| Kapanan borç | **VA-85** (K12d kodlandı) |
| Yeni denetim | `kontrol.ps1` **§10** (K12d) · **§11** (AI-START-HERE tazeliği) |
| Onarılan | 780'in eksik PMID'leri (**benim ihlalim**) · 790'ın derecesi · AI-START-HERE'ın 8 eskimiş kalemi |
| Öz-düzeltme | **2** — kuralımı 4 kez ihlal etmişim (§1) · dedektörüm %50 yanlış pozitif verdi (§1) |

---

## §1 — VA-85: K12d metinden koda (iddia 801)

K12d T151'de yazıldı ve **üç ajan boyunca ihlal edildi** (751, 755, 798) — çünkü kural INDEX §A.1'de duruyordu ama **hiçbir araç onu denetlemiyordu.**

**Ölçüm:** defterde kalın derece belirteci taşıyan **137 satır** · kimliksiz D1/E1 → **eşik öncesi 31** (grandfather) + **eşik sonrası 2: 780, 790**.

★★★ **Ve 780 benim.** K12d'yi *yazan* satırın (751) hemen ardından gelen turlarda kuralımı **dört kez** ihlal etmişim. Bu, kuralın neden tutmadığını açıklıyor: **yazarı da uymuyordu.**

**Onarım:**
- **780** → doğrulanmış kimlikler: **SURMOUNT-4** = Aronne, *JAMA* 2024, **PMID 38078870** · **SURMOUNT-1** = Jastreboff, *NEJM* 2022, **PMID 35658024**. ★ `pmid.ps1` ile teyit edildi, **ezberden yazılmadı** — 36239655'in *"Reply"*, 37385275'in SURMOUNT-2 olduğu ayırt edildi.
- **790** (onların) → ⚠ **kimlik uydurulmadı**; derece **D1/E1 → D3/E3** düşürüldü (**VA-86**).

### ★★ Dedektör iki kez rafine edildi — bu turun asıl yöntem dersi

**①** İlk kaba sürüm 6 bulgunun **3'ünde yanlış pozitif** verdi (**%50**):
- **751**'in derecesi *"yöntem"*ti; içindeki *"D1/E1"* ihlali **tarif ediyordu**, derecelendirme değildi
- **765/767** **kendi hesabımızdı** (*"betik yeniden çalıştırılarak doğrulandı"*, *"CSV ile birebir doğrulandı"*)

→ **Üç kimlik sınıfı** tanımlandı: **literatür** (PMID/DOI/PMC/NCT) · **kendi hesabımız** (betik/CSV) · **yöntem satırı** (sentez/çıkarım/ölçüm). Yanlış pozitif **%50 → 0**.

**②** Sonra araç **kendi tamirimi** yakaladı: Kural 7 gereği aşılmış dereceler metinde **kalır** (`~~D1/E1~~ → D3/E3`) — üstü çizili alanlar temizlenmezse **her Kural-7 düzeltmesi sonsuza kadar alarm verir** → `~~...~~` ayıklaması eklendi.

→ ★★★ **Nöbetçiyi sahaya sürmeden önce test et.** Bu, iddia 797'nin (araç körlüğü) küçük ölçekli aynısı — ve ondan çıkarılmış ders.

★ **Grandfather tasarımı kasıtlı:** 278 eski satırın hepsine SORUN demek denetimi **kalıcı kırmızı** yapar ve kimse bakmaz. Eşik **751** (K12d'nin doğduğu yer); eski borç **uyarı**, kapandıkça eşik yükseltilir.

## §2 — AI-START-HERE: iyi fikir, anında eskimiş (iddia 802)

5-6. ajanlar T192'de istediğim giriş noktasını kurdular — 7,3 KB, okuma sırası, tuzaklar, araçlar, K13 formatı, §A.4, hata tipleri, worktree protokolü. ★ **Tasarım iyi.**

⛔ **Ama içerik eskimişti:**

| Diyordu | Gerçek |
|---|---|
| Son tur **T190** | **T207** |
| Aktif iddia **660** | **798** |
| Git `432b3ec` | 29 commit sonrası |
| T159-T183 → `01_SORULAR/` | `00_ARSIV/KARANTINA-tur-159-183/` (25 dosya) |
| BEE **3/4** desteksiz | **ilk üçün üçü de** (764) |
| H30/H36 **çürüdü** | H36'nın **yalnız Z1'i**; Z3-Z7 ayakta (769/771) |
| Sonraki: VA-62/63 | ikisi de **kapanmıştı** |

→ ★★★ **T192'nin dersinin üçüncü katmanı:**
**kalıcılık** = dosya sistemi özelliği (T189: git) · **bulunabilirlik** = giriş noktası özelliği (T192: 11/11) · **güncellik = OTOMASYON özelliği** — ve üçüncüsü eksikti.

**Yapılan:** 8 kalem düzeltildi + chunk uyarısı eklendi · `kontrol.ps1` **§11** eklendi: *"Son tur"* ve *"Aktif iddia"* değerlerini **gerçek ölçümle** karşılaştırır, geride kalmışsa SORUN verir. Canlı test: üç eskimeyi de **anında yakaladı**.

## §3 — Yapısal değişiklik envanteri (iddia 803)

**✅ İYİ (5):** `AI-START-HERE.md` · `KARANTINA-tur-159-183/` (✅ bağlantı kırmadı, 25/25 tamamlandı) · `00_ARSIV/TUZAK/` · `tur-denetim-katalogu.csv` · tablo linter + `.pre-commit-config.yaml`

**⛔ RİSKLİ (3) — hepsi aynı desen:**

| # | Ne | Risk |
|---|---|---|
| ① | **Chunk mimarisi** | iki canlı defter kaynağı → **600-608 düştü** (797); nöbetçi türetilmiş kaynağa bağlıydı → §1b ile kapatıldı; **ideal: chunk'ları üretilen dosya yapmak** (açık) |
| ② | **`.agents/` + `.claude/` ikiliği** | `kontrol.ps1` §9 *".agents = SoT"* diyor, `AI-START-HERE` **`.claude/`** gösteriyor; şu an diff temiz ama iki kopya = aynı risk (**VA-88**) |
| ③ | **`git worktree` protokolü** | *"PR açılır"* diyor; depo **tek sahipli private** → kendi PR'ını incelemek, dal koruması yok (**VA-89**) |

→ ★★★ **Örüntü: yapısal içgüdüleri DOĞRU, ama her seferinde ikinci bir kaynak yaratıp senkron mekanizmasını kurmuyorlar.** K-T1 *"tek ev"* tam bunu yasaklıyor ve **üç ayrı yerde** aynı biçimde aşıldı.
★ T208'de üçünün de **denetimi koda** taşındı (§1b, §9, §11) — desen artık **sessizce** tekrarlayamaz.

## §4 — Açık borçlar

| Kod | İçerik |
|---|---|
| **VA-86** | 790'ın vagal/habitüasyon kaynakları (derece D3/E3'te bekliyor) |
| **VA-87** | AI-START-HERE'ın tuzak tablosu + araç listesi hâlâ elle; şablon üretimi gerekir |
| **VA-88** | `.agents` / `.claude` tekilleştirmesi |
| **VA-89** | Worktree/PR protokolü tek-kişilik projede gerekli mi? |
| **VA-84** | `claim-index.md` (16 eksik) ve `iddia-defteri-index.md` ("97" ≠ 285) güncellenmeli |
| — | **31 eski borç** (kaynaksız D1/E1, <751) · 3. ajandan ~20 denetlenmemiş iddia |
