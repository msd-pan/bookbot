import sys
from stats import get_num_words, get_num_characters, get_sorted_characters

def get_book_text(path_to_file):
    print(f'Analyzing book found at {path_to_file}...')
    with open(path_to_file, encoding="utf-8") as f:
        file_contents = f.read()
    return file_contents


def main():
    print('============ BOOKBOT ============')

    if len(sys.argv) < 2:
        print('Usage: python3 main.py <path_to_book>')
        sys.exit(1)
    else:
        book_contents = get_book_text(sys.argv[1])
    print('----------- Word Count ----------')
    print(f'Found {get_num_words(book_contents)} total words')
    print('--------- Character Count -------')
    char_num_dic = get_num_characters(book_contents)
    get_sorted_characters(char_num_dic)
    print('============= END ===============')
main()
