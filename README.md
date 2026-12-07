# Violet Tools — Free Synthetic Preflight Test Samples & Minimal CLI Checkers

[![License: MIT](https://img.shields.io/badge/License-MIT-purple.svg)](LICENSE)

Minimal, **zero-dependency** synthetic test fixtures and offline Python preflight checkers for common creator, publishing, e-learning, and post-production delivery errors.

> **100% Privacy-First**: All scripts here run completely offline. Prefer checking files in your browser with **0 bytes uploaded**? Use the free client-side tools at **[violet-tools.pages.dev](https://violet-tools.pages.dev/)**.

---

## Included Free Offline Checkers & Synthetic Fixtures

| Workflow | Common Rejection Error Caught | Free Browser Tool (0 Upload) | CLI Command |
| :--- | :--- | :--- | :--- |
| **SCORM 1.2 / 2004 LMS ZIP** | `imsmanifest.xml not found in root`, `__MACOSX` junk, missing `<file href>` | [SCORM ZIP Preflight](https://violet-tools.pages.dev/check-scorm-zip/) | `python cli/quick_check.py scorm samples/faulty_scorm.zip` |
| **Premiere -> DaVinci Resolve XML** | Dropped Time Remapping / speed ramps, mixed FPS, `50.04fps` VFR drift | [Resolve XML Preflight](https://violet-tools.pages.dev/check-resolve-xml/) | `python cli/quick_check.py xml samples/faulty_premiere.xml` |
| **Gmail 102 KB Email HTML** | Gmail 102 KB clipping, Base64 image bloat, stripped `<script>` tags | [Gmail 102 KB Checker](https://violet-tools.pages.dev/check-email-html-102kb/) | `python cli/quick_check.py email samples/bloated_email.html` |

---

## Quick Start (Python 3.10+, Standard Library Only)

```bash
# 1. Generate synthetic valid + faulty test fixtures locally
python samples/generate_samples.py

# 2. Run offline preflight checks on the faulty fixtures
python cli/quick_check.py scorm samples/faulty_scorm.zip
python cli/quick_check.py xml samples/faulty_premiere.xml
python cli/quick_check.py email samples/bloated_email.html
```

---

## More Free Browser-Local Preflight Tools (0 Bytes Uploaded)

- **Print & Cut PDF (`CutContour` Spot Color / Overprint)**: https://violet-tools.pages.dev/check-cutcontour-pdf/
- **InDesign EPUB Scrub & Preflight (`RSC-005` / Apple Books 5.6 MP)**: https://violet-tools.pages.dev/clean-indesign-epub/
- **Canvas & Blackboard QTI ZIP Checker**: https://violet-tools.pages.dev/check-qti-zip/
- **Word DOCX -> Kindle Create / KDP Preflight**: https://violet-tools.pages.dev/clean-docx-manuscript/
- **CNC / 3D Print Farm G-code Safety Checker**: https://violet-tools.pages.dev/check-gcode-safety/
- **Full Directory (20 Free Browser Checkers + 17 Guides)**: https://violet-tools.pages.dev/

*Note: These checkers validate deterministic file/archive structure locally. Final acceptance also depends on your target platform, LMS, RIP, or email service provider.*

## License

MIT License — see [LICENSE](LICENSE).
