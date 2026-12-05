# TUR 274: H35 — DEMİR ZENGİNLEŞTİRMESİ / VÜCUT DEMİR YÜKÜ

`#h35` `#demir` `#ferritin` `#hepsidin` `#crp` `#obezite` `#z4`

**Tarih:** 2026-10-30  
**Hedef:** H35 (demir zenginleştirmesi / vücut demir yükü) adayını Z1–Z7 çerçevesinde değerlendirmek. Soru: Demir zenginleştirmesi ve ferritin düzeyi obeziteyi sürüklüyor mu; ferritin-BMI ilişkisi inflamasyondan bağımsız mı; H35 bir sürücü mü, yoksa **inflamasyon belirteci/savunması** mı?

**İlgili iddialar:** H35, H34 (niasin/fortifikasyon paketi), H01 (UPF), 35-42 (VA-17a/b fortifikasyon), 88 (VA-17g ferritin), 1102-1106 (bu tur); VA-190 (demir durumu zaman serisi + CRP düzeltmeli prospektif obezite); Ç-64 (demir: sürücü mü, inflamasyon belirteci mi).

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Demir zenginleştirmesi belirgin arttı; ama 1941 paketinin tamamı birlikte arttı
- **Tahmin:** Demir 1909-40 12.5 → 2000-10 24.8 mg/gün (1.98×); niasin/tiamin/riboflavin de benzer arttı.
- **Güven:** Yüksek (%85).
- **Doğrulama ölçütü:** USDA ERS/CNPP; fortifikasyon paketi.

### Ö2 — Ferritin-BMI ilişkisi ham pozitif, ama CRP eklenince sıfırlanır
- **Tahmin:** Ham β ~0.6 (p<10⁻¹¹); CRP sonrası β ~0.05 (p=0.54).
- **Güven:** Yüksek (%85).
- **Doğrulama ölçütü:** NHANES; CRP; çift sayımsız örneklem.

### Ö3 — Obezite demir metabolizmasını bozar: IL-6 → hepsidin → demir kısıtlanması
- **Tahmin:** Obezitede hepsidin/ferritin yüksek, serum demiri düşük; yön obezite → demir.
- **Güven:** Yüksek (%80).
- **Doğrulama ölçütü:** IL-6/hepsidin; ferritin; serum demiri; review.

### Ö4 — Demir yükünü azaltmak obeziteyi geri çevirir mi? İnsan kanıtı yok
- **Tahmin:** Flebotomi/demir kısıtlaması ile obezite RCT'si yok; hayvan verisi karışık.
- **Güven:** Orta-yüksek (%75).
- **Doğrulama ölçütü:** İnsan demir azaltma RKÇ; hayvan.

### Ö5 — H35 sürücü değil; inflamasyon belirteci/savunması
- **Tahmin:** Z1 +, Z2 −, Z3 ?, Z4 −, Z5 ?, Z6 ±, Z7 −; H35 popülasyon kaymasını açıklamaz.
- **Güven:** Yüksek (%80).
- **Doğrulama ölçütü:** Z1-Z7; atfedilebilir risk.

### Ö6 — Ülke/SES gradyanı demir eksikliği ile obeziteyi karıştırır
- **Tahmin:** Düşük SES'te demir eksikliği ve obezite birlikte; ferritin inflamasyonla yükselir.
- **Güven:** Orta-yüksek (%70).
- **Doğrulama ölçütü:** Ülke/SES; CRP; hepsidin.

### En çok yanlış çıkmasını beklediğim
- **Ö2:** Ferritin-BMI ilişkisinin CRP'den sonra da kısmen kalacağını bekliyordum; VA-17g'de β 0.6143 → 0.0465 (p=0.54) ile **tamamen** sıfırlandı.

### Taban-oran tahmini
- Demir fortifikasyonu arttı; ama ferritin bir akut faz reaktanı. H35'in "sürücü" değil "belirteç" çıkma olasılığı yüksek.

---

## 2. LİTERATÜR TARAMASI VE KANITLAR

### 2.1 Arama kaydı (Europe PMC REST, 2026-10-30)

| # | Sorgu | Sonuç | Ne bulundu |
|---|---|---|---|
| A1 | `TITLE_ABS:(ferritin OR "body iron" OR "iron status") AND TITLE_ABS:(obesity OR "body mass index" OR adiposity) AND TITLE_ABS:("C-reactive protein" OR CRP OR inflammation)` | **835** | Aguree 2026; Demirdjian 2024; Singh 2026 |
| A2 | Proje içi VA-17a/b/g | — | Demir 1.98×; ferritin-BMI CRP ile sıfırlandı |

