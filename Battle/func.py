
# ============================== INPUT =============================
folder = "C:/Users/mnnguyen/Documents/Exemple/sample-d2vq91Xs8ic2mbbTrhs7HIi0YfYBL15oA6r7diZsHBg"
inputF = "input2.txt"
outputF = "output2.txt"
file_object = open(folder + '/' + inputF)
lines = []
for line in file_object.readlines():
    lines.append(line.rstrip('\n'))

# lines = [
# "",
# ""
# ]

# ===================================================================
# ============================== CODE ===============================

from collections import defaultdict
from math import sqrt

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
    
    # Without hash => can not set a Point object as dict key
    def __hash__(self):
        # Dict key = "x;y"
        return hash("{};{}".format(self.x, self.y))

    def __repr__(self):
        return '<{}, {}>'.format(self.x, self.y)

def dist(u, v):
    return sqrt((u.x - v.x)**2 + (u.y - v.y)**2)

def solve():
    next
    return "result"

lines

print(solve())


# ============================== RESULT =============================
file_object_out = open(folder + '/' + outputF)
print("Résultat :")
for line in file_object_out.readlines():
    print(line)
