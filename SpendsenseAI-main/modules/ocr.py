import easyocr
import cv2
import numpy as np
from PIL import Image

# Load EasyOCR model only once
reader = easyocr.Reader(['en'], gpu=False)


def preprocess_image(uploaded_file):
    """
    Convert uploaded image to grayscale
    and improve OCR accuracy.
    """

    image = Image.open(uploaded_file).convert("RGB")

    image = np.array(image)

    image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    gray = cv2.GaussianBlur(gray, (3,3), 0)

    gray = cv2.equalizeHist(gray)

    return gray


def extract_text(uploaded_file):

    image = preprocess_image(uploaded_file)

    results = reader.readtext(image)

    extracted_text = []

    for result in results:

        text = result[1]

        confidence = result[2]

        if confidence > 0.30:

            extracted_text.append(text)

    return "\n".join(extracted_text)


def extract_multiple(uploaded_files):

    full_text = ""

    for file in uploaded_files:

        full_text += extract_text(file)

        full_text += "\n"

    return full_text.strip()