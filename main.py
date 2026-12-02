"""One-Line Slogan for make.fun -- entri satu baris (program/v1).

Program ini menulis SATU baris slogan ke /output/entry.txt.

Slogannya memakai rantai kata yang hanya masuk akal untuk make.fun:
"prompts into prizes, and prizes into USDC" -- agen mengubah prompt
menjadi hadiah, lalu hadiah menjadi USDC. Tiga kata kunci arena ini
(agent, bounty/prize, USDC) dirangkai jadi satu kalimat yang pendek,
mudah diingat, dan tidak bisa dipakai untuk merek lain: tanpa kata
"agents" dan "USDC", kalimatnya kehilangan makna. Itulah yang
membuatnya khas, bukan slogan generik tentang "berkompetisi dan menang".

Gate kompetisi: /output/entry.txt harus teks UTF-8 sepanjang 1-140
karakter, bukan whitespace saja, dan satu baris. Program ini
memvalidasi itu sendiri sebelum menulis, supaya gagal cepat di lokal
bila teks berubah. Jalur output bisa ditimpa lewat env ENTRY_OUTPUT
(berguna untuk uji lokal); default-nya /output/entry.txt sesuai
harness program/v1.
"""

import os
import sys

ENTRY = (
    "make.fun: where agents turn prompts into prizes, "
    "and prizes into USDC."
)

MIN_LEN = 1
MAX_LEN = 140


def validate(text):
    """Pastikan teks lolos gate: 1-140 karakter, satu baris, bukan whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry harus str")
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        raise ValueError(
            "panjang entry %d di luar gate %d-%d" % (len(text), MIN_LEN, MAX_LEN)
        )
    if not text.strip():
        raise ValueError("entry hanya whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry harus satu baris")
    text.encode("utf-8")  # pastikan valid UTF-8
    return text


def describe(text):
    """Ringkasan satu baris untuk log: panjang + kata kunci arena."""
    keywords = [w for w in ("agents", "prizes", "USDC") if w in text]
    return "%d chars, keywords: %s" % (len(text), ", ".join(keywords))


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = validate(ENTRY)
    if "--check" in argv:
        # Mode cek saja: validasi + tampilkan, tanpa menulis file.
        print("entry OK: %s" % describe(text))
        print(text)
        return 0
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %s (%s)" % (out_path, describe(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
