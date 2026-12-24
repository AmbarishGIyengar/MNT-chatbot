# MNT Tamil RAG: ingestion and retrieval

Turns a scanned Tamil PDF (UPSC exam FAQs for the Manithaneyam Free IAS Academy) into a collection you can search by meaning. This is the retrieval half of a RAG chatbot; it finds the right passages and does not generate answers.

## Pipeline

| Step | Script | Output |
|---|---|---|
| 1. Read the scanned pages with OCR | `extract_data.py` | `tamil_extracted.txt` |
| 2. Normalize Unicode and tidy the text | `cleaned_data.py` | `tamil_cleaned.txt` |
| 3. Split into one chunk per question, without duplicates | `chunked_data.py` | `tamil_chunks.json` |
| 4. Embed the chunks and build the index | `embed_faiss.py` | `tamil_faiss.index`, `tamil_chunks_lookup.json` |
| 5. Search | `search_faiss.py` | The 3 closest chunks |

The embedding model is `paraphrase-multilingual-MiniLM-L12-v2`, and the index is a FAISS inner-product index on normalized vectors, which is the same as cosine similarity.

## Run it

```bash
pip install -r requirements.txt
```

`tamil_extracted.txt` is included, so you can start at step 2:

```bash
python cleaned_data.py
python chunked_data.py
python embed_faiss.py
python search_faiss.py "UPSC தேர்வு என்றால் என்ன?"
```

To redo the OCR in step 1, also install [Tesseract](https://github.com/tesseract-ocr/tesseract) with the Tamil (`tam`) language pack, and Poppler. If they are not on your PATH, set `TESSERACT_CMD` to the Tesseract program and `POPPLER_PATH` to Poppler's `bin` folder.

## Limits

The OCR makes mistakes in some Tamil words. Two copies of a question that were read differently both stay in the collection.

## Tests

```bash
pip install pytest
pytest
```

## Contributors

Faiza Liyaqat and Ambarish G Iyengar