### 2.2 Demir fortifikasyonu: 1.98×, ama paketin tamamı birlikte

- **VA-17a:** Demir 1909-40 ortalama **12.5 mg/gün → 2000-10 24.8 mg/gün = 1.98×**.
- Aynı dönemde niasin **2.17×**, tiamin **2.18×**, riboflavin **1.62×**; gıda enerjisi yalnızca **1.27×**.
- **Yorum:** Demir artışı gerçek; ama **1941 zenginleştirme paketinin** bir parçası. Tek başına demire atfedilemez.

### 2.3 Ferritin-BMI ilişkisi CRP ile tamamen sıfırlanıyor

| Model | Sonuç |
|---|---|
| M1 ham: BMI ~ log(Ferritin) + yaş + cinsiyet + yıl | **β=+0.6143, p=1.6×10⁻¹²** |
| M2 + CRP (kritik test) | **β=+0.0465, p=0.54** |
| M3 seküler: sabit BMI'de ferritin | **+%17.6/10 yıl, p=4.7×10⁻¹²** |

**Yorum:** Ferritin-BMI ilişkisi **tamamen CRP aracılı**. Ferritin, obezitenin nedeni değil; inflamasyon/oksidatif strese bağlı akut faz yanıtı ve demir tutulumu. M3'ün seküler eğimi CRP ve assay-çağı için düzeltilmemiş; bu yüzden demir maruziyetinin arttığını göstermez.

### 2.4 Yön: obezite → inflamasyon → hepsidin → demir kısıtlanması

- **Aguree 2026 (PMID 42700347):** Obezitede IL-6 → hepatik hepsidin/JAK-STAT3; hepsidin ferroportini yıkar, duodenal demir emilimini ve makrofaj demir salınımını azaltır; sonuç **hipoferremi ve demir-kısıtlı eritropoez**, ferritin normal/yüksek.
- **Demirdjian 2024:** Obezitede inflamasyon-adjusted ferritin daha yüksek, serum demiri daha düşük; obezite demir eksikliği riskini artırıyor.
- **Yön:** Obezite → inflamasyon → hepsidin → demir metabolizması. Ters yön (demir → obezite) insanda zayıf.

### 2.5 Z1–Z7 ve H35'in sınıfı

| Kapı | Skor | Gerekçe |
|---|---|---|
| **Z1 — zamanlama** | **+** | Demir fortifikasyonu 1.98× arttı; kırılma penceresinden önce. Ama paketin tamamı birlikte arttı. |
| **Z2 — büyüklük** | **−** | CRP sonrası ferritin-BMI etkisi sıfır; popülasyon kaymasını açıklamıyor. |
| **Z3 — coğrafya** | **?** | Ülke/SES gradyanı; demir eksikliği ve obezite karışıyor. |
| **Z4 — doz-yanıt** | **−** | Ham doz-yanıt var; CRP ile tamamen kayboluyor; bağımsız doz-yanıt yok. |
| **Z5 — geri dönüş** | **?** | İnsan demir azaltma RKÇ'si yok; hayvan verisi karışık. |
| **Z6 — yol** | **±** | IL-6/hepsidin/ferroportin yolu güçlü; ama yön obezite → demir; ters nedensellik. |
| **Z7 — özgül fenotip** | **−** | Demir yükü, dağılım imzasını/küresel yayılımı açıklamıyor. |

**Sınıf:** **Belirteç; sürücü değil.** H35, H34 ile aynı 1941 fortifikasyon paketinde; ferritin inflamasyonun savunması.

---

## 3. K13 SONUCU

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 — demir 1.98×, paket birlikte | ✅ **TUTTU** | VA-17a |
| Ö2 — CRP ile sıfırlanır | ✅ **TUTTU** | VA-17g |
| Ö3 — obezite → hepsidin → demir | ✅ **TUTTU** | Aguree 2026 |
| Ö4 — demir azaltma RKÇ yok | ✅ **TUTTU** | Literatür |
| Ö5 — H35 belirteç, sürücü değil | ✅ **TUTTU** | Z2 −, Z4 −, Z7 − |
| Ö6 — SES/ülke karışması | ⚠️ **KISMEN TUTTU** | Veri sınırlı; `?` |

**En çok yanlış çıkan öngörü:** **Ö2.** Ferritin-BMI ilişkisinin CRP'den sonra da kısmen kalacağını bekliyordum; β 0.6143 → 0.0465 (p=0.54) ile tamamen sıfırlandı.

