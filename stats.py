def count_words(book):
    if(book != None):
        word_count = len(book.split())
        return word_count

def count_chars(book):
    chars = {}
    for char in book:
        char_lower = char.lower()
        if char_lower not in chars:
            chars[char_lower] = 1
        else:
            chars[char_lower] += 1
    return chars

# A function that takes a dictionary and returns the value of the "num" key
# This is how the `.sort()` method knows how to sort the list of dictionaries
def sort_on(items):
    return items["num"]


def prepare_print(data):
    char_list = []
    for char, count in data.items():
        char_list.append({
            "char": char,
            "num": count
        })
    char_list.sort(reverse=True, key=sort_on)
    return char_list
