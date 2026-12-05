# Tur 504 — insan iPSC-AgRP E_GABA ölçüm boşluğu doğrulandı (İddia 1968–1970)

`#VA-44` `#iPSC` `#AgRP` `#E_GABA` `#yontem-boslugu`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t504.md`](../scratch/k13-t504.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** T495'te kaydedilen «insan iPSC-AgRP perforated-patch E_GABA tasarımı»nın dayanağını oluşturan literatür boşluğunun doğrudan denetimi.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi yok.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 1968–1970 (3) | 0 | 0 — tasarım borcu **doğrulandı**, veri yok | 1 (Ö3 yanlış) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | İnsan iPSC-AgRP E_GABA ölçümü yok | **Doğru:** `iPSC AND AgRP AND GABA` → 1 kayıt (PMID 28606559, **fare** NPY nöron IPSC), `iPSC OR pluripotent AND AgRP AND electrophysiology` → **0**, hipotalamik organoid+GABA → **0**, CT.gov → **0** | ✅ **Tuttu** |
| **Ö2** | İnsan iPSC'de KCC2/NKCC1 var ama AgRP değil | **Doğru:** `human iPSC AND GABA AND chloride` → 1 kayıt (PMID 33980815, lityum/sinaps — AgRP değil); T494'teki Scalise 2022 zaten bu kategoride | ✅ **Tuttu** |
| **Ö3** | Hipotalamik organoid GABA elektrofizyolojisi var | **YANLIŞ:** `hypothalamic organoid AND GABA` → **0 hit** | ❌ **Yanlış** |

## §2 — Tarama kayıtları

| Sorgu | Hit | Sonuç |
|---|---|---|
| `TITLE_ABS:iPSC AND AgRP AND GABA` | **1** | PMID 28606559 (2017): adiponektin, **fare** ARC NPY nöronlarına IPSC'yi artırıyor — E_GABA/klor ölçmüyor |
| `ABSTRACT:"perforated patch" AND iPSC AND "reversal potential"` | **6** | Hepsi **sıçan/fare** gelişim çalışmaları (Banke 2006, Kerr 2007, Edwards 2003 vb.); **insan iPSC yok** |
| `ABSTRACT:"human iPSC" AND GABA AND chloride` | **1** | PMID 33980815 (lityum doz-yanıtı, insan nöron sinapsı) — AgRP/hipotalamus değil |
| `TITLE_ABS:"hypothalamic organoid" AND GABA` | **0** | — |
| CT.gov `iPSC AND GABA AND hypothalamic` | **0** | — |

## §3 — Hüküm

- **T495'in tasarım borcu haklı çıktı:** insan iPSC-AgRP hücreleri mevcut (Wang 2015, PMID 25555215), perforated-patch yöntemi kemiricide ve insan doku membran→Xenopus yoluyla mevcut (T494/T495) — fakat **bu ikisini birleştiren tek bir çalışma yok**. 740'ın AgRP E_GABA hükmı bu yüzden **insan düzeyinde doğrulanamaz durumda** kalmaya devam ediyor (D3/E3).
- **Dolaylı kanıt uyarısı:** PMID 28606559'da adiponektin IPSC'yi artırıyor — bu, «inhibisyonun gücü» ile ilgilidir, **klor denge potansiyeliyle aynı yapı değil**; T493/T502/T503'teki ayrımın dördüncü örneği.
- **VA-44, LEPTOB, SINTER, 740 borçları değişmedi.**

## §4 — Ne değişti

- **İddia 1968–1970** eklendi; türetilmiş dosyalar yenilendi.

## §5 — Kalibrasyon

Ö1/Ö2 doğru, Ö3 yanlıştı: insan **serebral** organoid elektrofizyolojisi literatürde var sanmışım ama **hipotalamik** organoid+GABA sorgusu 0 hit verdi. Ön-kayıt Ö3'ü « Var» diye yazarken organoid alt tipini ayırmamıştım — aynı kategori hatası (K12g: türetilmiş niteliği arama anahtarı sanmak). Kaydedildi.
