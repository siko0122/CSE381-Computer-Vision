# Markroom
**Catalog 05 · Automated Bubble-Sheet Exam Grader**

Turn anonymous photographed answer sheets into a review queue, scores and item facility figures.

![20-second walkthrough of the simulated input and computed output](evidence/demo.gif)

## Measured result
120 / 120 item states matched, including 3 double marks. This result is for the provided synthetic fixture.

## How to run
In this project folder with Python 3.12, run the following from a terminal on macOS or Linux.

~~~bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
python verify_sample.py
~~~

On Windows, activate the environment with `.venv\Scripts\activate.bat` in Command Prompt. The CLI writes `output/preview.jpg` and `output/results.json`. scores.csv contains one anonymous row per sheet. The results JSON includes facility per question. Graded images preserve the review labels.

## Method
Four corner markers register each sheet. Bubbles are located on the printed template and sampled against local paper brightness. Multiple or faint marks enter review. Facility counts blanks as incorrect and excludes unresolved items from its denominator.

## Use your own input
Print `blank-sheet.pdf` without cropping. The sample template has ten A–D items. Save photos as `sheet01.jpg` etc. Place the matching answer-key string in `config.json`. Use invented sheet IDs. The catalog suggests 10–20 volunteer sheets. Copy the sample folder structure to `private_captures/`, replace the inputs and run `python main.py --input private_captures --out output/real`. The bundled verifier checks the original sample.

## Limits and next experiment
Use this template with all four markers visible. Erasures may look like light marks. Confirm review items before finalizing a score. The CSV reports confirmed correct answers while reviews are pending.

Grade each sheet manually before running the program. Compare the A–D, blank and review decisions. Show a case where review prevents a silent marking error.

## Reflection after your own trial
Which input failed first, what evidence explained the failure, and what change improved it? Add your own observation before publishing.

Python · OpenCV · NumPy · CSE381/CSE5635 Computer Vision
