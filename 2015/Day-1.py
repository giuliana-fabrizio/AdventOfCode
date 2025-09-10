import sys

def readFile(path: str) -> str:
    try:
        with open(path, 'r') as file:
            return file.read()
    except OSError:
        print('File does not exist')
        sys.exit()



def getFloorToGo(instructions: str) -> int:
    floorsToGo = 0
    idGoDown = 0
    for id, instruction in enumerate(instructions):
        if instruction == '(': floorsToGo += 1
        else:
            floorsToGo -= 1
            if floorsToGo < 0 and idGoDown == 0: idGoDown = id + 1
    return floorsToGo, idGoDown



instructions = readFile('./Data/Input-1.txt')
floorToGo, idGoDown = getFloorToGo(instructions)

print(
    "Floor to go : ", floorToGo,
    " - basement entry position index : ", idGoDown
) # should print : 232, 1783