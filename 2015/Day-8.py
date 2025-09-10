import re, sys

def readFile(path: str) -> str:
    try:
        with open(path, 'r') as file: return file.read()
    except OSError:
        print('File does not exist')
        sys.exit()



def getTotalLen(lst: str) -> int:
    # Compte les caractères totaux dans le code (garde tout sauf '\n')
    return len(lst.replace('\n', ''))



def getTotalCharactersInMemory(lst: str) -> int:
    total = 0
    split_list = lst.split('\n')
    for elem in split_list:
        elem = re.sub(r'\\x[0-9a-fA-F]{2}', '-', elem)
        elem = re.sub(r'\\.', '-', elem)
        total += len(elem) - 2
    return total



def getTotalCharactersWithEncode(lst: list) -> int:
    total = 0
    split_list = lst.split('\n')
    for elem in split_list:
        elem = elem.replace('\\', '\\\\').replace('"', '\\"')
        total += len(elem) + 2
    return total



lst = readFile('./Data/Input-8.txt')
lenght = getTotalLen(lst)

memory = getTotalCharactersInMemory(lst)
encoded = getTotalCharactersWithEncode(lst)

print(
    "Lenght minus number of characters in memory : ", lenght - memory,
    "\nNumber of characters encoded minux lenght : ", encoded - lenght
)