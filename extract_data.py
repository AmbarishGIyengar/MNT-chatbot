import os

import pytesseract
from pdf2image import convert_from_path

PDF = "MNT_Free_IAS_UPSC_FAQ_Tamil - Draft.pdf"

# Only needed when Tesseract and Poppler are not on the PATH, which is common on Windows
if os.getenv("TESSERACT_CMD"):
    pytesseract.pytesseract.tesseract_cmd = os.environ["TESSERACT_CMD"]

images = convert_from_path(PDF, dpi=300, poppler_path=os.getenv("POPPLER_PATH"))

full_text = ""
for img in images:
    img = img.convert("L")  # grayscale helps OCR
    full_text += pytesseract.image_to_string(img, lang="tam") + "\n"

with open("tamil_extracted.txt", "w", encoding="utf-8") as f:
    f.write(full_text)

print("Tamil text saved to tamil_extracted.txt")
