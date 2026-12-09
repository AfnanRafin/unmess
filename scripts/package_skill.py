"""Build a portable ZIP containing the Unmess skill and its license."""

import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "unmess"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / ".dist" / "unmess.zip")
    output = parser.parse_args().output
    output.parent.mkdir(parents=True, exist_ok=True)

    files = [SKILL / "SKILL.md", ROOT / "LICENSE"]
    for folder in ("agents", "references", "scripts"):
        files.extend(sorted(
            path for path in (SKILL / folder).glob("*")
            if path.is_file() and path.suffix in {".md", ".py", ".yaml"}
        ))

    with ZipFile(output, "w", compression=ZIP_DEFLATED) as archive:
        for path in files:
            relative = path.relative_to(SKILL) if path.is_relative_to(SKILL) else path.name
            archive.write(path, Path("unmess") / relative)
    print(output)


if __name__ == "__main__":
    main()
