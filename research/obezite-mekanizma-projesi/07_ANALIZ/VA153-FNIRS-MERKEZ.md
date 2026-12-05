# VA153 — Depo geri yüklendikten sonra: fNIRS merkezi; matris v89

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; önceki turdaki doğrulamalar korundu.

## 1. Geri yükleme notu

Önceki turda ortam değişti ve proje deposu `Temp\opencode\removed-from-host-20261123` altına taşınmıştı. Depo **commit `0976c2a` (VA152) üzerinden, temiz çalışma ağacıyla** orijinal yoluna geri yüklendi; 2.987 dosya, `.git` geçmişi, ledger ve tüm VA çıktıları sağlam. Kapılar yeniden çalıştırıldı: `uret TAMAM`, `cokus TEMIZ`, pytest `9 passed + 258 subtests` (bilinen mtime artefaktı). Bu tur, kaybedilen VA153 işinin doğrulanmış girdilerinden yeniden üretildi.

## 2. Hedef ve bulgular

Zayıf-merkez kuralı üçüncü kez uygulandı: `mek:fNIRS` (derece 9, sıfır `FULLTEXT_VERIFIED`). Dört kayıt EPMC core abstract ile doğrulandı:

| PMID | Tür | Bulgular |
|---|---|---|
| **40770924** | **İNSAN** (BED 32 / OW 21 / NW) | fNIRS ile yemek-iliskili inhibisyon; sağ DLPFC/IFG ve OFC aktivasyon farkları |
| **42197905** | **İNSAN** | Giyilebilir fNIRS, öz-yönelimli/öte-yönelimli tüketim kararları; mPFC–sol PFC bağlantısı |
| 41938020 | İNSAN | fNIRS yaklaşma eğilimi (sigara ipucu); yaklaşma-kaçınma yöntemi için emsal |
| 42018158 | İNSAN | Ağır obezitede prefrontal oksijenasyon — **özet boş, yalnızca künye** |

5 yeni kenar eklendi. 42018158'in özeti boş olduğu için içeriği doğrulanmadı; yalnızca fNIRS düğümüne bağlandı.

## 3. Graf ve matris v89

| Ölçü | VA152 | VA153 |
|---|---|---|
| Kenar | 825 | **830** (+5) |
| Düğüm | 419 | **423** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 40157.5 > iştah 18357.9 > hipotalamus 16646.6 > leptin 16273.8 > POMC-AgRP 11572.8 > iddia2263 7326.8.

## 4. Dürüst kısıt

- 42018158 künye düzeyinde; içerik doğrulanmadı.
- Yeni kayıtların hiçbirinde fruktoz kolu yok; fNIRS literatürü glukoz/tatlılık/sigara üzerinden.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Deponun geçici olarak erişilemez hale gelmesi, projenin kendi doğrulama zincirinin bir parçasıydı: geri yükleme yalnızca dosyaların varlığıyla değil, **commit kimliği + kapı sonuçları + determinizm** ile kanıtlandı. Yani "geri yüklendi" iddiası da tıpkı bilimsel bir kenar gibi doğrulanabilir olmalı.

## 6. Depo → VA153 zinciri

VA44–VA152 → **geri yükleme (0976c2a) → VA153: fNIRS merkezi 5 kenarla desteklendi; 830 kenar/423 düğüm; matris v89**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va153_fnirs_merkez.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
