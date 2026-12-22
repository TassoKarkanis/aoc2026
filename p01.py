from .utils import *

test_data = [
    57,
    57,
    55,
    57,
    76,
    78,
    57,
    45,
    43,
    78,
    43,
    76,
    43,
    78,
    57,
    45,
    57,
    76,
    43,
    43,
    76
]

def get_data():
    # load the data
    with open(get_data_file("p01_part1.txt")) as fp:
        lines = fp.read().splitlines()
        data = [int(l) for l in lines]
    return data

def p01_part1():
    values = {}
    for n in get_data():
        # initialize
        if n not in values:
            values[n] = 0

        # increment
        values[n] += 1

    # make it a list of pairs
    values = [(k,v) for k, v in values.items()]

    # sort by count
    values = sorted(values, key=lambda p: -p[1])

    # product of top 3
    a = values[0][0]
    b = values[1][0]
    c = values[2][0]

    return a*b*c
