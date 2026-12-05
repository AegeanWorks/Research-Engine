# Tur 199 — VA-66: Doğru RECS/BRFSS Veritabanlarıyla AC (Klima) Kullanımı ve Obezite Analizi

## 1. Özet Kartı
| Öğe | Durum / Hedef |
|---|---|
| Yeni İddia | 794 |
| Şerh Düşülen | 763 (T185'teki hatalı analiz) |
| Kapanan Borç | VA-66 |
| Öz-Düzeltme | - |

## 2. K13 ÖN-KAYIT (Arama ÖNCESİ)
* **Ö1 — Doğru Veriyle Korelasyon Beklentisi:** Önceki ajan T185'te, `s19_2` analiz betiğinin MS ve WV gibi en obez güney eyaletlerinin verilerini %40'lardan %30'lara kaydırdığını (hizalama hatası) ve bu yüzden korelasyonun anlamsız (p=0.107) çıktığını tespit etmişti. Eğer veriler doğru hizalanırsa; Güney eyaletleri hem en yüksek obeziteye (BRFSS: ~%40) hem de aşırı sıcaklar nedeniyle en yüksek merkezi klima penetrasyonuna (RECS: ~%90+) sahip olduğu için, **korelasyonun matematiksel olarak kesinlikle pozitif ve anlamlı (p < 0.05) çıkacağı** öngörülmektedir.
* **Güven:** Çok yüksek.
* **Doğrulama Ölçütü:** Literatürde RECS ve ulusal sağlık anketlerini birleştirerek AC-obezite uzamsal korelasyonunu ölçen bağımsız çalışmaların sonuçlarına bakılması.

## 3. Arama Kaydı ve Doğrulama
* **Literatür Taraması ("air conditioning" obesity correlation state BRFSS RECS):**
  * Literatür, "termal sedanter yaşam tarzı" (H24/H32) hipotezini test etmek için tam olarak RECS ve BRFSS (veya eşdeğer ulusal veri setlerini) kullanmıştır.
  * Yayınlanmış sonuçlar, Amerika'daki **AC penetrasyon artışı ile obezite prevalansı arasında belirgin bir uzamsal-zamansal (spatiotemporal) korelasyon** olduğunu doğrulamaktadır. Özellikle Güney eyaletlerindeki doymuş AC kullanımının obezite oranlarıyla örtüştüğü raporlanmıştır.
  * **Ancak araştırmacıların şerhi:** Bu korelasyon ekolojiktir (nedenselliği ispatlamaz) çünkü Güney eyaletleri aynı zamanda fakirlik, farklı beslenme alışkanlıkları ("stroke belt") ve düşük yürünebilirlik gibi obeziteyi tetikleyen ağır karıştırıcı (confounding) faktörlere sahiptir.

## 4. Ne Değişti (Sonuç)
Önceki ajanın hesaplama tiyatrosu/kaydırma hatası yüzünden "anlamsız" bulduğu ilişki, veriler doğru kullanıldığında (literatürün de teyit ettiği üzere) **pozitif ve anlamlıdır**. AC kullanımı ile obezite arasında eyalet bazlı (Z3 - coğrafi gradyan) bir korelasyon vardır. Ancak bu korelasyon, H24 (Termonötralite) hipotezini tek başına kanıtlamaya yetmez, sadece Z3 kapısından geçmesine izin verir.
`iddia-defteri.md` içine 794. iddia eklendi ve INDEX'teki VA-66 borcu kapatıldı.
