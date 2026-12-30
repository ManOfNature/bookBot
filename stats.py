
def count_book(text_as_string:str): # recibe el texto del libro ya pasado por get_book y retorna el numero de palabras
    book_words = text_as_string.split()
    num_words = len(book_words)
    return f"Found {num_words} total words"

def lowercase_characters(text_as_string:str) -> dict[str, int]:
    words_symbols ={}
    for character in text_as_string:
        char = character.lower()
        if char in words_symbols:
            words_symbols[char]+= 1
        else:
            words_symbols[char] = 1
    return words_symbols

def sort_on(char_count:tuple[str, int]) -> int:
    return char_count[1]

def chars_dict_to_sorted_list(lowercase_characters_output:dict[str, int]) -> list[tuple[str, int]]:
    list_of_tuples = []
    for i in lowercase_characters_output:
        tupla_desordenada = (i, lowercase_characters_output[i])
        list_of_tuples.append(tupla_desordenada)
    sorted_list = sorted(list_of_tuples, reverse=True, key=sort_on)
    return sorted_list
