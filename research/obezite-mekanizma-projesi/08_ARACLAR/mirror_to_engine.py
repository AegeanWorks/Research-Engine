"""Dosya korpusunu research-engine altina aynalama (yalniz kopyalama + sha256).

research-engine icine yalniz yeni, izlenmeyen dosyalar ekler; kod/DB'ye
dokunmaz. Dislamalar: .git, .aikit, __pycache__, *.pyc,
07_ANALIZ/veri/ham (gitignored ham XPT indirmeleri, 916 MB).
Cikti: <dest>/PROVENANCE.json {kaynak HEAD, dosya listesi+sha256, dislamalar}.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from pathlib import Path

PROJE = Path(__file__).resolve().parent.parent
DEST_KOK = PROJE.parent / "research-engine" / "research" / "obezite-mekanizma-projesi"

DISLANAN_KOKLER = {".git", ".aikit", "__pycache__"}
DISLANAN_YOLLAR = {"07_ANALIZ/veri/ham"}
_DISLANAN_HAM = True


def dislaniyor(rel: Path) -> bool:
    parcalar = rel.parts
    if any(p in DISLANAN_KOKLER for p in parcalar):
        return True
    if rel.suffix == '.pyc':
        return True
    if _DISLANAN_HAM:
        metin = rel.as_posix()
        return any(metin == d or metin.startswith(d + '/') for d in DISLANAN_YOLLAR)
    return False


def main() -> None:
    ap = argparse.ArgumentParser(description="Korpusu research-engine altina aynalar")
    ap.add_argument("--force", action="store_true", help="Mevcut hedef icerigi uzerine yaz (uyari ile)")
    ap.add_argument("--include-ham", action="store_true", help="07_ANALIZ/veri/ham ham verisini de aynala")
    args = ap.parse_args()
    global _DISLANAN_HAM
    _DISLANAN_HAM = not args.include_ham

    if DEST_KOK.exists() and any(DEST_KOK.iterdir()) and not args.force:
        raise SystemExit(f"Hedef bos degil, --force olmadan durur: {DEST_KOK}")

    head = subprocess.run(
        ["git", "rev-parse", "HEAD"], cwd=PROJE, capture_output=True, text=True, timeout=60,
    ).stdout.strip()

    kayitlar = []
    dislananlar = []
    toplam_bayt = 0
    for kaynak in sorted(PROJE.rglob("*")):
        if not kaynak.is_file():
            continue
        rel = kaynak.relative_to(PROJE)
        if dislaniyor(rel):
            dislananlar.append(rel.as_posix())
            continue
        veri = kaynak.read_bytes()
        hedef = DEST_KOK / rel
        hedef.parent.mkdir(parents=True, exist_ok=True)
        hedef.write_bytes(veri)
        kayitlar.append({
            "path": rel.as_posix(),
            "bytes": len(veri),
            "sha256": hashlib.sha256(veri).hexdigest(),
        })
        toplam_bayt += len(veri)

    DEST_KOK.mkdir(parents=True, exist_ok=True)
    manifest = {
        "kaynak_proje": "obezite-mekanizma-projesi",
        "kaynak_head": head,
        "ulasim": "2026-12-05 (T831 ayna partisi)",
        "dosya_sayisi": len(kayitlar),
        "toplam_bayt": toplam_bayt,
        "dislananlar": sorted(set(dislananlar))[:50],
        "dislanan_sayisi": len(dislananlar),
        "not": ("Ham XPT indirmeleri dahil tum proje aynalandi; yalniz .git/.aikit/cache dislanir." if not _DISLANAN_HAM else "07_ANALIZ/veri/ham bilerek dislandi."),
        "dosyalar": kayitlar,
    }
    (DEST_KOK / "PROVENANCE.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    print(f"aynalanan: {len(kayitlar)} dosya, {toplam_bayt/1e6:.1f} MB -> {DEST_KOK}")
    print(f"dislanan: {len(dislananlar)} dosya (ham+cache)")


if __name__ == "__main__":
    main()