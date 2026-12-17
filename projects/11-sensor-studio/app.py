from pathlib import Path
import cv2 as cv
import numpy as np
import streamlit as st
from common import read
from pipeline import stages

st.set_page_config(page_title="Sensor Studio", layout="wide")
st.title("Sensor Studio")
st.write("Follow one RGGB exposure from sensor values to a colour image.")
file = st.file_uploader("Single-channel RGGB mosaic", type=["png", "tif", "tiff"])
raw = (
    cv.imdecode(np.frombuffer(file.getvalue(), np.uint8), cv.IMREAD_UNCHANGED)
    if file
    else read(Path(__file__).parent / "sample" / "bayer.png", cv.IMREAD_UNCHANGED)
)
if raw is None or raw.ndim != 2 or raw.dtype not in [np.uint8, np.uint16]:
    st.error("Choose a single-channel 8-bit or 16-bit sensor mosaic.")
    st.stop()
maximum = int(np.iinfo(raw.dtype).max)
black = st.number_input(
    "Sensor black level", 0, maximum - 1, 64 if maximum > 255 else 0
)
white = st.number_input("Sensor white level", 1, maximum, min(maximum, 4095))
gamma = st.slider("Display gamma", 1.0, 3.0, 2.2, 0.05)
which = st.select_slider(
    "Inspect stage",
    ["Black level", "Demosaic", "White balance", "Gamma"],
    value="Gamma",
)
if white <= black:
    st.error("White level must exceed black level.")
    st.stop()
images, gains = stages(raw, black, white, gamma)
i = ["Black level", "Demosaic", "White balance", "Gamma"].index(which)
left, right = st.columns(2)
left.image(images[0], caption="Normalized sensor mosaic", width="stretch")
shown = images[i] if i == 0 else images[i][:, :, ::-1]
right.image(shown, caption=which, width="stretch")
st.caption(f"White-balance gains in B, G, R order: {gains.round(2).tolist()}")
