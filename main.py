import sys
from stats import get_num_words, get_chars_dict

def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    text = get_book_text(book_path)
    num_words = get_num_words(text)
    chars_dict = get_chars_dict(text)

    print_report(book_path, num_words, chars_dict)

def get_count(item: tuple) -> int:
    return item[1]

def print_report(path: str, word_count: int, chars_dict: dict[str, int]) -> None:
    header = "============ BOOKBOT ============"
    section1 = "----------- Word Count ----------"
    section2 = "--------- Character Count -------"
    header2 = "============= END ==============="
    sorted_chars = sorted(chars_dict.items(), key=get_count, reverse=True)
    print(header)
    print(f"Analyzing book found at {path}...")
    print(section1)
    print(f"Found {word_count} total words")
    print(section2)
    
    for letter, val in sorted_chars:
        if letter.isalpha():
            print(f"{letter}: {val}")

    print(header2)    
    

    
    
def get_book_text(path: str) -> str:
    with open(path) as f:
        return f.read()
    
main()
    
