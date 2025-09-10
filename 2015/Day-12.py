import json, re, sys

def readFile(path: str) -> str:
    try:
        with open(path, 'r') as file:
            return file.read()
    except OSError:
        print('File does not exist')
        sys.exit()



def getSum(data) -> int:
    numbers = re.findall('-?\d+', data) # renvoyer tous les chiffres
    _sum = 0
    for number in numbers: _sum += int(number)
    return _sum



def getSumWithoutRed(obj):
    if isinstance(obj, int): return obj
    if isinstance(obj, list): return sum(getSumWithoutRed(x) for x in obj)
    if isinstance(obj, dict):
        if "red" in obj.values(): return 0
        return sum(getSumWithoutRed(v) for v in obj.values())
    return 0



data = readFile('./Data/Input-12.json')
_sum = getSum(data)

content = json.loads(data)
_sum_without_red = getSumWithoutRed(content)

print(
    "Sum of all numbers : ", _sum,
    "\nSum of all numbers without red : ", _sum_without_red
)