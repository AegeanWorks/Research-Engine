---
name: tur
description: Obezite projesinde bir araştırma veya denetim turu yürütme sırası. Kullanıcı yeni bir tur açtığında, bir harici ajanın işini denetlerken, bir iddiayı doğrularken veya bir veri açığını (VA-xx) kapatırken kullanılır. İşleyiş sırasını, K13 kart formatını, defter satırı formatını ve araçları verir.
---

# Tur yürütme sırası

> **⚠️ TÜM YAPAY ZEKA AJANLARININ DİKKATİNE (DRY KURALI):** 
> Skill/Yetenek dosyalarının "Source of Truth" (Gerçeğin Tek Kaynağı) **SADECE `.agents/` dizinidir.**
> Eğer bu dosyayı `.claude` veya `.cursor` gibi başka bir klasörde okuyorsanız, **BURADA DEĞİŞİKLİK YAPMAYIN!** 
> Yapacağınız her değişiklik `08_ARACLAR/sync_skills.ps1` tarafından EZİLECEKTİR. 
> Kuralları güncellemek istiyorsanız yalnız ve yalnız `.agents/skills/` içindeki orijinal dosyayı düzenleyin ve ardından `08_ARACLAR/kontrol.ps1` (veya `sync_skills.ps1`) çalıştırarak senkronize edin.

Bu skill **işleyiş sırasıdır**, kural dökümü değil. Kuralların kanonik evi
[INDEX.md](../../../INDEX.md) §A'dır — buraya kopyalanmaz (K-T7 "tek yazım").

## 0. Önce araçlar — elle yazma

| İş | Araç | Eskiden |
|---|---|---|
| Tur sonu bütünlük | `.\08_ARACLAR\kontrol.ps1 -Yeni 780,781` | ~25 satır elle PowerShell, her tur |
| Kaynak kimliği + **geri çekilme** | `.\08_ARACLAR\pmid.ps1 22959954,21663641` | elle Europe PMC URL kurma |
| Defterde tüm PMID'leri tara | `.\08_ARACLAR\pmid.ps1 -Defter` | — |
| Başlıktan PMID bul | `.\08_ARACLAR\pmid.ps1 -Baslik "..."` | — |

⚠ **Execution policy:** yeni bir PowerShell sürecinden çağırırken `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` kullan — yoksa *"running scripts is disabled"* hatası alırsın (T193).

⚠ **Uzak yedek:** tur sonunda **`git push`** de yap. Depo: `Aegean-E/obezite-mekanizma-projesi`, **PRIVATE** ve öyle kalmalı — içinde **22 kişisel sağlık dosyası** (G00-G20 + klinik rehber) var ve commit metadata'sında gerçek ad/e-posta gömülü (iddia 785).

⚠ PowerShell 5.1 BOM'suz `.ps1` dosyalarını ANSI okur ve Türkçe karakterleri bozar.
Yeni betik yazarsan **UTF-8 BOM** ile kaydet.

## 1. Sıra

1. **INDEX.md'yi tam oku** (tek zorunlu tam okuma — K0). DURUM bloğu canlı durumu verir.
2. **Hedefi seç.** Açık borçlar DURUM'un sonunda. Denetimse: hangi dosyalar ne zaman değişti
   (`Get-ChildItem -Recurse | Where LastWriteTime -gt ...`) — ajan oturumunu zaman damgasıyla sınırla.
2.5. **★ ARŞİV TARAMASI YAP (Tarihsel Amneziyi Önle):** Token/bağlam tüketimini engellemek için **koca klasörleri değil**, projenin fihristi olan `02_LITERATUR/iddia-defteri.md` dosyasını `grep_search` ile tara (ör: `grep_search "insülin"`). Konu eskiden tartışılmışsa defter sana 1-2 cümlelik özetini ve `tur-xx.md` linkini verir; detaylı akıl yürütme için sadece o spesifik tur dosyasını `view_file` ile aç ve oku.
3. **★ K13: ARAMADAN ÖNCE tahminleri yaz.** Scratchpad'e, dosya olarak. Formatı §2'de.
   Bu atlanırsa tur geçersizdir — kalibrasyon kaydı §6'nın girdisi.
4. **Ara ve doğrula.** Birincil kaynak (K12): özeti oku, **başlığı değil**.
   → Bu projede bir kez başlığa bakıp yanlış suçlama yaptım; özet doğruyu söylüyordu.
5. **K5: ayrı bir aleyhte arama yap.** Lehte bulgunun yanında değil, kendi başına.
6. **Deftere yaz** (K-T6: tur dosyası defter satırının yerine geçmez). Format §3'te.
7. **Etkilenen eski satırlara şerh düş** (Kural 7: silme yok, üstü çizili + şerh).
8. **Tur dosyası yaz** — ama §4'teki daraltılmış biçimde.
9. **DURUM'a BİR satır** ekle (tablo satırı). Anlatı yazma.
10. **`kontrol.ps1`** çalıştır, sonra **commit et**.

## 2. K13 kart formatı

```markdown
# K13 ÖN-KAYIT — <hedef> (arama ÖNCESİ)
## Ö1 — <tahmin> · güven: yüksek/orta/düşük · doğrulama ölçütü: <ne görürsem doğru/yanlış>
## Ö2 — ...
## En çok yanlış çıkmasını beklediğim: <...>
## Taban-oran tahmini: <bu ajan/kaynak için beklenen hata oranı>
```

