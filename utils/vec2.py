def vec2(x, y):
    return (x, y)

def vec2_add(v0, v1):
    return (v0[0] + v1[0], v0[1] + v1[1])

def vec2_sub(v0, v1):
    return (v0[0] - v1[0], v0[1] - v1[1])

def vec2_rot_90(v):
    return (-v[1], v[0])
