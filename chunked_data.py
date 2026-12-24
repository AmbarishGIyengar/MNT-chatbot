import json
import re

# A question starts a line with its number: "01." to "09.", then "010." onwards in this PDF
QUESTION = re.compile(r"^\s*(\d{2,3})\.", re.MULTILINE)


def chunk(text):
    """Return one "NN. question + answer" chunk per question, without duplicates."""
    # Text before the first number is the title, so it is dropped
    _, *parts = QUESTION.split(text)
    chunks, seen = [], set()
    for number, body in zip(parts[::2], parts[1::2]):
        body = body.strip()
        if body and body not in seen:
            seen.add(body)
            chunks.append(f"{int(number):02d}. {body}")
    return chunks


if __name__ == "__main__":
    with open("tamil_cleaned.txt", encoding="utf-8") as f:
        chunks = chunk(f.read())
    with open("tamil_chunks.json", "w", encoding="utf-8") as f:
        json.dump(chunks, f, ensure_ascii=False, indent=2)
    print(f"Created {len(chunks)} chunks")
