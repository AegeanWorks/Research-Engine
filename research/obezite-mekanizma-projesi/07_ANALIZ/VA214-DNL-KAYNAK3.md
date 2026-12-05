# VA214 — DNL kaynakça çeşitlendi (3. tur); matris v150

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; DNL artık kardiyak ve kıkırdak dokularda da ölçülüyor.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:DNL` 14 kaynaklı en düşük gruptaydı. EPMC tek kayıt HTTPS GET ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **42701407** | **İnsan ACM + fare** | **FASN** aracılı DNL, seramit birikimi ve kardiyomiyosit apoptozu; izotop izleme |
| **42830664** | Fare | **D₂O stabil izotop** ile kıkırdakta DNL ölçümü, ACC1 knockout; serumdan farklı kinetik |
| **42985147** | Derleme | MASLD patogenezinde DNL, genetik/epigenetik faktörler |

Sonuç: farklı kaynak sayısı **14 → 17**; 4 kenar eklendi.

## 2. Yöntemin yayılımı

42701407 ve 42830664, DNL ölçümünün karaciğer dışına taşındığını gösteriyor: kardiyomiyositler ve kıkırdak. 42830664'teki D₂O izotop yöntemi, VA194'teki insan izotop DNL çalışmasının (41529695) yöntemsel kardeşi — aynı ölçüm yaklaşımı farklı dokularda. `TEMPORAL_CONTEXT` kenarı izotop kinetiğinden geliyor.

Bu, düğümün kapsamının genişlediği ama merkezî fruktoz iddiasına bağlantının **dolaylılaştığı** anlamına geliyor; kapsam notu kaydedildi.

## 3. Dürüst kısıt

- 42701407 orlistat (FASN inhibitörü) içeriyor; §A.4 tedavi önerisi değil, mekanizma kanıtı.
- 42830664 hayvan; 42985147 derleme.
- Hiçbirinde fruktoz yüklemesi yok.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v150

| Ölçü | VA213 | VA214 |
|---|---|---|
| Kenar | 1138 | **1142** (+4) |
| Düğüm | 621 | **624** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 90439.9 > iştah 41411.5 > hipotalamus 35183.3 > leptin 25976.5 > POMC-AgRP 17762.0 > inflamasyon 15052.6.

## 5. AIKit iç-işleyiş bulgusu

47 uygulamanın ardından rule 7'nin uzun vadeli davranışı netleşti: kaynaklar bir düğümü **merkezî iddiadan uzaklaştırarak** da zenginleştirebiliyor. DNL artık karaciğer, kas, kalp ve kıkırdak ölçümlerini kapsıyor — bu daha eksiksiz bir düğüm ama fruktoz-DNL ilişkisini doğrudan desteklemiyor. Graf bunu kapsam notuyla saklıyor; rapor "17 kaynak" demek yerine **hangi dokularda ölçüldüğünü** söylemeli.

## 6. VA44 → VA214 zinciri

VA44–VA213 → **VA214: DNL 14→17 kaynağa çıkarıldı (kardiyak FASN lipotoksisitesi, kıkırdak D₂O izotop yöntemi, MASLD derlemesi; dolaylı bağlantı notu); 1142 kenar/624 düğüm; matris v150**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va214_dnl_kaynak3.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
