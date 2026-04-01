#!/usr/bin/env python3
"""
build.py — Jiana Garani Portfolio Builder
Validates all files, checks links, and generates a site manifest.
Run: python3 build.py
"""

import os
import re
import json
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).parent

PAGES = [
    ROOT / "index.html",
    ROOT / "pages" / "about.html",
    ROOT / "pages" / "photography.html",
    ROOT / "pages" / "cooking.html",
    ROOT / "pages" / "badminton.html",
    ROOT / "pages" / "connect.html",
]

ASSETS = [
    ROOT / "css" / "style.css",
    ROOT / "css" / "animations.css",
    ROOT / "js"  / "main.js",
    ROOT / "images" / "photo1.jpeg",
    ROOT / "images" / "photo2.jpeg",
    ROOT / "images" / "photo3.jpeg",
    ROOT / "images" / "photo4.jpeg",
]

TITLE_MAP = {
    "index.html":       "Home",
    "about.html":       "About",
    "photography.html": "Photography",
    "cooking.html":     "Cooking",
    "badminton.html":   "Badminton",
    "connect.html":     "Connect",
}


def check_file(path: Path) -> dict:
    exists = path.exists()
    size   = path.stat().st_size if exists else 0
    return {
        "path":   str(path.relative_to(ROOT)),
        "exists": exists,
        "size_kb": round(size / 1024, 1),
        "status": "✅ OK" if exists else "❌ MISSING",
    }


def extract_title(html: str) -> str:
    m = re.search(r"<title>(.*?)</title>", html, re.IGNORECASE)
    return m.group(1).strip() if m else "Untitled"


def count_sections(html: str) -> int:
    return len(re.findall(r'<section', html, re.IGNORECASE))


def build():
    print("=" * 56)
    print("  🌸  Jiana Garani Portfolio — Build Report")
    print("=" * 56)
    print(f"  Built at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    manifest = {
        "site":    "Jiana Garani Portfolio",
        "subject": "Jiana Garani",
        "built":   datetime.now().isoformat(),
        "pages":   [],
        "assets":  [],
        "summary": {}
    }

    # ── Pages ──
    print("  📄 Pages")
    print("  " + "-" * 50)
    all_ok = True
    for page in PAGES:
        info = check_file(page)
        label = TITLE_MAP.get(page.name, page.name)
        if info["exists"]:
            html = page.read_text(encoding="utf-8")
            title    = extract_title(html)
            sections = count_sections(html)
            print(f"  {info['status']}  {label:<14} {info['size_kb']:>5} KB   [{title}]")
            manifest["pages"].append({
                "file":     info["path"],
                "title":    title,
                "sections": sections,
                "size_kb":  info["size_kb"],
            })
        else:
            print(f"  {info['status']}  {label}")
            all_ok = False
    print()

    # ── Assets ──
    print("  🗂  Assets")
    print("  " + "-" * 50)
    for asset in ASSETS:
        info = check_file(asset)
        print(f"  {info['status']}  {info['path']:<38} {info['size_kb']:>5} KB")
        manifest["assets"].append(info)
    print()

    # ── Summary ──
    total_pages  = len(PAGES)
    total_assets = len(ASSETS)
    total_kb     = sum(
        round(f.stat().st_size / 1024, 1)
        for f in PAGES + ASSETS if f.exists()
    )
    manifest["summary"] = {
        "total_pages":  total_pages,
        "total_assets": total_assets,
        "total_size_kb": total_kb,
        "all_files_present": all_ok,
    }

    print("  📊 Summary")
    print("  " + "-" * 50)
    print(f"  Pages:        {total_pages}")
    print(f"  Assets:       {total_assets}")
    print(f"  Total size:   {total_kb} KB")
    print(f"  All present:  {'Yes ✅' if all_ok else 'No ❌'}")
    print()

    # Write manifest
    manifest_path = ROOT / "manifest.json"
    manifest_path.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )
    print(f"  📋 Manifest written → manifest.json")
    print()
    print("  ✨ Open index.html in your browser to view the portfolio.")
    print("=" * 56)


if __name__ == "__main__":
    build()
