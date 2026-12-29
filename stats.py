def count_book(text_as_string:str): # recibe el texto del libro ya pasado por get_book y retorna el numero de palabras
    book_words = text_as_string.split()
    num_words = len(book_words)
    return f"Found {num_words} total words"
