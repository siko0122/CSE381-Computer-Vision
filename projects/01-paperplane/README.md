# Paperplane
**Catalog 01 · Automatic Document & ID Scanner**

Turn a skewed page into a flat, high-contrast scan for a field notebook.

![20-second walkthrough of the simulated input and computed output](evidence/demo.gif)

## Measured result
Mean corner error 0.00 px on one page. This result is for the provided synthetic fixture.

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
Canny and Otsu masks provide candidate contours. The largest convex four-corner candidate defines a homography. A local threshold separates ink from paper.

## Use your own input
One upright `photo.jpg` with a visible, contrasting border and the full page inside the photo. Test the catalog target of 30–50 real pages across tilt and lighting. Copy the sample folder structure to `private_captures/`, replace the inputs and run `python main.py --input private_captures --out output/real`. The bundled verifier checks the original sample.

## Limits and next experiment
A shadow with a stronger rectangular outline can win the contour ranking. Page proportions are estimated from visible edges.

Compare the detected corners with four hand-clicked corners. Report mean Euclidean error in pixels by tilt group.

## Reflection after your own trial
Which input failed first, what evidence explained the failure, and what change improved it? Add your own observation before publishing.

Python · OpenCV · NumPy · CSE381/CSE5635 Computer Vision
