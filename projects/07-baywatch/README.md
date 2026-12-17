# Baywatch
**Catalog 07 · Smart Parking Occupancy Counter**

Report which parking bays appear occupied and export a per-frame occupancy log.

![20-second walkthrough of the simulated input and computed output](evidence/demo.gif)

## Measured result
318/320 bay-frame states matched (99.4%). This result is for the provided synthetic fixture.

## How to run
In this project folder with Python 3.12, run the following from a terminal on macOS or Linux.

~~~bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
python verify_sample.py
~~~

On Windows, activate the environment with `.venv\Scripts\activate.bat` in Command Prompt. The CLI writes `output/preview.jpg` and `output/results.json`. occupancy.csv contains one row per frame and one column per bay.

## Method
Rectify lens distortion, then measure Canny edge density inside eroded bay polygons. Smooth scores over time before thresholding them into occupied or free states.

## Use your own input
Use `clip.avi`, `camera.json` and `config.json`. Mark polygon vertices on an undistorted frame. Set edge_fraction using representative empty and occupied bays from a separate calibration clip. Copy the sample folder structure to `private_captures/`, replace the inputs and run `python main.py --input private_captures --out output/real`. The bundled verifier checks the original sample.

## Limits and next experiment
Plain vehicles, strong shadows and textured asphalt can defeat edge density. The camera must stay fixed. Smoothing can delay a transition.

Annotate sampled bay states throughout a separate clip. Report per-bay accuracy and transition lag; use the CSV to plot occupancy through time.

## Calibrate a real camera
Print chessboard.png flat. Count 9 × 6 internal corners and measure one square in millimetres. Capture at least six sharp, differently tilted views at the same resolution, focus and zoom as the scene. Save only board photos in a board_views folder. Replace 20 in this command with your measured square size.

~~~bash
python calibrate.py board_views --square-mm 20 --out private_captures/camera.json
~~~

The sample uses known simulated intrinsics. For a real camera, inspect the reported reprojection RMS and check corners on a fresh view.

## Reflection after your own trial
Which input failed first, what evidence explained the failure, and what change improved it? Add your own observation before publishing.

Python · OpenCV · NumPy · CSE381/CSE5635 Computer Vision
