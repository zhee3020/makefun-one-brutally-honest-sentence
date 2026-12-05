"""Entry for make.fun bounty: One Brutally Honest Sentence.

Writes exactly one original sentence to /output/entry.txt.
"""
import os

ENTRY = "Being a good person is mostly the quiet habit of choosing the kinder option when nobody will ever know you chose it."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
