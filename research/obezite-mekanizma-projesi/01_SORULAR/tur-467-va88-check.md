# TUR 467: VA-88 — SKILL-İKİLİĞİ KONTROLÜ (SENKRON-YEŞİL, KAPATILMADI); AÇIK SÜRER

`#VA-88` `#infra` `#audit`

**Tarih:** 2026-11-07
**Hedef:** VA-88 (`.agents`/`.claude` ikiliği) kapatılabilir mi — senkron-kanıtı yokla.
**Tanımlar:** VA-88 (AI-START-HERE): `.agents`/`.claude` skill-ikiliği; kapanış-kriteri = SoT-dışı yazım + drift-YOK + çift-yazım-olayı-YOK.
**Kapsam kilidi:** Yeni VA açılmadı. Kural: tek-yeşil-kontrol kapatmaya YETMEZ (yapısal-risk sürer) → audit-tur, ledger-YOK. Omurga yeniden okunmadı. Peer kayıtlarına dokunulmadı.
**İddialar:** YENİ YOK (1835 tekil / max 1837 aynen; LEDGERA YAZILMADI).
**Sıra-güvenliği:** max-id diskten doğrulandı (1835/1837).
**K0-güvenliği:** 36.0 KB sınırda; T467-satırı K0-birleştirme-kuralıyla.

---

## 1. K13 ÖN-KAYIT

### Ö1 — kontrol-§9 yeşil çıkar · güven: yüksek (%85) · doğrulama: kontrol-çıktısı
### Ö2 — sync-drift-YOK çıkar · güven: yüksek (%80) · doğrulama: sync-çıktısı + git-status
### Ö3 — VA-88 KAPANIR · güven: orta (%50) · doğrulama: yapısal-risk-kalkması
### En çok yanlış: Ö3 — tek-kontrol-yapısal-riski-kaldırmaz.
### Taban-oran: infra-sınıfı; Ö3 %50.
### FALSİFİKATÖR: SoT-dışı-yazım veya drift → VA-88-KRİTİK; yeşil + yapısal-risk → SÜRER.

## 2. PLAN-DOĞRULAMA (Stage-2 revizyonu)

- **K5 ayrı mı:** infra-turda aleyhte-arama = SoT-dışı-yazım/drift-araması (yapıldı: §9 + sync + status) — ayrı-swarm gerektirmez (tek-aktör).
- **Tanım var mı:** evet §0.
- **Chunk:** indeks-önce; 1838+ hazırdı, kullanılmadı.
- **Bağımsız mı:** N/A (swarm-YOK tur).
- **Yanlış varsayımlar:** (a) yeşil-kontrol = kapatma-gerekçesi (yanlış — ikilik yapısal olarak dururken tek-ölçüm kapatma-gerekçesi olamaz; ledger-şişirme riski); (b) defter-satırı gerekir (yanlış — iddia-üretmeyen tur audit-tur olarak kapanır, T460-emstali).
- **Revizyon:** Kapatma-vazgeçildi → audit-tur; ledger-şişirme reddedildi.

## 3. DALGA (icra)

| # | Kontrol | Sonuç |
|---|---|---|
| §9 | `kontrol.ps1` SKILL SENKRONİZASYONU | ✅ "Skill'ler zaten senkronize (.agents = SoT)" |
| sync | `sync_skills.ps1` | ✅ "zaten senkronize" + çalışma-ağacı-temiz (drift-YOK) |

## 5. SONUÇ

### 5.1 Kayıt
- Ledgera YAZILMADI (süreç-gözlemi iddia-değildir; defter-şişirme reddi).
- VA-88 AÇIK SÜRER (yapısal-ikilik kalkmadı; yeşil-kontrol kapatma-gerekçesi değil).

### 5.2 Falsifikatör
- ATEŞLENMEDİ (drift/SoT-dışı-yazım YOK). Killer-yok. → **VA-88 SÜRER**.

## 6. K13 SONCU

| Ö1 | ✅ TUTTU | §9-yeşil |
| Ö2 | ✅ TUTTU | drift-YOK |
| Ö3 | ❌ TUTMADI | yapısal-risk-sürer (doğru-karar) |
| En çok yanlış | Ö3 | Doğru-korku — kapatma-reddedildi |
| Hatam | Kapatmayı varsaydım | Stage-2'de düzeltildi |

## 7. YENİ İDDİALAR
YOK.

Stale-check: VA-88'e betik YOK (infra); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK
- **Dokunulacak:** bu dosya + `INDEX.md` DURUM + `AI-START-HERE.md`.
- **Dokunmayacak:** defter · chunk'lar · `00_ARSIV/` · tuzaklar · peer kayıtları.
- **Verify:** `kontrol.ps1` (§4 K0 + §11) → `pytest tests/test_sentez.py` → `aikit.py check`.
- **Riskler:** audit-arka-arkaya-boş kuralı: T467 2. boş-tur (T460 1., T461/462/463/464/465/466 dolu) — ARDIŞIK-DEĞİL, sayaç sıfırlandı sayılır (arada 6 dolu-tur var); spinning-YOK.
