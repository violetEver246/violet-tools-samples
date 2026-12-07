#!/usr/bin/env python3
"""Minimal MIT-licensed offline CLI preflight checker (SCORM ZIP, Premiere XML, Gmail 102KB HTML).

Zero external dependencies. For zero-upload browser UIs or offline Windows batch tools,
see https://violet-tools.pages.dev/
"""

from __future__ import annotations

import posixpath
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path


def check_scorm(path: Path) -> int:
    errors: list[str] = []
    with zipfile.ZipFile(path, "r") as zf:
        names = [i.filename for i in zf.infolist() if not i.is_dir()]
        if "imsmanifest.xml" not in names:
            nested = [n for n in names if posixpath.basename(n).lower() == "imsmanifest.xml"]
            if nested:
                errors.append(f"MANIFEST_NESTED: found at '{nested[0]}' instead of ZIP root")
            else:
                errors.append("MANIFEST_MISSING: no imsmanifest.xml in archive")
        junk = [n for n in names if "__MACOSX/" in n or n.endswith(".DS_Store")]
        if junk:
            errors.append(f"HIDDEN_OS_FILES: {len(junk)} macOS junk entry(ies)")
    if errors:
        print(f"FAIL ({path.name}):")
        for e in errors:
            print("  -", e)
        return 1
    print(f"PASS ({path.name}): clean root imsmanifest.xml and zero OS junk.")
    return 0


def check_xml(path: Path) -> int:
    root = ET.fromstring(path.read_text(encoding="utf-8-sig", errors="replace"))
    errors: list[str] = []
    for clip in root.findall(".//video//clipitem"):
        name = (clip.findtext("name") or "Clip").strip()
        for filt in clip.findall(".//filter"):
            eff = ((filt.findtext("effect/name") or "") + " " + (filt.findtext("effect/effectid") or "")).lower()
            if "timeremap" in eff or "time remap" in eff or "speed" in eff:
                errors.append(f"SPEED_RAMP: {name} uses Time Remapping (Render-and-Replace before Resolve)")
        tb = clip.findtext("file/rate/timebase") or clip.findtext("rate/timebase")
        if tb:
            try:
                val = float(tb)
                if min(abs(val - s) for s in (23.976, 24, 25, 29.97, 30, 48, 50, 59.94, 60, 120)) > 0.05:
                    errors.append(f"FRACTIONAL_FPS: {name} has non-standard rate {val}fps")
            except ValueError:
                pass
    if errors:
        print(f"FAIL ({path.name}):")
        for e in errors:
            print("  -", e)
        return 1
    print(f"PASS ({path.name}): no speed-ramp or fractional-FPS hazards found.")
    return 0


def check_email(path: Path) -> int:
    size = path.stat().st_size
    kb = size / 1024.0
    if size >= 102400:
        print(f"FAIL ({path.name}): {kb:.1f} KB exceeds Gmail 102 KB clipping threshold.")
        return 1
    print(f"PASS ({path.name}): {kb:.1f} KB is under Gmail 102 KB limit.")
    return 0


def main() -> int:
    if len(sys.argv) < 3 or sys.argv[1] not in {"scorm", "xml", "email"}:
        print("Usage: python cli/quick_check.py <scorm|xml|email> <file_path>")
        return 2
    mode, target = sys.argv[1], Path(sys.argv[2])
    return {"scorm": check_scorm, "xml": check_xml, "email": check_email}[mode](target)


if __name__ == "__main__":
    raise SystemExit(main())
