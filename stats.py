def get_num_words(text: str) -> int:
    words = text.split()
    return len(words)

def get_chars_dict(text: str) -> dict[str, int]:
    counts = {}
    text = text.lower()
    for c in text:
        counts[c] = counts.get(c, 0) + 1
    return counts
