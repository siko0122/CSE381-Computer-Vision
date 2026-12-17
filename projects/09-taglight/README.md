# Taglight
**Catalog 09 · Pilgrim ID & Luggage-Tag Rectifier**

Flatten a demonstration travel label and reduce uneven illumination before reading it.

![20-second walkthrough of the simulated input and computed output](evidence/demo.gif)

## Measured result
Spread of tile medians fell from 40.5 to 5.15 grey levels on one tag. This result is for the provided synthetic fixture.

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
A boundary homography rectifies the tag. Grey-world channel gains reduce colour cast. Local illumination division and CLAHE enhance text contrast.

## Use your own input
Use `photo.jpg` with a complete upright tag in view. Use fictional text and a dark contrasting background. Photograph the same tag in sun, shade and mixed light. Copy the sample folder structure to `private_captures/`, replace the inputs and run `python main.py --input private_captures --out output/real`. The bundled verifier checks the original sample.

## Limits and next experiment
The tile-median metric measures brightness uniformity. It cannot tell whether every character is readable. Clipped highlights destroy information.

Transcribe the printed text and count reading or OCR mistakes before and after correction under each lighting condition.

## Reflection after your own trial
Which input failed first, what evidence explained the failure, and what change improved it? Add your own observation before publishing.

Python · OpenCV · NumPy · CSE381/CSE5635 Computer Vision
