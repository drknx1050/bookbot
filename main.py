from stats import get_word_count, get_character_count, sort_character_count
import sys

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
        return file_contents

def main(filepath):
    file_contents = get_book_text(filepath)
    word_count = get_word_count(file_contents)
    character_count = get_character_count(file_contents)
    list = sort_character_count(character_count)
    print(f"""
============ BOOKBOT ============
Analyzing book found at {filepath}...
----------- Word Count ----------
Found {word_count} total words
--------- Character Count -------
{list}
============= END ===============""")
    pass

if len(sys.argv) == 2:
    main(sys.argv[1])
else:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)