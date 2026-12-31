
from stats import count_book, lowercase_characters, chars_dict_to_sorted_list
import sys

def get_book(book_path:str) -> str: # recibe el libro y lo pasa a string
    with open(book_path) as file:
       file_content = file.read()
    return file_content

def print_report(book_path:str, word_count:str, sorted_list:list[tuple[str, int]]):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count -----------")
    print(f"Found {word_count}")
    print("--------- Character count ---------")

    for character, appearings in sorted_list:
        if character.isalpha():
            print(f"{character}: {appearings}")


    print("============== END ==============")


def main():

    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        return sys.exit(1)
    else:
        book_path = sys.argv[1]
        book_text = get_book(book_path)
        word_count = count_book(book_text)
        lowerCase_words = lowercase_characters(book_text)
        sorted_list = chars_dict_to_sorted_list(lowerCase_words)
        print_report(book_path, word_count, sorted_list)


main()
