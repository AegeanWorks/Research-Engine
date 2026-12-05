# VA-17e · TRİPTOFAN-NİASİN EŞDEĞERİ: TOPLAM MARUZİYET — ANALİZ RAPORU

**Tarih:** 2026-09-25 · **Kanıt kodu:** D3/E2 (kesitsel/seküler tahmin, **dolaylı vekil ölçüm** — bkz. §1)
**Veri:** NHANES diyet 1. gün 2003–2023 · **n=40 968** (birincil pencere), 20–74 yaş
**Betik:** [va17e_triptofan.py](betik/va17e_triptofan.py) · **Test ettiği:** [H34](../03_HIPOTEZLER/aday-mekanizma-envanteri.md) Z1 (VA-17b'nin §7 sınırlama 4'ünün kapatılması)

---

## 1. SORU VE ÖNCE BULUNAN VERİ AÇIĞI

[VA17-RAPOR §8](VA17-RAPOR.md) VA-17e'yi şöyle tanımlamıştı: *"Triptofan alımı (DR1TTRP) ekleyip niasin eşdeğeri toplam maruziyeti hesapla."* Kod yazılmadan önce CDC'nin resmi NHANES kodbook'u (`DR1TOT_J.htm`) doğrudan incelendi: **NHANES Toplam Besin Öğesi dosyaları amino asit düzeyinde veri taşımıyor — `DR1TTRP` diye bir değişken yok.** Bu, projenin kendi VA-17e tasarımının **orijinal haliyle NHANES ile yapılamayacağı** anlamına gelir; bu başlı başına bir bulgu ve `veri-aciklari.md` mantığıyla kayıtlıdır.

**Dolaylı çözüm:** Toplam protein alımı (`DR1TPROT`, VA-18/H04'te zaten kullanılan bir değişken) ölçülüyor. Karışık bir diyette triptofan, proteinin kütlece **~%0.7–1.4'ü** arasındadır (literatürde tek bir kesin sayı yok — düşük/orta/yüksek üç oranla duyarlılık analizi yapıldı). IOM/FNB standardı: **60 mg triptofan = 1 mg niasin eşdeğeri (NE)**. Bu, VA-17e'yi doğrudan ölçümden **vekil tahmine** indirger — kanıt kodu bu yüzden D3/**E2**, VA-17b'nin D3/E1'inden bir derece daha zayıf.

## 2. BULGU — preformed-niasin eğilimi, triptofan eklenince anlamlılığını kaybediyor

| Ölçüt | Eğilim (%/10yıl) | %95 GA | p |
|---|---|---|---|
| **Yalnız preformed niasin (VA-17b tekrarı)** | **+1.57** | [+0.00, +3.16] | **0.0499** (sınırda anlamlı) |
| Toplam NE, düşük oran (0.007) | +1.10 | [−0.23, +2.45] | 0.106 |
| Toplam NE, orta oran (0.010) | +0.96 | [−0.32, +2.25] | 0.141 |
| Toplam NE, yüksek oran (0.014) | +0.80 | [−0.42, +2.04] | 0.199 |

**Triptofan-vekil NE'nin toplam içindeki payı büyük:** ortalama preformed niasin 26.06 mg/gün, triptofan-vekil NE (orta oran) 13.96 mg NE/gün — **toplam niasin-eşdeğeri maruziyetinin ~%34.9'u** triptofandan geliyor. Bu ihmal edilebilir bir düzeltme değil.

**Önceden yazılan yorum kuralına göre (§ birincil sonlanım):** üç oranın **hiçbirinde** eğilim yönü tersine dönmedi (hepsi hâlâ pozitif nokta tahmini), ama **üçünde de** %95 GA sıfırı kapsıyor ve p>0.10 — VA-17b'nin zaten sınırda olan (p=0.0499) anlamlılığı **kayboluyor**.

## 3. H34'E ETKİSİ

VA-17b'nin Z1 hanesi "**+ (koşullu)**" idi — modern pencerede niasin yoğunluğunun düşmediği, hafifçe arttığı bulgusuna dayanıyordu. Bu rapor şunu gösteriyor: **preformed niasin ölçütü, toplam niasin-eşdeğeri maruziyetin yalnızca ~%65'ini temsil ediyordu**, ve triptofan payı eklenince zaten zayıf olan istatistiksel anlamlılık kayboluyor.

**Bu Z1'i negatife çevirmiyor** (nokta tahmini üç oranda da pozitif kalıyor — maruziyet hâlâ "düşmüyor" görünüyor) ama **"+" iddiasını daha da zayıflatıyor**: VA-17b zaten "GA'nın alt sınırı tam sıfırda, p tam eşikte" diye dürüst bir çekince koymuştu; bu rapor o çekinceyi **doğruluyor ve büyütüyor**. Toplam maruziyet ölçüldüğünde sinyal **istatistiksel gürültüden ayırt edilemiyor**.

| Kapı | VA-17b sonrası | VA-17e sonrası | Gerekçe |
|---|---|---|---|
| **Z1** zamanlama | + (koşullu) | **± (zayıfladı)** | Toplam NE (triptofan dahil) eğiliminin anlamlılığı üç duyarlılık oranının hepsinde kayboluyor (p=0.11–0.20); yön hâlâ pozitif ama artık gürültüden ayrılamıyor |

## 4. SINIRLAMALAR

1. **Vekil ölçüm, doğrudan değil (D3/E2).** Triptofan/protein oranı popülasyon genelinde **sabit bir sayı değildir** — hayvansal/bitkisel protein karışımına göre değişir. Diyet kompozisyonu zaman içinde değiştiyse (örn. bitkisel proteine kayış), sabit oran varsayımı sistematik hata üretebilir — bu **test edilmedi**.
2. 60:1 dönüşüm oranı (IOM/FNB) popülasyon ortalaması için bir denge sabitidir; bireysel varyasyonu (genetik, B6/riboflavin durumu gibi kofaktör yeterliliği dönüşüm verimini etkiler) yakalamaz.
3. VA-17b ile aynı yöntem kırılması geçerli: 1999–2002 AMPM öncesi, havuzlanmadı; birincil pencere 2003–2023.
4. Kesitsel; nedensellik yok.
5. Bu, "doğru cevap protein üzerinden hesaplanabilir mi" sorusuna **evet, ama yalnızca kaba bir aralıkla** cevap veriyor — gerçek DR1TTRP verisi hiçbir zaman var olmayacağı için (§1) bu belirsizlik **kalıcıdır**, daha fazla veri toplamakla azalmaz.

## 5. ÜRETİLEN

`cikti/va17e_triptofan_ne.csv` — üç duyarlılık oranı için seküler eğilim, GA, p

## 6. AÇILAN/KAPANAN İŞLER

- **VA-17e ✅ KAPANDI** — sonuç: preformed-niasin trendının anlamlılığı triptofan eklenince kayboluyor; Z1 "+ (koşullu)"dan "± (zayıfladı)"ya indi.
- Orijinal DR1TTRP tasarımı **kalıcı olarak kapanamaz** (veri yapısal olarak yok) — `veri-aciklari.md`'ye not düşüldü.
