# Exhibit Lens
**Catalog 12 · AR Museum & Campus Exhibit Guide**

Anchor a different exhibit caption to each known printed museum marker in a video.

![20-second walkthrough of the simulated input and computed output](evidence/demo.gif)

## Measured result
Both exhibits anchored in all 32 frames; median corner residual 0.225 px. This result is for the provided synthetic fixture.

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
An ArUco detector identifies each marker. Calibrated square solvePnP estimates pose. Projected 3D anchor points attach a caption to that pose and its corner reprojection residual is measured.

## Use your own input
Use `clip.avi`, `camera.json` and `config.json`. Print marker 3 or 14, measure the black side in millimetres, set side_mm, and list caption text by marker ID. Record at the calibration resolution. Copy the sample folder structure to `private_captures/`, replace the inputs and run `python main.py --input private_captures --out output/real`. The bundled verifier checks the original sample.

## Limits and next experiment
Motion blur, extreme tilt and cropped borders cause missed IDs. Reprojection residual measures geometric consistency with the detected corners, not independent pose accuracy.

Record different distances and tilts. Report recognized-frame coverage and independently count missed marker frames.

## Calibrate a real camera
Print chessboard.png flat. Count 9 × 6 internal corners and measure one square in millimetres. Capture at least six sharp, differently tilted views at the same resolution, focus and zoom as the scene. Save only board photos in a board_views folder. Replace 20 in this command with your measured square size.

~~~bash
python calibrate.py board_views --square-mm 20 --out private_captures/camera.json
~~~

The sample uses known simulated intrinsics. For a real camera, inspect the reported reprojection RMS and check corners on a fresh view.

## Reflection after your own trial
Which input failed first, what evidence explained the failure, and what change improved it? Add your own observation before publishing.

Python · OpenCV · NumPy · CSE381/CSE5635 Computer Vision
