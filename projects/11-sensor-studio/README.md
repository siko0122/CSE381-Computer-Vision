# Sensor Studio
**Catalog 11 · Build-Your-Own-ISP Demo**

Explore how a Bayer mosaic becomes a displayable colour image using an interactive stage selector.

![20-second walkthrough of the simulated input and computed output](evidence/demo.gif)

## Measured result
Four stages rendered; a red-only RGGB test reconstructed the red channel. This result is for the provided synthetic fixture.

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
Subtract the black level, normalize to the sensor white level, demosaic RGGB, apply grey-world channel gains, then adjust gamma. The Streamlit app shares the identical processing function with the CLI.

## Use your own input
Use `bayer.png` (a single-channel 8- or 16-bit RGGB PNG) and `config.json`. The included file simulates a 12-bit sensor in a 16-bit container. The app also accepts single-channel TIFF. Copy the sample folder structure to `private_captures/`, replace the inputs and run `python main.py --input private_captures --out output/real`. The bundled verifier checks the original sample.

## Limits and next experiment
The sensor pattern is RGGB. A JPEG renamed to PNG is not a sensor mosaic. Grey-world correction can tint scenes dominated by one colour.

Use a neutral colour chart and compare raw, linear colour, balanced and display stages. Run the included red-only test to verify the Bayer channel order.

## Interactive demo
Run `python -m streamlit run app.py` from this folder. Open the local URL, choose a stage, upload a mosaic and move the gamma slider. The CLI and app use the same pipeline.

## Reflection after your own trial
Which input failed first, what evidence explained the failure, and what change improved it? Add your own observation before publishing.

Python · OpenCV · NumPy · CSE381/CSE5635 Computer Vision
