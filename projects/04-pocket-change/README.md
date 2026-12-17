# Pocket Change
**Catalog 04 · Egyptian Currency Coin Counter & Sorter**

Estimate the value of separated Egyptian coin types using their physical diameters.

![20-second walkthrough of the simulated input and computed output](evidence/demo.gif)

## Measured result
6 coins classified; total 3.50 EGP matched the reference. This result is for the provided synthetic fixture.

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
An in-plane square sets pixels per millimetre. A blurred image feeds Hough circle voting. Each diameter is matched to the nearest configured coin type within tolerance.

## Use your own input
Supply a straight overhead `photo.jpg` and `config.json`. Enter the four square corners in cyclic pixel order, the measured side length, denomination sizes and values in piastres. Include separated coins in the same plane. Copy the sample folder structure to `private_captures/`, replace the inputs and run `python main.py --input private_captures --out output/real`. The bundled verifier checks the original sample.

## Limits and next experiment
Different coin issues can share a diameter. This preset covers selected 21, 23 and 25 mm issues only. Unknown sizes are flagged. An oblique view distorts the scale.

Photograph manually counted arrangements and record per-type confusion and absolute error in total value. Measure the physical coins used.

## Diameter references
The configurable preset uses Numista entries for the [21 mm 25 piastres](https://en.numista.com/13799), [23 mm small magnetic 50 piastres](https://en.numista.com/9329) and [25 mm magnetic pound](https://en.numista.com/26558). Verify the exact issue before assigning value using diameter alone.

## Reflection after your own trial
Which input failed first, what evidence explained the failure, and what change improved it? Add your own observation before publishing.

Python · OpenCV · NumPy · CSE381/CSE5635 Computer Vision
