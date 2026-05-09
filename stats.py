def get_word_count(file_contents):
    return len(file_contents.split())

def get_character_count(file_contents):
    dict = {}
    for character in list(file_contents):
        if character.lower() in dict and character.lower().isalpha():
            dict[character.lower()] += 1
        elif character.lower() not in dict and character.lower().isalpha():
            dict[character.lower()] = 1
    return dict

def sort_character_count(character_count):
    list = []
    string = []
    for key in character_count:
        list.append({"char": key, "num": character_count[key]})
    list.sort(reverse=True, key=sort_on)
    for n in range (0, len(list) - 1):
        string.append(f"{list[n]["char"]}: {list[n]["num"]}")
    return """
""".join(string)

def sort_on(list):
    return list["num"]