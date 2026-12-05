# VA207 — Hipotalamik gliosis kaynakça çeşitlendi (3. tur); matris v143

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; gliosis cinsiyete özgü ve kısmen geri dönüşümlü.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:hipotalamik_gliosis` 13 kaynaklı **son** düğümdü. EPMC tek kayıt HTTPS GET ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **39302596** | Fare | HFHSD **3 gün / 24 hafta** + 8 hafta normal diyete dönüş; hipotalamik gliosis **cinsiyete özgü ve kısmen geri dönüşümlü** |
| **40120978** | Fare | Mikroglial **IRE1α ER stresi**, HFD 16 hafta; koşullu knockout metabolik bozukluğu düzenliyor |
| **41748769** | Fare | Merkezi irisin, hipotalamik **TLR4/MyD88** iltihabi sinyali ve glial reaktiviteyi azaltıyor |

Sonuç: farklı kaynak sayısı **13 → 16**; 4 kenar eklendi.

## 2. Geri dönüşümlülük

39302596, gliosis'in **kısmen geri dönüşümlü** olduğunu ve **cinsiyet farkı** gösterdiğini ortaya koyuyor. Bu, düğümün önceki kayıtlarındaki "erken olay, kalıcı olabilir" varsayımını sınırlıyor: etki sabit değil, bağlama (cinsiyet, diyet süresi, normal diyete dönüş) bağlı. `TEMPORAL_CONTEXT` kenarı eklendi.

Serinin "aynı fenomen farklı bağlamda farklı" teması bir kez daha: VA190 AMPK akut/kronik, VA193 GLP1R devreleri, VA197 CBF, şimdi gliosis cinsiyet/dönüşümlülük.

## 3. Dürüst kısıt

- Üç kaynak da fare; bu turda insan gliosis verisi yok.
- 41748769 irisin müdahalesi; §A.4 tedavi önerisi değil, mekanizma kanıtı.
- 40120978 genetik knockout; fruktoz değil genel HFD.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v143

| Ölçü | VA206 | VA207 |
|---|---|---|
| Kenar | 1112 | **1116** (+4) |
| Düğüm | 600 | **603** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 85342.6 > iştah 38874.5 > hipotalamus 31835.8 > leptin 24800.5 > POMC-AgRP 17125.1 > inflamasyon 14477.2.

## 5. AIKit iç-işleyiş bulgusu

40 uygulamanın ardından, tüm 13-kaynaklı düğümler temizlendi. Ama bu bir "tükendi" ilanı değil — VA181 ve VA185'teki hatalı tükenme iddialarından sonra hiçbir sonuç devralınmıyor; her tur denetim sıfırdan çalıştırılıyor.Kural şu: kural üretkenliğini yargılamak için önceki turun anlatısına değil, **o turun denetim çıktısına** bakılmalı. 14-kaynaklı düğümler hâlâ listede.

## 6. VA44 → VA207 zinciri

VA44–VA206 → **VA207: hipotalamik gliosis 13→16 kaynağa çıkarıldı (cinsiyet + kısmen geri dönüşümlülük, IRE1α ER stresi, irisin-TLR4); 1116 kenar/603 düğüm; matris v143**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va207_gliosis3_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
