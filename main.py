import sys
from stats import count_words, count_chars, prepare_print

def get_book_text(f_name):
    with open(f_name) as f:
        file_content = f.read()
        return file_content


def main(book_name):
    book = get_book_text(book_name)
    char_stats = prepare_print(count_chars(book))

    print ("============ BOOKBOT ============")
    print (f"Analyzing book found at {book_name}...")
    print ("----------- Word Count ----------")
    print (f"Found {count_words(book)} total words")
    print ("--------- Character Count -------")
    
    for stat in char_stats:
        if stat["char"].isalpha():
            print (f"{stat['char']}: {stat['num']}")


if len(sys.argv) != 2:
    print ("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

main(sys.argv[1])