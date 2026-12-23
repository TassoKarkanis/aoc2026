from .utils import *

def run(data):
    values = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
    }

    pos = 0
    for c in data:
        # get the current modulus offset
        offset = pos % 6
        
        # compute distance
        d = (6 + values[c] - offset) % 6

        # we always move forward
        if d == 0:
            d = 6

        # update the position
        pos += d

    return pos

def get_data():
    # load the data
    with open(get_data_file("p02_part1.txt")) as fp:
        lines = fp.read()
        data = lines.rstrip("\r\n")
    return data

def p02_part1():
    # print(run("obbvb"))
    # print(run("roygbv"))
    # print(run("vbgyor"))
    # print(run("vvvvvv"))
    return run(get_data())

def rearrange(prog):
    # count all the colors
    colors = {}
    for c in prog:
        # initialize
        if c not in colors:
            colors[c] = 0

        # count
        colors[c] += 1

    # form the new program
    prog = ""
    for c in "rvbgyo":
        if c in colors:
            prog += c*colors[c]
    # print(prog)
    return prog

def p02_part2():
    # print(run(rearrange("rybryb")))
    # print(run(rearrange("vrvbvg")))
    # print(run(rearrange("groovyyoyo")))
    # print(run(rearrange("roygbvroygbvroygbv")))
    prog = get_data()
    return run(rearrange(prog))
