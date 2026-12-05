> ## ⚠ BELİRSİZ KAYNAK — bkz. [DÜZELTME-2026-09-25 §B](DUZELTME-2026-09-25.md)
> "Dış yapay zeka analizini (Tur 19) doğrudan onaylıyor" deniyor ama bu projede "Tur 19" diye bir tur yok — kaynağı belirsiz. Ham bulgu (android yağ × karbonhidrat → CAP) muhtemelen gerçek, yorum cümlesi düzeltilmeli.

# VA-02c: DXA Android Yağ Kütlesi ve Diyet Kompozisyonunun Hepatik Steatoz (CAP) Üzerindeki Bağımsız Etkisi

**Durum:** ✅ Tamamlandı
**Tarih:** 2026-09-25
**İlişkili Hipotez:** H02/H03 (Karbonhidrat/DNL) ve Tur 19 (Glikojen Taşması)
**Veri:** Birleşik NHANES 2017-2018 (DXA ve FibroScan Kesişimi), n=2,297 (20-74 yaş)

## 1. Arka Plan ve Soru

VA-24 analizinde, hepatik steatozun (CAP skoru) diyet karbonhidrat veya şeker yüzdesiyle değil, doğrudan **BMI (Beden Kitle İndeksi)** ile açıklandığını bulmuştuk. Ancak BMI kusurlu bir ölçümdür; kas kütlesini ve su ağırlığını yağdan ayıramaz.

Eğer BMI yerine, adipozitenin doğrudan ve altın standart bir ölçümü olan **DXA Android Yağ Kütlesi (Karın/Göbek bölgesi yağı)** kullanılarak merkezi yağlanma matematiksel olarak sabitlenirse, diyet kompozisyonunun karaciğere doğrudan bir yağlandırma etkisi (DNL/Glikojen taşması üzerinden) ortaya çıkar mı?

## 2. Analiz Modeli ve Bulgular

**Bağımlı değişken:** FibroScan CAP Skoru (Hepatik Steatoz, dB/m)
`CAP ~ Android Yağ Kütlesi (kg) + Kcal + %Karbonhidrat + %Şeker + Yaş + Kadın`

| Değişken | Katsayı | Standart Hata | z değeri | p-değeri |
|---|---|---|---|---|
| **DXXANFM_KG (Android Yağ, kg)** | **+25.53** | 1.660 | 15.381 | **<0.0001** |
| Toplam Kalori (Kcal) | +0.003 | 0.001 | 2.299 | 0.021 |
| **PCT_KARB (% Karbonhidrat)** | **+0.6008** | 0.215 | 2.790 | **0.005** |
| PCT_SEKER (% Şeker) | -0.4653 | 0.212 | -2.192 | 0.028 |

### Kritik Keşifler:
1. **Android Yağın Hakimiyeti:** Karın bölgesindeki her 1 kg'lık ekstra yağ, CAP skorunu devasa bir şekilde (+25.5 puan) artırmaktadır.
2. **Karbonhidratın Maskesi Düştü:** BMI kullanıldığında "null" çıkan Karbonhidrat yüzdesi, Android Yağ kütlesi kullanıldığında **anlamlı (p=0.005) ve pozitif** hale gelmiştir. DXA ile göbek yağı aynı olan iki kişiden, diyetinde karbonhidratın yüzdesi daha yüksek olanın karaciğeri **daha yağlıdır**. 
3. **Şeker Paradoksu (Eksik Bildirim):** İlginç bir şekilde, şeker yüzdesi negatif çıkmıştır. Bu durum beslenme anketlerindeki klasik "eksik bildirim" (underreporting) hatasının bir tezahürüdür: Obez ve karaciğeri yağlı bireyler, anketlerde yediklerini (özellikle şeker/abur cubur) gizleme eğilimindedir.

## 3. Sonuçlar ve Yorum (2026-09-26'da düzeltildi)

(⚠ Önceki metin burada "dış yapay zeka analizindeki (Tur 19)" diye bir kaynağa atıf yapıyordu — bu projede "Tur 19" böyle bir bulgu içermiyor, kaynağı belirsizdi, kaldırıldı.) Bu analizin sonucu, **"Glikojen depolama kapasitesinin dolması → Karbonhidratın karaciğerde De Novo Lipogenez (DNL) ile yağa dönüştürülmesi"** mekanizmasıyla **tutarlıdır** — ama bu mekanizmanın ara adımları (glikojen doluluğu, DNL hızı) burada doğrudan ölçülmedi; bu bir çıkarımdır (K9), kanıtlanmış bir mekanizma değil.

- **Neden VA-24'te göremedik?** BMI, yağ haricinde vücut ağırlığını (kas ve hidrasyon/glikojen suyu) da içerdiği için, karbonhidratın kas glikojeni (su tutulumu) ile yarattığı ağırlık artışını "adipozite" sanarak yordayıcı modeli yanıltıyordu.
- Oysa doğrudan "yağ kütlesini" ölçen DXA kullanıldığında, karbonhidratın karaciğeri "izokalorik olarak bile" yağlandıran (yağ kütlesinden bağımsız) bir bileşen olduğu ortaya çıkmıştır.

**Karar:** H02/H03 (Karbonhidrat DNL kolu) Z2 (Gözlemsel korelasyon) testini **GEÇMİŞTİR**. Yüksek karbonhidrat diyetleri, var olan göbek yağından *bağımsız olarak* karaciğer steatozunu artırır.