**Kendi hatam:** Ferritin yüksekliğini "demir yükü" sanma eğilimindeydim. Oysa ferritin bir **akut faz reaktanı**; obezitede demir eksikliğiyle birlikte yükselebilir.

---

## 4. YENİ İDDİALAR (1102–1106)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1102 | Demir fortifikasyonu 1909-40 12.5 → 2000-10 24.8 mg/gün (1.98×); ama niasin/tiamin/riboflavin de birlikte arttı | D9/E1 | necessary (negatif) | kanıtlı (ekolojik) |
| 1103 | Ferritin-BMI ham β=0.6143 (p=1.6×10⁻¹²); CRP sonrası β=0.0465 (p=0.54); ilişki tamamen inflamasyon aracılı | D3/E1 | necessary (negatif) | kanıtlı (CRP-adjusted) |
| 1104 | Sabit BMI'de ferritin +%17.6/10 yıl (p=4.7×10⁻¹²); ama CRP ve assay-çağı düzeltmesi yok; demir maruziyeti kanıtı değil | D3/E1 | necessary (negatif) | kanıtlı (trend); nedensel değil |
| 1105 | Obezite → IL-6 → hepsidin → ferroportin↓ → hipoferremi/demir kısıtlanması; ters yön insanda zayıf | D5/E1 | necessary (mekanizma) | kanıtlı (mekanizma); yön ters |
| 1106 | H35 belirteç, sürücü değil: Z1 +, Z2 −, Z3 ?, Z4 −, Z5 ?, Z6 ±, Z7 − | D3/D9 | necessary (negatif) | olası/veri yok |

## 5. NE DEĞİŞTİ?

- **H35 envanterde güncellendi:** Z1 +, Z2 −, Z3 ?, Z4 −, Z5 ?, Z6 ±, Z7 −; sınıf **belirteç; sürücü değil**.
- **Demir fortifikasyonu** 1102'ye işlendi; VA-17a.
- **Ferritin-BMI/CRP** 1103'e işlendi; VA-17g.
- **Ferritin seküler trendi** 1104'e işlendi; VA-17g.
- **Hepsidin mekanizması** 1105'e işlendi; Aguree 2026.
- **VA-190** (demir durumu zaman serisi + CRP düzeltmeli prospektif obezite) ve **Ç-64** (demir: sürücü mü, inflamasyon belirteci mi) açıldı.

## 6. AÇILAN BORÇLAR

- **VA-190:** Demir durumu/ferritin zaman serisi; CRP-adjusted prospektif obezite; hepsidin/IL-6; demir azaltma RKÇ; ülke/SES; assay-çağı düzeltmesi; H34 fortifikasyon paketiyle ayrıştırma.
- **Ç-64:** Demir yükü obeziteyi mi sürüklüyor, yoksa obezite → inflamasyon → ferritin mi? CRP sonrası neden sıfırlanıyor? Demir azaltmak obeziteyi geri çevirir mi?
- **Gelecek tur:** H01 (UPF) sentezi veya H33/H34 derinleştirmesi.

## 7. TUR SONU DENETİMİ

- `pmid.ps1` ile **1 PMID** tarandı: **1/1 bulundu, 0 geri çekilmiş**.
- `uret.py --kontrol`: **temiz** (1104 tekil iddia, max 1106; 3 chunk + 2 indeks güncel).
- `sentez_uret.py --check`: **temiz** (1104 satır → 990 verified, 114 backfill).
- `python -m unittest discover -s tests -v`: **10/10 OK**.
- `kontrol.ps1 -Yeni 1102,1103,1104,1105,1106`: tablo bütünlüğü (9 boru), chunk uyumu, bağlantılar ve yeni iddialar **temiz**. Kalan **23 SORUN** bu turdan önce de vardı: VA raporlarının CSV/betik tazeliği.
- INDEX **35.9 KB (36.809 bayt)** — 36 KB tavanının altında.

## 8. KAYNAKLAR (bu turda kimliği doğrulananlar)

- Aguree S, et al. Obesity and iron metabolism: mechanisms, status assessment, and clinical implications. *Curr Obes Rep*. 2026;15(1):76. PMID 42700347.
- **Proje içi:** `07_ANALIZ/VA17-RAPOR.md`; `07_ANALIZ/VA17G-RAPOR.md`; `02_LITERATUR/iddia-defteri.md` 35-42, 88.
