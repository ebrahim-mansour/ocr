import pytesseract
from pdf2image import convert_from_path
import cv2
import numpy as np

pdf_path = "files/vd.png"
output_path = "out/vd.txt"

def preprocess_image(pil_image):
    # Convert to grayscale
    img = cv2.cvtColor(np.array(pil_image), cv2.COLOR_RGB2GRAY)
    # Apply Otsu thresholding (binarization)
    _, img = cv2.threshold(img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    # Optional: remove noise with median blur
    img = cv2.medianBlur(img, 3)
    return img

# Convert PDF to images
pages = convert_from_path(pdf_path, dpi=300)

text = ""
for i, page in enumerate(pages):
    processed_img = preprocess_image(page)
    page_text = pytesseract.image_to_string(processed_img, lang="ara")
    text += f"\n--- Page {i+1} ---\n{page_text}\n"

# Save OCR results
with open(output_path, "w", encoding="utf-8") as f:
    f.write(text)

print(f"OCR complete ✅ Output saved to {output_path}")

