from stats import count_book

def get_book(book_path:str) -> str: # recibe el libro y lo pasa a string
    with open(book_path) as file:
       file_content = file.read()
    return file_content

def main():
    book = get_book("books/frankenstein.txt")
    words = count_book(book)
    return words
print(main())
