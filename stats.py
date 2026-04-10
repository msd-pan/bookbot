
def get_num_words(content):
    words_array = content.split()
    return len(words_array)

def get_num_characters(content):
    char_count = {}
    lowered_content = content.lower()
    for char in lowered_content:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1

    return char_count

def sort_on(items):
    return items["num"]

def get_sorted_characters(content):
    sorted_list = []
    for char in content:
        sorted_list.append({"char": char, "num": content[char]})

    sorted_list.sort(reverse=True, key=sort_on)

    for item in sorted_list:
        print(f"{item['char']}: {item['num']}")
