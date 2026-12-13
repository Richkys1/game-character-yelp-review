"""One-line Yelp review written by a video game character about its player."""

import os

LINE = (
    "★★☆☆☆ Died to the same spike pit 47 times, blamed the controller, "
    "then left me standing in it overnight. The spikes know my name now. "
    "Would not be controlled again."
)


def validate(text: str) -> str:
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main() -> None:
    text = validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
