import re, sys

def readFile(path: str) -> str:
    try:
        with open(path, 'r') as file: return file.read()
    except OSError:
        print('File does not exist')
        sys.exit()



def isNiceStr(string: str) -> bool:
    vowels = len(re.findall('a|e|i|o|u', string)) >= 3
    doubleLetters = len(re.findall('([A-Za-z])\\1', string)) >= 1
    notIn = len(re.findall('ab|cd|pq|xy', string)) == 0
    return vowels and doubleLetters and notIn



def getNumberOfNiceStr(strings: str) -> int:
    split_strings = strings.split('\n')
    niceStr = [isNiceStr(string) for string in split_strings]
    return niceStr.count(True)



def containsAPairOfTwice(string: str) -> bool:
    twices = []
    lens = len(string)
    for idx in range (0, lens):
            if idx + 1 < lens and string.count(string[idx]+string[idx+1]) > 1: return True
    return False



def containsOneWhichRepeatsWithOneBetween(string: str) -> bool:
    lens = len(string)
    for idx in range (0, lens):
        if idx+2 < lens and string[idx] == string[idx+2]: return True
    return False



def getNumberOfNiceStrWithNewRules(strings: str) -> int:
    niceStr = []
    split_strings = strings.split('\n')
    for string in split_strings:
        if containsAPairOfTwice(string) and containsOneWhichRepeatsWithOneBetween(string):
            niceStr.append(string)
    return len(niceStr)

strings = readFile('./Data/Input-5.txt')
numberOfNiceStr = getNumberOfNiceStr(strings)
numberOfNiceStrWithNewrules = getNumberOfNiceStrWithNewRules(strings)



print(
    'Number of nice string : ', numberOfNiceStr,
    '\nNumber of nice string with new rules : ', numberOfNiceStrWithNewrules
)