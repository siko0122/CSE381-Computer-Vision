# Courtside
**Catalog 06 · Sports Court Line Detector & Top-Down Tactical View**

Recover a rectangular tactical view and plot a manually selected player.

![20-second walkthrough of the simulated input and computed output](evidence/demo.gif)

## Measured result
Mean boundary corner error 3.9 px; player projection within 2% on both axes. This result is for the provided synthetic fixture.

## How to run
In this project folder with Python 3.12, run the following from a terminal on macOS or Linux.

~~~bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
python verify_sample.py
~~~

On Windows, activate the environment with `.venv\Scripts\activate.bat` in Command Prompt. The CLI writes `output/preview.jpg` and `output/results.json`. 

## Method
A white-pixel mask feeds a Hough detector. The convex hull initializes four boundary sides. Supporting segments refine each line. Their intersections map to a 2:1 court template.

## Use your own input
Use `photo.jpg` with four unobstructed white perimeter lines and `config.json` containing an optional player foot point in pixels, e.g. a two-number array or null. Copy the sample folder structure to `private_captures/`, replace the inputs and run `python main.py --input private_captures --out output/real`. The bundled verifier checks the original sample.

## Limits and next experiment
White markings outside the court can change the hull. The 2:1 target fits the demo futsal layout. The output uses normalized court coordinates.

Manually label the four outer corners and measure pixel error. Compare the player foot point against a known court intersection.

## Reflection after your own trial
Which input failed first, what evidence explained the failure, and what change improved it? Add your own observation before publishing.

Python · OpenCV · NumPy · CSE381/CSE5635 Computer Vision
