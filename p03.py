from .utils import *

test_data = [
"""#...#
.....
.....
.....
#...#""",

""".#..#
.....
.....
.#..#
.....""",

""".....
.....
.##..
.##..
.....""",

"""#.###
.##.#
##.##
.#.#.
.##.#""",

"""#.#.#
.....
#.#.#
.....
#.#.#""",

"""#####
#####
#####
#####
#####""",
]

def get_data(data=None):
    # read it if necessary
    if data is None:
        with open(get_data_file("p03_part1.txt")) as fp:
            data = fp.read()

    # split lines
    data = data.splitlines()
    return data

def count_squares(data):
    # get the sizes
    M = len(data[0])
    N = len(data)
    P = M if M < N else N

    # helper function
    def is_tree(i, j):
        return data[i][j] == "#"

    # count the squares
    count = 0
    for j in range(N):
        for i in range(M):
            # early out when there is no tree
            if not is_tree(i, j):
                continue

            # check all squares cornered on (i,j)
            for k in range(1,P):
                # form the new coordinates
                i1 = i + k
                j1 = j + k

                # check that they're still in range
                if i1 >= M or j1 >= N:
                    continue

                # count them if they are trees
                if is_tree(i, j1) and is_tree(i1, j) and is_tree(i1, j1):
                    count += 1
    return count

def p03_part1():
    # print(count_squares(get_data(test_data[0])))
    # print(count_squares(get_data(test_data[1])))
    # print(count_squares(get_data(test_data[2])))
    # print(count_squares(get_data(test_data[3])))
    # print(count_squares(get_data(test_data[4])))
    # print(count_squares(get_data(test_data[5])))
    data = get_data()
    return count_squares(data)

test_data2 = [
"""#...#
.....
.....
.....
#...#""",

""".#...
....#
.....
#....
...#.""",

"""..#..
.....
#...#
.....
..#..""",

"""....#..
.......
#......
.......
......#
.......
..#....""",

"""#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""",

"""..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""",

"""#.###
.##.#
##.##
.#.#.
.##.#""",

"""#######
#######
#######
#######
#######
#######
#######""",
]

def count_rot_squares(data):
    # get the size
    N = len(data[0])
    
    # helper function
    def is_tree(p):
        x = p[0]
        y = p[1]
        if x < 0 or x >= N:
            return False
        if y < 0 or y >= N:
            return False
        return data[x][y] == "#"

    # count the squares
    count = 0
    for j in range(N-1):
        for i in range(N-1):
            # early out when there is no tree
            p = vec2(i, j)
            if not is_tree(p):
                continue

            # form all vectors
            for j1 in range(j, N):
                for i1 in range(i+1, N):
                    # early out
                    p1 = vec2(i1, j1)
                    if not is_tree(p1):
                        continue
                    
                    # form the vector
                    u = vec2_sub(p1, p)

                    # rotate 90 degrees
                    v = vec2_rot_90(u)

                    # form and check the other coordinates
                    p2 = vec2_add(p1, v)
                    if not is_tree(p2):
                        continue
                    
                    p3 = vec2_add(p, v)
                    if not is_tree(p3):
                        continue

                    count +=1
    return count

def p03_part2():
    assert count_rot_squares(get_data(test_data2[0])) == 1
    assert count_rot_squares(get_data(test_data2[1])) == 1
    assert count_rot_squares(get_data(test_data2[2])) == 1
    assert count_rot_squares(get_data(test_data2[3])) == 1
    assert count_rot_squares(get_data(test_data2[4])) == 6
    assert count_rot_squares(get_data(test_data2[5])) == 6
    assert count_rot_squares(get_data(test_data2[6])) == 5
    assert count_rot_squares(get_data(test_data2[7])) == 196
    
    data = get_data()
    return count_rot_squares(data)
    
