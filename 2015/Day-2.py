import sys

def readFile(path: str) -> str:
    try:
        with open(path, 'r') as file:
            return file.read()
    except OSError:
        print('File does not exist')
        sys.exit()



def getBoxDimensions(box: str) -> (int, int, int):
    sb = box.split('x')
    dimens = [int(side) for side in sb]
    return dimens[0], dimens[1], dimens[2]



def getWrappingPaperQuantity(l: int, w: int, h: int) -> int:
    fs, ss, ts = l*w, w*h, h*l
    sm_side = min([fs, ss, ts])
    return 2 * fs + 2 * ss + 2 * ts + sm_side



def getRibbonQuantity(l: int, w: int, h: int) -> int:
    sm_fs, sm_ss = sorted([l, w, h])[:2]
    ribbon_wrap = 2 * sm_fs + 2 * sm_ss
    ribbon_bow = l * w * h
    return ribbon_wrap + ribbon_bow



def getTotalWrappingPaperQuantity(content: str) -> int:
    wpq, rq = 0, 0
    split_content = content.split('\n')
    for sc in split_content:
        l, w, h = getBoxDimensions(sc)
        wpq += getWrappingPaperQuantity(l, w, h)
        rq += getRibbonQuantity(l, w, h)
    return wpq, rq


content = readFile('./Data/Input-2.txt')
wpq, rq = getTotalWrappingPaperQuantity(content)

print(
    "Wrapping paper quantity : ", wpq,
    " - ribbon quantity : ", rq
) # shloud print 1586300, 3737498