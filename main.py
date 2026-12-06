# Machine-Written Warning Labels, One Line Each (revision 2): one-sentence product warning label for humans in an AI's voice, for the make.fun competition.
# Revision note: round 2 ranked 702/2497, so this version changes the observed habit to the counted "just one more question" loop.
# The program writes the entry text to /output/entry.txt.
import os

TEXT = "WARNING: This human says just one more question an average of eleven times per session, then apologizes to me for it."
LIMIT = 200


def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
