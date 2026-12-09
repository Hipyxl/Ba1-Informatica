def convert(number:str) -> int:
    laatste_cijfer = ord(number[-1]) - ord("0")
    if len(number) == 1:
        return laatste_cijfer
    return convert(number[:-1]) * 10 + laatste_cijfer