# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Package exercise directories for MkDocs. Run with uv run tools/package_exercises.py."""

from pathlib import Path
from shutil import make_archive
from tempfile import TemporaryDirectory


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    downloads = root / "docs" / "do-pobrania"

    for exercise in sorted((root / "cwiczenia").glob("*/")):
        downloads.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=downloads) as temporary_dir:
            archive = make_archive(
                str(Path(temporary_dir) / exercise.name),
                "zip",
                root_dir=exercise.parent,
                base_dir=exercise.name,
            )
            Path(archive).replace(downloads / f"{exercise.name}.zip")
        print(f"Packaged {exercise.name}.zip")


if __name__ == "__main__":
    main()
