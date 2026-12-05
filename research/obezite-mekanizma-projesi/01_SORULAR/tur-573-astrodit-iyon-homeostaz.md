# Tur 573 — Fruktoz → hipotalamik astrosit iyon/homeostaz: kanallar boş (İddia 2237–2241)

`#Kir4.1` `#Cx43` `#GLT1` `#astrozit` `#bosluk`

**Tarih:** 2026-11-22
**K13 ÖN-KAYIT:** [`scratch/k13-t573.md`](../scratch/k13-t573.md) — **arama ÖNCESİ yazıldı** (disiplin korundu).
**Kapsam:** Aktif hedef «hypothalamus, fructose, polyol pathway, leptin etc.» — T563'te AQP4 boşluğu kaydedilmişti; bu tur **Kir4.1/Cx43/Na⁺-K⁺-ATPaz/GLT1** iyon-homeostaz kanallarını denetledi.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2237–2241 (5) | 0 | 0 — **insan iştah/kilo köprüsü açık** | 0 (Ö1/Ö2 boşluk, Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Kir4.1/Cx43 | **Boşluk:** başlık 0 hit (1 sorgu 503, basit sözdizimiyle 11/125 hit ama derleme) | ✅ **Tuttu (boşluk)** |
| **Ö2** | Na⁺/K⁺-ATPaz/GLT1 | **Boşluk:** başlık 0 hit; geniş sorgular derleme/ilişkisiz | ✅ **Tuttu (boşluk)** |
| **Ö3** | İnsan kanıtı | **Doğru:** insan RKÇ yok | ✅ **Tuttu** |

## §2 — İki kanal da boş

- `fructose + hypothalamus + (Kir4.1 OR KCNJ10 OR connexin 43 OR GJA1 OR gap junction)` → ilk sorgu **HTTP 503**; basit sözdizimiyle `fructose AND hypothalamus AND Kir4.1` → 11 hit (**astrozit derlemeleri** 34572572/28805002/29351512, diyabetik kognopati 24474955) ve `connexin` → 125 hit (çoğunlukla derleme). **Doğrudan fruktoz→hipotalamik Kir4.1/Cx43 çalışması yok** (K12g: 503 veri yokluğu değil).
- `fructose + hypothalamus + (Na⁺/K⁺-ATPase OR sodium potassium ATPase OR GLT1 OR SLC1A2 OR glutamate transporter)` → **0 hit** (başarılı sorgu); `high fructose + (Kir4.1/connexin 43/GLT1) + brain/obesity/metabolic` → **0**; `BODY:hypothalamic Kir4.1` → **0**.
- ⚠ **Boşluk kayıtları**, olumsuz sonuç değil: ilgili sonlanımlar hiç ölçülmemiş (K12f). T563 AQP4 boşluğu ile aynı desen — hipotalamik astrosit iyon/homeostaz makinesi fruktozla test edilmemiş.

## §3 — Komşu kanıt

- **PMID 41360776 (2025):** astrosit **mitokondriyal Cx43**, **prelimbik kortekste** IDH3α'yı baskılayıp **glikolitik laktat üretimini** sürdürüyor; astrosit-özgü Cx43 delesyonu → laktat ↓, nöronal eksitabilite ↓, depresif davranış; kanal fonksiyonundan bağımsız (dominant-negatif Cx43 mutantı); mitokondriyal Cx43 restorasyonu davranışı düzeltti. ⚠ **Korteks/depresyon modeli**, fruktoz **değil**, hipotalamus **değil** → T570 laktat ekseniyle komşu ama aktarım yok (K12e); **birincil veri, D2/E2**.
- **PMID 39822067 (2025):** BBB glukoz metabolizması/insülin derlemesi; hipotalamus ve sirkumventriküler organların **fenestre kapillerlerle** kan bileşenlerine hızlı yanıt verdiği, hipotalamik BBB besin algısının sistemik metabolizmayı düzenlediği. ⚠ **Derleme = D3/E3**, birincil fruktoz kanıtı değil; T563 KBB boşluğu ile uyumlu çerçeve.

## §4 — Hüküm ve kalibrasyon

- **Ö1/Ö2 boşluk:** fruktoz→hipotalamik astrosit iyon/homeostaz (Kir4.1, Cx43, Na⁺/K⁺-ATPaz, GLT1) birincil çalışması yok — **T563 AQP4 boşluğu genişleyerek doğrulandı**.
- **Komşu:** Cx43→laktat→eksitabilite kortekste var (41360776) ama hipotalamusa/fruktoza aktarılmaz; BBB derlemesi D3/E3 (39822067).
- **İnsan köprüsü yok:** insan fruktoz+hipotalamik iyon homeostazı+iştah RKÇ'si çıkmadı (2241); CNS+leptin+iştah üçlüsü borcu (2106/2112/2118) değişmedi.
- K12e/K12f/K12g; 503 hataları 0-hit sanılmadı; derleme D3/E3'te kaldı; H03/Z4 korundu.
- Diğer borçlar değişmedi. §A.4: öneri YOK.

## §5 — Ders

Ön-kayıt Ö1/Ö2 «var olabilir» tahminleri boşluk olarak karşılandı → mekanizma iddiası üretilmedi. Astrosit literatürünün zenginliği (Cx43, laktat, BBB) ile **fruktoz+hipotalamus** kesişiminin yokluğu bir kez daha gösterdi: kompartman ve maruziyet özgüllüğü olmadan genel astrosit mekanizmaları bu ledger'a aktarılamaz. T563 AQP4, T572 mitokondri dinamiği ve bu turun iyon kanalları — üç ayrı boşluk, aynı disiplinle kaydedildi.