⛔ **Dejenere kart uyarısı:** her öngörüsü *"kontrol edemedim"* ile kapanan kart hiçbir
kalibrasyon ölçmez — protokolün biçimi olur, işlevi olmaz. Bir harici ajan tam bunu yaptı.
⛔ **Ters kart uyarısı:** öngörü bölümüne *cevabı* yazmak kartı geçersiz kılar. Başka bir ajan bunu yaptı.

## 3. Defter satırı formatı

```
| **<no>** | **<BAŞLIK — bulgunun kendisi, hükümle birlikte>** <gövde: sayılar, birebir alıntılar,
kaynak künyesi> | <katman L1-L5 / protokol> | **<D/E>** — <kanıt tipi> | <K6: necessary /
contributory / falsified> | <⚠ aleyhte veri — AYRI ARAMAYLA BULUNMUŞ> | **<durum>** |
<[PMID](...) · bağlı iddialar · [T<no> §x](../01_SORULAR/tur-<no>-....md)> |
```

**Asla boş bırakılmayacak sütun:** aleyhte veri. Boşsa K5 yapılmamıştır.

## 4. Tur dosyası — K-T7 daraltılmış biçim

★ **Bulguyu yeniden anlatma.** Defter satırı zaten taşıyor. Tur dosyası şunları taşır:

1. **ETİKETLER (Tags):** Dosyanın en başında yapay zekanın taramasını kolaylaştıracak konu etiketleri (ör: `#adipozite`, `#TGR5`).
2. **ÖZET KARTI** (tablo: yeni iddia / şerh düşülen / kapanan borç / öz-düzeltme sayısı)
2. **K13 kartının sonucu** — hangi öngörü tuttu, hangisi tutmadı (bu AKIL, kısılmaz)
3. **Arama kaydı** — ne arandı, nerede, ne bulundu/bulunmadı
4. **Ne değişti** — hangi iddia, hangi dosya, hangi hüküm geri alındı
5. **Açılan borçlar** (VA-xx tablosu)
6. **Kendi hatalarım** (varsa — bu da AKIL)

⛔ Yazma: bulgunun 3 paragraflık anlatımı, defter satırının kopyası, INDEX'e de yazdığın özet.

## 5. Kısılmayacaklar — AKIL kapalı listesi

① K13 ön-kaydı ② K5 ayrı aleyhte arama ③ aleyhte veri sütunu ④ çelişki kaydı (**iki yan birlikte**)
⑤ §6 hata/kalibrasyon günlüğü ⑥ Kural 7 üstü çizili metin ⑦ **sözcüğün kendisi kanıt olduğunda**
birebir alıntı.

Geri kalan her şey **NAKİL**'dir ve serbestçe kısılır. Tekrar saf NAKİL'dir.

## 6. §A.4 — bu sınır tartışılmaz

> *"proje mekanizma üretir ve müdahaleleri kanıt kalitesine göre **değerlendirir**;
> **ajan seçmez, doz önermez, protokol kurmaz.**"*

Üç yasak: **protokol** (fazlı/haftalı plan, takip parametresi) · **doz** (mg, g/kg, g/gün, kademe) ·
**ajan seçimi** (isimle öneri, "şunu kullan"). Bu projede bir dosya üçünü de ihlal etmiş hâlde bulundu.
İhlal bulursan: **silme** (Kural 7), **bant ekle** ve **deftere yaz**.

## 7. Harici ajan denetimi — bilinen hata tipleri

Bu projede dört harici ajan denetlendi. Önce **bunları** ara:

**Kaynak:** komşu-PMID üretimi (7 vaka) · var olmayan DOI · ezber-bulgu (arama tamamlanmadan
bulgu tablosu) · **geri çekilmiş kaynak** · ön-baskıyı yayın gibi kullanma
**Çıkarım:** kanıt aktarımı (A ilacının verisiyle B'yi derecelendirme) · işaret tersinmesi ·
molekül/hücre-tipi/model ikamesi · **premis kilitlenmesi** (türetilmiş niteliği arama anahtarı
sanıp nesnenin yokluğuna hükmetme)
**Derece:** kaynaksız D1/E1 · sentezi D1/E2 derecelendirme · *"çözüldü"/"kanıtlı"* şişmesi
**Hesap:** hesaplama tiyatrosu (manşet sonuç `print()` dizgesi, hesapla bağlantısız) ·
sahte boyutluluk (N satır ama 2 bağımsız regresyon) · gömülü bozuk girdi
**Yapı:** kayıt dışı çalışma (deftere yazmama) · tur numarası çakışması · kapsam kayması

★★★ **Ve en önemli desen:** dört turda da kusur **çalışma katmanında değil, ÖZET katmanındaydı.**
Betikler, makaleler ve envanter kendi sınırlarını dürüstçe yazmış; **rapor onları silmiş.**
→ Bir özet hükmünü denetlerken **altındaki kayda bak**, özetin kendisine değil.

## 8. Denetçinin kendi sicili

Bu oturumda **4 yanlış alarm** verdim ve **3 kalibrasyon kaçığı** yaptım. Denetim yaparken:
kendi yanlış-pozitif oranını da kaydet (§6). Bir şüphe boşa çıktıysa **onu da yaz** — aksi hâlde
denetçinin güvenilirliği ölçülemez.
