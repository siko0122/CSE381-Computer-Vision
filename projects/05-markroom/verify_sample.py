"""Check outputs from the bundled sample only. Run main.py first."""

from pathlib import Path
import json
import sys
import csv

here = Path(__file__).resolve().parent
output = Path(sys.argv[1]) if len(sys.argv) > 1 else here / "output"
r = json.loads((output / "results.json").read_text())
truth = json.loads((here / "sample/truth.json").read_text())
rows = list(csv.reader((output / "scores.csv").open()))[1:]
assert len(rows) == len(truth)
for row in rows:
    assert row[3:] == truth[row[0]]
key = json.loads((here / "sample/config.json").read_text())["key"]
for i, item in enumerate(r["items"]):
    labels = [v[i] for v in truth.values()]
    assert item["facility"] == round(
        labels.count(key[i]) / (len(labels) - labels.count("review")), 3
    )
print(
    f"{sum(len(v) for v in truth.values())} / {sum(len(v) for v in truth.values())} item states matched, including {r['marked_for_review']} double marks."
)
