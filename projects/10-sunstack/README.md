# Sunstack
**Catalog 10 · Multi-Exposure HDR Fusion for Harsh Desert Lighting**

Recover intensity detail from a bracketed static scene with strong sun and shadow.

![20-second walkthrough of the simulated input and computed output](evidence/demo.gif)

## Measured result
206,155 clipped middle-exposure channel samples had a usable alternate exposure. This result is for the provided synthetic fixture.

## How to run
In this project folder with Python 3.12, run the following from a terminal on macOS or Linux.

~~~bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
python verify_sample.py
~~~

On Windows, activate the environment with `.venv\Scripts\activate.bat` in Command Prompt. The CLI writes `output/preview.jpg` and `output/results.json`. radiance.npy stores the linear floating-point estimate before display tone mapping.

## Method
Invert the assumed camera gamma, divide by exposure duration and merge with midtone weights. A luminance-based global tone map compresses radiance for display.

## Use your own input
Supply 3–5 aligned same-size images and list their filenames and actual shutter times in seconds in `config.json`. Lock ISO, aperture, focus and white balance. Set the assumed encoding gamma. Copy the sample folder structure to `private_captures/`, replace the inputs and run `python main.py --input private_captures --out output/real`. The bundled verifier checks the original sample.

## Limits and next experiment
This model assumes a gamma-encoded input and a static aligned camera. Moving objects may ghost and smartphone HDR processing changes the response curve.

Inspect the same shadow and highlight crops in the middle exposure and fused result. Count clipped channel samples for which another exposure has usable data.

## Reflection after your own trial
Which input failed first, what evidence explained the failure, and what change improved it? Add your own observation before publishing.

Python · OpenCV · NumPy · CSE381/CSE5635 Computer Vision
