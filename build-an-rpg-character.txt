** start of main.py **

full_dot = '●'
empty_dot = '○'

def create_character(name, strength, intelligence, charisma):
    if not isinstance(name, str):
        return "The character name should be a string"
    if len(name) > 10:
        return "The character name is too long"
    if " " in name:
        return "The character name should not contain spaces"
    if not (isinstance(strength, int) and isinstance(intelligence, int) and isinstance(charisma, int)):
        return 'All stats should be integers'
    if (strength < 1 or intelligence < 1 or charisma < 1):
        return 'All stats should be no less than 1'
    if (strength > 4 or intelligence > 4 or charisma > 4):
        return 'All stats should be no more than 4'
    if (strength + intelligence + charisma) != 7:
        return 'The character should start with 7 points'

    s = dots(strength)
    i = dots(intelligence)
    c = dots(charisma)

    return f"{name}\nSTR {s}\nINT {i}\nCHA {c}"

def dots(x):
    dot_list = []
    for i in range(x):
        dot_list.append(full_dot)
    for i in range(10 - x):
        dot_list.append(empty_dot)

    return "".join(dot_list)


** end of main.py **

