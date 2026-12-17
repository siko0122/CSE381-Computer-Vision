# Harvest Ruler
**Catalog 08 · Photogrammetric Fruit & Produce Sizer**

Measure the projected major and minor dimensions of produce using a printed reference.

![20-second walkthrough of the simulated input and computed output](evidence/demo.gif)

## Measured result
Mean absolute axis error 0.20 mm across six simulated dimensions. This result is for the provided synthetic fixture.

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
Undistort, detect the ArUco square and map its plane into millimetres. Otsu segmentation on saturation isolates colourful produce. Fit a rotated rectangle to each projected contour.

## Use your own input
Use `photo.jpg`, `camera.json`, and `config.json`. Print `marker-8.png`, measure the black square itself and set marker_mm. Lay a marker and separated produce on a neutral mat. Copy the sample folder structure to `private_captures/`, replace the inputs and run `python main.py --input private_captures --out output/real`. The bundled verifier checks the original sample.

## Limits and next experiment
Raised produce introduces perspective error because its silhouette is above the marker plane. Touching fruit may merge. The output is projected size.

Use calipers or a ruler for independent axis measurements. Report mean absolute error per axis on held-out examples and record the camera height.

## Calibrate a real camera
Print chessboard.png flat. Count 9 × 6 internal corners and measure one square in millimetres. Capture at least six sharp, differently tilted views at the same resolution, focus and zoom as the scene. Save only board photos in a board_views folder. Replace 20 in this command with your measured square size.

~~~bash
python calibrate.py board_views --square-mm 20 --out private_captures/camera.json
~~~

The sample uses known simulated intrinsics. For a real camera, inspect the reported reprojection RMS and check corners on a fresh view.

## Reflection after your own trial
Which input failed first, what evidence explained the failure, and what change improved it? Add your own observation before publishing.

Python · OpenCV · NumPy · CSE381/CSE5635 Computer Vision
