import re
import unicodedata


def clean(text):
    # Unicode normalization, so the same Tamil letter is always stored the same way
    text = unicodedata.normalize("NFC", text)
    # Bullet symbols left behind by OCR
    text = re.sub(r"[•■◆]", "", text)
    # Tidy spaces but keep line breaks: the chunker finds questions at the start of a line
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r" ?\n ?", "\n", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"


if __name__ == "__main__":
    with open("tamil_extracted.txt", encoding="utf-8") as f:
        text = clean(f.read())
    with open("tamil_cleaned.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print("Cleaned Tamil text saved to tamil_cleaned.txt")
