# SPDX-License-Identifier: Apache-2.0
"""Kör skillsens demonstrationer (tests/demo.yaml) och renderar förhandsvisningar till galleriet.

Varje demo körs i en kopia av skillens byggda CLI-paket (så att delade filer som skillverket_design.py och
geodata finns på plats) med skillens tests/-mapp tillagd. Resultaten sparas i website/gallery/<skill>/<demo>/
och beskrivs i website/gallery/gallery.json, som webbplatsen läser.

Förhandsvisningar:
- .svg och .html renderas till PNG med headless Chrome (om Chrome finns; sökväg via SKILLVERKET_CHROME).
- .pptx, .docx och .xlsx renderas med LibreOffice (headless, till PDF) och pypdfium2 (PDF till PNG) om de finns
  (sökväg via SKILLVERKET_SOFFICE). Annars renderas .pptx med shared/scripts/pptx_forhandsvisning.py (approximativ) och
  .docx/.xlsx får bara en strukturbeskrivning. LibreOffice är en oberoende rendering – inte PowerPoints, Words eller Excels.
- .png kopieras.
Inga nätverksanrop görs av körningen; skript som försöker nå nätet bryter mot skillstandarden.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from . import core

GALLERY = core.ROOT / "website" / "gallery"
CHROME_DEFAULT = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def chrome() -> str | None:
    c = os.environ.get("SKILLVERKET_CHROME") or CHROME_DEFAULT
    return c if Path(c).exists() else shutil.which("google-chrome") or shutil.which("chromium")


def screenshot(src: Path, png: Path, size: tuple[int, int] = (1600, 900)) -> bool:
    exe = chrome()
    if not exe:
        return False
    prof = Path(tempfile.gettempdir()) / "skillverket-chrome-profile"
    cmd = [exe, "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check", f"--user-data-dir={prof}",
           "--hide-scrollbars", "--force-device-scale-factor=1", f"--window-size={size[0]},{size[1]}", f"--screenshot={png}",
           "--virtual-time-budget=4000", src.resolve().as_uri()]
    subprocess.run(cmd, capture_output=True, timeout=120)
    return png.exists() and png.stat().st_size > 0


def soffice() -> str | None:
    c = os.environ.get("SKILLVERKET_SOFFICE")
    if c and Path(c).exists():
        return c
    for c in (shutil.which("soffice"), "/Applications/LibreOffice.app/Contents/MacOS/soffice"):
        if c and Path(c).exists():
            return c
    return None


def office_preview(file: Path, dest: Path, max_pages: int = 6) -> list[str]:
    """Renderar en Office-fil via LibreOffice (PDF) och pypdfium2 (PNG). Tom lista om verktygen saknas."""
    exe = soffice()
    try:
        import pypdfium2 as pdfium
    except ImportError:
        return []
    if not exe:
        return []
    out = []
    with tempfile.TemporaryDirectory() as td:
        prof = Path(td) / "profil"
        subprocess.run([exe, f"-env:UserInstallation={prof.as_uri()}", "--headless", "--convert-to", "pdf", "--outdir", td, str(file)],
                       capture_output=True, timeout=300)
        pdf = Path(td) / (file.stem + ".pdf")
        if not pdf.exists():
            return []
        doc = pdfium.PdfDocument(str(pdf))
        for i in range(min(len(doc), max_pages)):
            page = doc[i]
            scale = 1600 / page.get_width() if page.get_width() > page.get_height() else 1100 / page.get_width()
            target = dest / f"forhand-{file.stem}-{i + 1:02d}.png"
            page.render(scale=scale).to_pil().save(target)
            out.append(target.name)
        doc.close()
    return out


def svg_size(path: Path) -> tuple[int, int]:
    head = path.read_text(encoding="utf-8", errors="ignore")[:2000]
    w = re.search(r'<svg[^>]*\swidth="([\d.]+)', head)
    h = re.search(r'<svg[^>]*\sheight="([\d.]+)', head)
    if w and h:
        return int(float(w.group(1))), int(float(h.group(1)))
    vb = re.search(r'viewBox="[\d.\-]+ [\d.\-]+ ([\d.]+) ([\d.]+)"', head)
    if vb:
        vw, vh = float(vb.group(1)), float(vb.group(2))
        scale = 1600 / vw if vw > 1600 else 1
        return int(vw * scale), int(vh * scale)
    return 1600, 900


def preview(file: Path, dest: Path, viewport: tuple[int, int]) -> list[str]:
    """Skapar förhandsbilder. Returnerar filnamn relativt dest."""
    out = []
    suf = file.suffix.lower()
    if suf == ".png":
        target = dest / f"forhand-{file.stem}.png"
        if file.resolve() != target.resolve():
            shutil.copyfile(file, target)
        out.append(target.name)
    elif suf == ".svg":
        target = dest / f"forhand-{file.stem}.png"
        if screenshot(file, target, svg_size(file)):
            out.append(target.name)
    elif suf == ".html":
        target = dest / f"forhand-{file.stem}.png"
        if screenshot(file, target, viewport):
            out.append(target.name)
    elif suf in {".pptx", ".docx", ".xlsx"} and (lo := office_preview(file, dest)):
        out += lo
    elif suf == ".pptx":
        renderer = core.SHARED_DIR / "scripts" / "pptx_forhandsvisning.py"
        if renderer.exists():
            with tempfile.TemporaryDirectory() as td:
                r = subprocess.run([sys.executable, str(renderer), str(file), "--out", td], capture_output=True, text=True, timeout=300)
                slides = sorted(Path(td).glob("slide-*.svg"))
                if r.returncode != 0:
                    print(f"    förhandsrenderaren misslyckades: {r.stderr.strip()[:200]}")
                for i, s in enumerate(slides[:6], 1):
                    target = dest / f"forhand-{file.stem}-{i:02d}.png"
                    if screenshot(s, target, svg_size(s)):
                        out.append(target.name)
    return out


def describe(file: Path) -> str | None:
    """Kort strukturbeskrivning för filer utan bildförhandsvisning."""
    try:
        if file.suffix == ".docx":
            import docx
            d = docx.Document(str(file))
            heads = [p.text for p in d.paragraphs if p.style.name.lower().startswith(("heading", "rubrik")) and p.text.strip()]
            return f"Word-dokument: {len(d.paragraphs)} stycken, {len(d.tables)} tabeller, {len(d.inline_shapes)} bilder. Rubriker: " + "; ".join(heads[:8])
        if file.suffix == ".xlsx":
            import openpyxl
            wb = openpyxl.load_workbook(str(file))
            parts = [f"{ws.title} ({ws.max_row}×{ws.max_column}, {len(ws._charts)} diagram)" for ws in wb.worksheets]
            return "Excel-arbetsbok: " + "; ".join(parts)
        if file.suffix == ".pptx":
            import pptx
            p = pptx.Presentation(str(file))
            return f"PowerPoint: {len(p.slides)} bilder, {round(p.slide_width / 914400, 2)}×{round(p.slide_height / 914400, 2)} tum"
    except Exception as e:  # noqa: BLE001
        return f"(kunde inte läsas: {type(e).__name__})"
    return None


def renderer_note(files: list[str]) -> str | None:
    if not any(f.endswith((".pptx", ".docx", ".xlsx")) for f in files):
        return None
    if soffice():
        return "Förhandsbilder av Office-filer är renderade med LibreOffice och kan skilja sig något från Microsoft Office."
    return "Förhandsvisning av pptx är Skillverkets approximativa rendering, inte PowerPoints."


def run_skill(s: core.Skill, cli_pkg: Path, only: str | None = None) -> list[dict]:
    spec = core.load_yaml(s.path / "tests" / "demo.yaml") or {}
    entries = []
    for demo in spec.get("demos", []):
        if only and demo["id"] != only:
            continue
        dest = GALLERY / s.id / demo["id"]
        if dest.exists():
            shutil.rmtree(dest)
        dest.mkdir(parents=True)
        with tempfile.TemporaryDirectory(prefix=f"skillverket-demo-{s.id}-") as td:
            work = Path(td) / s.id
            shutil.copytree(cli_pkg, work)
            shutil.copytree(s.path / "tests", work / "tests", dirs_exist_ok=True)
            scratch = Path(td) / "out"
            scratch.mkdir()
            cmd = [str(c).replace("{python}", sys.executable).replace("{out}", str(scratch)) for c in demo["command"]]
            env = {**os.environ, "PYTHONPATH": os.pathsep.join([str(work / "scripts"), str(core.SHARED_DIR / "scripts")]),
                   "SKILLVERKET_DEMO": "1", "MPLBACKEND": "Agg"}
            r = subprocess.run(cmd, cwd=work, capture_output=True, text=True, timeout=600, env=env)
            ok = r.returncode == 0
            log = (r.stdout + ("\n" + r.stderr if r.stderr else "")).strip()
            files = []
            for name in demo.get("outputs", []):
                f = scratch / name
                if f.exists():
                    shutil.copyfile(f, dest / f.name)
                    files.append(f.name)
                else:
                    ok = False
                    log += f"\n[saknas: {name}]"
        previews, descriptions = [], {}
        vp = tuple(demo.get("viewport", [1600, 900]))
        wanted = [demo["preview"]] if isinstance(demo.get("preview"), str) else demo.get("preview")
        if wanted is None:  # utan angiven förhandsvisning: rendera Office-filerna om LibreOffice finns
            wanted = [f for f in files if f.endswith((".docx", ".xlsx"))] if soffice() else []
        for name in wanted:
            if (dest / name).exists():
                previews += preview(dest / name, dest, vp)
        for f in files:
            dsc = describe(dest / f)
            if dsc:
                descriptions[f] = dsc
        # Temporära sökvägar ersätts så att loggen inte avslöjar lokal miljö.
        log = re.sub(r"(?:/private)?(?:/var/folders/[^\s/]+/[^\s/]+/T|/tmp)/skillverket-demo-[^/\s]+", "<arbetskatalog>", log)
        (dest / "logg.txt").write_text(log + "\n", encoding="utf-8")
        status = "ok" if ok else "fel"
        print(f"  {s.id}/{demo['id']}: {status}, {len(files)} filer, {len(previews)} förhandsbilder")
        entries.append({
            "skill": s.id, "skill_name": s.meta["name"]["sv"], "category": s.meta["category"], "id": demo["id"],
            "title": demo.get("title", demo["id"]), "description": demo.get("description", ""),
            "expression": demo.get("expression"), "data_sources": demo.get("data_sources", []),
            "files": files, "previews": previews, "descriptions": descriptions, "status": status,
            "renderer_note": renderer_note(files),
        })
    return entries


def main(argv=None):
    a = argparse.ArgumentParser(prog="skillverket demos")
    a.add_argument("--skill", help="kör bara denna skill")
    a.add_argument("--demo", help="kör bara denna demo (med --skill)")
    x = a.parse_args(argv)
    from .build import normalized_package
    skills = [s for s in core.discover_skills() if (s.path / "tests" / "demo.yaml").exists() and (not x.skill or s.id == x.skill)]
    manifest_path = GALLERY / "gallery.json"
    existing = json.loads(manifest_path.read_text(encoding="utf-8"))["demos"] if manifest_path.exists() else []
    results = []
    with tempfile.TemporaryDirectory(prefix="skillverket-demo-pkg-") as td:
        for s in skills:
            pkg = normalized_package(s, Path(td), "cli")
            print(f"{s.id}:")
            results += run_skill(s, pkg, x.demo)
    ran = {(e["skill"], e["id"]) for e in results}
    keep = [e for e in existing if (e["skill"], e["id"]) not in ran and (GALLERY / e["skill"] / e["id"]).exists()
            and (not x.skill or e["skill"] != x.skill or x.demo)]
    all_entries = sorted(keep + results, key=lambda e: (e["category"], e["skill"], e["id"]))
    GALLERY.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps({"generated": dt.date.today().isoformat(), "demos": all_entries},
                                        ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    bad = [e for e in results if e["status"] != "ok"]
    print(f"{len(results)} demos körda, {len(bad)} med fel. Galleri: {len(all_entries)} demos i {GALLERY.relative_to(core.ROOT)}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
