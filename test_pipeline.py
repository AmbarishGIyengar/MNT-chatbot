import json

from chunked_data import chunk
from cleaned_data import clean


def test_three_digit_numbers_start_their_own_chunk():
    # The PDF numbers its questions 09, 010, 011
    text = clean("Title\n09.Q nine\nA nine\n010. Q ten\nA ten\n")
    assert chunk(text) == ["09. Q nine\nA nine", "10. Q ten\nA ten"]


def test_repeated_questions_are_dropped():
    assert chunk("01. same\n02. same\n03. other\n") == ["01. same", "03. other"]


def test_cleaning_keeps_line_breaks():
    assert clean("•  a   b \n\n\n\n c") == "a b\n\nc\n"


def test_committed_chunks_match_the_code():
    with open("tamil_extracted.txt", encoding="utf-8") as f:
        chunks = chunk(clean(f.read()))
    with open("tamil_chunks.json", encoding="utf-8") as f:
        assert json.load(f) == chunks
    numbers = [c[:3] for c in chunks]
    assert len(numbers) == len(set(numbers)) == 24
