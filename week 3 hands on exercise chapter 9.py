import re

#!/usr/bin/env python3

def unique_words_from_file(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"File not found: {path}")
        return None
    words = re.findall(r"[A-Za-z']+", text.lower())
    return set(words)

def main():
    path = input("Enter path to text file: ").strip()
    uniq = unique_words_from_file(path)
    if not uniq:
        return
    for w in sorted(uniq):
        print(w)

if __name__ == "__main__":
    main()