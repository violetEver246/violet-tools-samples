#!/usr/bin/env python3
"""Generate clean + faulty synthetic preflight fixtures for SCORM, Premiere XML, and HTML email."""

from __future__ import annotations

import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent

SCORM_MANIFEST = """<?xml version="1.0" encoding="UTF-8"?>
<manifest identifier="DEMO-1" version="1.0" xmlns="http://www.imsproject.org/xsd/imscp_rootv1p1p2">
  <metadata><schema>ADL SCORM</schema><schemaversion>1.2</schemaversion></metadata>
  <organizations default="ORG1"><organization identifier="ORG1"><title>Demo Course</title></organization></organizations>
  <resources>
    <resource identifier="R1" type="webcontent" href="index_lms.html">
      <file href="index_lms.html"/>
      <file href="assets/app.js"/>
    </resource>
  </resources>
</manifest>
"""

FAULTY_XML = """<?xml version="1.0" encoding="UTF-8"?>
<xmeml version="4">
  <sequence>
    <name>Sample_Edit_23976</name>
    <rate><timebase>24</timebase><ntsc>TRUE</ntsc></rate>
    <media><video><track>
      <clipitem id="c1">
        <name>Drone_SpeedRamp.mov</name>
        <rate><timebase>60</timebase><ntsc>TRUE</ntsc></rate>
        <filter><effect><name>Time Remap</name><effectid>timeremap</effectid></effect></filter>
        <file id="f1"><rate><timebase>60</timebase><ntsc>TRUE</ntsc></rate><pathurl>file:///Media/Drone.mov</pathurl><media/></file>
      </clipitem>
      <clipitem id="c2">
        <name>Phone_VFR.mp4</name>
        <rate><timebase>50.04</timebase><ntsc>FALSE</ntsc></rate>
        <file id="f2"><rate><timebase>50.04</timebase><ntsc>FALSE</ntsc></rate><pathurl>file:///Media/Phone.mp4</pathurl><media/></file>
      </clipitem>
    </track></video></media>
  </sequence>
</xmeml>
"""


def main() -> None:
    with zipfile.ZipFile(HERE / "valid_scorm.zip", "w") as zf:
        zf.writestr("imsmanifest.xml", SCORM_MANIFEST)
        zf.writestr("index_lms.html", "<html><body>Hello SCORM</body></html>")
        zf.writestr("assets/app.js", "console.log('ok');")

    with zipfile.ZipFile(HERE / "faulty_scorm.zip", "w") as zf:
        zf.writestr("NestedCourse/imsmanifest.xml", SCORM_MANIFEST)
        zf.writestr("NestedCourse/index_lms.html", "<html></html>")
        zf.writestr("__MACOSX/NestedCourse/._imsmanifest.xml", "junk")

    (HERE / "faulty_premiere.xml").write_text(FAULTY_XML, encoding="utf-8")
    pad = "<!-- bloat -->" * 8000
    (HERE / "bloated_email.html").write_text(
        f"<!doctype html><html><body><h1>Newsletter</h1><p>{pad}</p><a href='#'>Unsubscribe</a></body></html>",
        encoding="utf-8",
    )
    print("Generated 4 synthetic fixtures in", HERE)


if __name__ == "__main__":
    main()
