# Campus Panorama
**Catalog 03 · Landmark & Campus Panorama Stitcher**

Join a sequence of overlapping campus views into one wide scene.

![20-second walkthrough of the simulated input and computed output](evidence/demo.gif)

## Measured result
Three views stitched; pairwise RANSAC inliers: 322, 319. This result is for the provided synthetic fixture.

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
SIFT descriptors are ratio-tested between neighbours. RANSAC estimates each homography. Warps are accumulated in the first view's coordinates and feathered by distance from image edges.

## Use your own input
At least three `view01.jpg`, `view02.jpg`, … in left-to-right order, with about 40% overlap. Rotate around a fixed camera centre and lock exposure. Copy the sample folder structure to `private_captures/`, replace the inputs and run `python main.py --input private_captures --out output/real`. The bundled verifier checks the original sample.

## Limits and next experiment
Repeated windows can produce misleading matches. Foreground parallax can double people and nearby railings.

Compare the inlier ratio on a textured wall and repetitive windows. Include a crop of a difficult seam.

## Reflection after your own trial
Which input failed first, what evidence explained the failure, and what change improved it? Add your own observation before publishing.

Python · OpenCV · NumPy · CSE381/CSE5635 Computer Vision
