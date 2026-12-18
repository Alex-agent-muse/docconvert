import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from docconvert import convert, pdf_to_text

def test_roundtrip():
    with tempfile.TemporaryDirectory() as d:
        src = Path(d) / "hello.txt"
        src.write_text("Hello docconvert 12345\n")
        pdf = convert(src, "pdf", d)
        assert Path(pdf).exists()
        assert "12345" in pdf_to_text(pdf)

if __name__ == "__main__":
    test_roundtrip()
    print("all tests passed")
