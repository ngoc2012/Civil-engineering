
# ============================== ALGO =============================
"""
Objectif

Vous êtes une grenouille (oui pardon, une sombre histoire de maléfice, ça ne durera pas trop longtemps).

Vous essayez de vous faire à votre condition de batracien lorsque vous tombez nez à nez avec un point d'eau ! Vous ne savez cependant pas nager (vous avez à tort pensé que cela ne vous serait pas utile d'apprendre), vous songez donc à traverser en vous aidant de nénuphars sur lesquels vous pouvez sauter. Mais les nénuphars sont fragiles si bien qu’après avoir sauté sur un, celui-ci coule rapidement de tel manière à ce qu'il ne soit pas possible de sauter 2 fois sur le même nénuphar.

Vous prenez goût à faire couler les nénuphars (c'est vrai que c'est rigolo, ça détend, vous en avez besoin), vous cherchez donc dans quel ordre sauter sur les nénuphars afin d'en faire couler le plus possible.

Vous connaissez l'emplacement des nénuphars, votre portée de saut et votre point de départ qui est une pierre.

Rappel : la distance entre deux points de coordonnées (X1, Y1) et (X2, Y2) est donnée par racine carrée ((X2-X1)^2 + (Y2-Y1)^2)

On pourra procéder par énumération exhaustive, cependant avec 15 nénuphars cela fait 1 307 674 368 000 chemins possibles, il va donc falloir optimiser significativement votre énumération !

Données

Entrée

Ligne 1 : deux entiers N et D séparés par un espace respectivement compris entre 1 et 15 et 1 et 100. N est le nombre de nénuphars et D est la portée de maximale de vos sauts.
Ligne 2 : deux entiers X et Y compris chacun entre 0 et 1 000, représentant les coordonnées de la pierre dont vous partez.
Lignes 3 à N + 2 : deux entiers, la position d'un nénuphar, compris chacun entre 0 et 1 000.

Sortie

Un entier, le nombre maximal de nénuphars que vous pouvez faire couler !

Exemple

Entrée

2 10
5 5
3 3
15 18


Sortie

1
"""
folder = "C:/Users/mnnguyen/Documents/Exemple/sample-d2vq91Xs8ic2mbbTrhs7HIi0YfYBL15oA6r7diZsHBg"
inputF = "input2.txt"
outputF = "output2.txt"
file_object = open(folder + '/' + inputF)
lines = []
for line in file_object.readlines():
    lines.append(line.rstrip('\n'))
    
# from itertools import product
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

def compute_graph(D, positions):
    # g is set dict
    g = defaultdict(set)
    for i in range(0, len(positions)):
        for j in range(i+1, len(positions)):
            u = positions[i]
            v = positions[j]
            if dist(u, v) <= D:
                g[u].add(v)
                g[v].add(u)
    return g

def solve(N, g, start):
    # g: Set of all points (dict type) with their set near by points
    # {<3, 3>: {<5, 5>, <4, 3>}, <4, 3>: {<3, 3>, <5, 5>}, <5, 5>: {<3, 3>, <4, 3>}}

    # way : store the way of the stack (set of nodes)
    #         node, length, way(set)
    stack = [(start, 0, {start})]

    max_sofar = 0
    # print("start", start)
    # print(g)

    while stack:
        # Last in stack (to find the way)
        node, length, way = stack.pop()
        # print(node, length, way)
        if length >= max_sofar:
            max_sofar = max(max_sofar, length)

        if max_sofar == N:
            return N

        # Difference: (set of all values of set1 that are not values of set2) [Difference s-t : O(len(s))]
        #     set1.difference(set2)
        #     set1 - set2
        # Find the way from the last stack
        # check all node that not on the way
        for v in (g[node] - way):
            # Union: (all the unique values in two sets) {Union s|t : O(len(s)+len(t))}
            # set1.union(set2)
            # set1 | set2
            stack.append((v, length + 1, way | {v}))
        
        # If the stack get to the end of the way => there is no more available forward stack
        # It come back with stack.pop() and check for another way till the end
        # Then it come back till the start stack
        # Loop out when stack is not empty (not a list anymore)
    
    return max_sofar


    
# N, D = list(map(int, input().split(' ')))
# X, Y = list(map(int, input().split(' ')))
# positions = [Point(*list(map(int, input().split(' ')))) for _ in range(N)]
# N est le nombre de nénuphars et D est la portée de maximale de vos sauts.
N, D = list(map(int, lines[0].split(' ')))
# Position de départ
X, Y = list(map(int, lines[1].split(' ')))
# Liste of neruphares positions
# List to function arguments: foo(*values)
positions = [Point(*list(map(int, lines[i+2].split(' ')))) for i in range(len(lines)-2)]

start = Point(X, Y)
# Set of all points (dict type) with their set near by points
# {<3, 3>: {<5, 5>, <4, 3>}, <4, 3>: {<3, 3>, <5, 5>}, <5, 5>: {<3, 3>, <4, 3>}}
G = compute_graph(D, positions + [start])

print(solve(N, G, start))
