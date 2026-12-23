"""Detect known historical prescription material in a software archive."""

from fnmatch import fnmatchcase
from zipfile import ZipFile


RESTRICTED_PATHS = (
    "docs/BCOLBD/Whitepaper/rendered-pages/*",
    "tests/benchmarks/prelabels/*",
    "tests/benchmarks/provider_cache/*",
    "tests/benchmarks/cache/ocr/*",
    "tests/benchmarks/datasets/gpt_vision_drafts*.jsonl",
    "tests/benchmarks/datasets/ocr_corpus_manifest.json",
    "tests/benchmarks/provider_manifest.json",
    "tests/benchmarks/reports/current/prelabels_*.log",
    "docs/softwarex/imagesui/*",
    "docs/softwarex/generated/dashboard_capture_receipt.json",
    "docs/softwarex/figures-ui/ui_mobile_history.png",
    "docs/softwarex/figures-ui/ui_prescription.png",
)


def restricted_member_count(archive: ZipFile) -> int:
    count = 0
    for member in archive.infolist():
        if member.is_dir():
            continue
        relative = member.filename.partition("/")[2]
        if any(fnmatchcase(relative, pattern) for pattern in RESTRICTED_PATHS):
            count += 1
    return count
