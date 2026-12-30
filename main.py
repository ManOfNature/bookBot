from stats import count_book, lowercase_characters, chars_dict_to_sorted_list

def get_book(book_path:str) -> str: # recibe el libro y lo pasa a string
    with open(book_path) as file:
       file_content = file.read()
    return file_content

def main():
    book = get_book("books/frankenstein.txt")
    lowercase = lowercase_characters(book)
    ordered_words = chars_dict_to_sorted_list(lowercase)
    words = count_book(book)
    return words, ordered_words

print(main())
