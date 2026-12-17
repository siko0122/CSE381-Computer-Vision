"""Run a single project from its own folder or from an absolute path."""

import argparse
import json
from pathlib import Path

import cv2
from pipeline import process

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=process.__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        default=ROOT / "sample",
        help="Capture folder in the README format",
    )
    parser.add_argument("--out", type=Path, default=ROOT / "output")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    try:
        metrics = process(args.input, args.out)
    except (ValueError, OSError, cv2.error, KeyError) as error:
        parser.exit(2, f"Input error: {error}\n")
    report = json.dumps(metrics, indent=2, allow_nan=False)
    (args.out / "results.json").write_text(report + "\n", encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
