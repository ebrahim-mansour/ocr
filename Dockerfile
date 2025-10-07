FROM python:3.11-slim

# Install Tesseract + Arabic + OpenCV dependencies
RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    tesseract-ocr-ara \
    libtesseract-dev \
    poppler-utils \
    python3-opencv \
    && rm -rf /var/lib/apt/lists/*

# Install Python libraries
RUN pip install --no-cache-dir pytesseract pdf2image Pillow numpy

RUN pip install opencv-python

WORKDIR /app

