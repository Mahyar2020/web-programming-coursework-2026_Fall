"""Keep the student-facing PDF copies in sync with their build outputs."""

from filecmp import cmp
from pathlib import Path
from shutil import copyfile
from tempfile import NamedTemporaryFile


DISTRIBUTION_DIR = Path(__file__).resolve().parent.parent / "course-book"


def refresh_distribution_copy(pdf: Path) -> None:
    DISTRIBUTION_DIR.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=DISTRIBUTION_DIR, suffix=".tmp", delete=False) as staging:
        temporary = Path(staging.name)
    try:
        copyfile(pdf, temporary)
        temporary.replace(DISTRIBUTION_DIR / pdf.name)
    finally:
        temporary.unlink(missing_ok=True)


def verify_distribution_copy(pdf: Path) -> None:
    copy = DISTRIBUTION_DIR / pdf.name
    if not copy.is_file() or not cmp(pdf, copy, shallow=False):
        raise SystemExit(f"Distribution PDF is missing or differs from its build output: {copy}")
