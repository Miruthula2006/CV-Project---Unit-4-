import streamlit as st
import cv2
import numpy as np
from PIL import Image

st.title("Smart QR Code Scanner and Object Boundary Detection")

st.write("Upload an image containing a QR code.")

uploaded_file = st.file_uploader("Choose an image", type=["png","jpg","jpeg"])

if uploaded_file is not None:

    image = Image.open(uploaded_file)
    image_np = np.array(image)

    qr_detector = cv2.QRCodeDetector()

    data, bbox, _ = qr_detector.detectAndDecode(image_np)

    if bbox is not None:
        bbox = bbox.astype(int)

        for i in range(len(bbox[0])):
            cv2.line(image_np,
                     tuple(bbox[0][i]),
                     tuple(bbox[0][(i+1) % len(bbox[0])]),
                     (0,255,0),
                     3)

        st.image(image_np, caption="Detected QR Code")

        if data:
            st.success(f"Decoded Data: {data}")
        else:
            st.warning("QR Code detected but no data found")

    else:
        st.error("No QR Code detected")
