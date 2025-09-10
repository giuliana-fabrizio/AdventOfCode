import sys

def readFile(path: str) -> str:
    try:
        with open(path, 'r') as file:
            return file.read()
    except OSError:
        print('File does not exist')
        sys.exit()



def getNextPosition(direction:str, x: int, y: int) -> (int, int):
    match direction:
        case '^': y += 1
        case '>': x += 1
        case 'v': y -= 1
        case '<': x -= 1
    return x, y



def getNumberOfPresentsReceived(directions: str) -> int:
    x, y = 0, 0
    visited = {(x, y)}
    for direction in directions:
        x, y = getNextPosition(direction, x, y)
        visited.add((x, y))
    return len(visited)



def getNumberOfPresentsReceivedWithRobotHelp(directions: str) -> int:
    positions = [(0, 0), (0, 0)]
    visited = {(0, 0)}
    for pos, direction in enumerate(directions):
        x, y = positions[pos % 2]
        x, y = getNextPosition(direction, x, y)
        positions[pos % 2] = (x, y)
        visited.add(tuple(positions[pos % 2]))
    return len(visited)

directions = readFile('./Data/Input-3.txt')
numberReceived = getNumberOfPresentsReceived(directions)
numberReceivedWithRobot = getNumberOfPresentsReceivedWithRobotHelp(directions)



print(
    "Number of houses that received at least one present : ", numberReceived,
    " ; same with robot : ", numberReceivedWithRobot
) # should print 2572