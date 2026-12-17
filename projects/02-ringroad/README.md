# Ring Road
**Catalog 02 · Ring-Road Lane & Vehicle-Edge Detector**

Overlay an explainable estimate of the two main lane boundaries on a short driving clip.

![20-second walkthrough of the simulated input and computed output](evidence/demo.gif)

## Measured result
Both lanes detected in 36/36 frames. Coverage does not measure lateral error. This result is for the provided synthetic fixture.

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
Blur and Canny reveal edges within a trapezoid. Hough segments are split by direction and image side. Median extrapolation and exponential smoothing suppress jitter.

## Use your own input
One `clip.avi` from a forward-facing fixed camera. The camera should face along the lane. Convert phone video using the command in the main guide. Copy the sample folder structure to `private_captures/`, replace the inputs and run `python main.py --input private_captures --out output/real`. The bundled verifier checks the original sample.

## Limits and next experiment
The trapezoid and straight-line model assume a near-centred camera and a gently curving road. The green lines estimate lane boundaries. Vehicle edges appear in the edge mask without object classification.

Compare day and dusk clips. Mark lane endpoints in selected frames and report endpoint error as well as coverage.

## Reflection after your own trial
Which input failed first, what evidence explained the failure, and what change improved it? Add your own observation before publishing.

Python · OpenCV · NumPy · CSE381/CSE5635 Computer Vision
