"""
Objectif

C'est bien connu, traiter du Big Data dans un big datacenter, ça signifie une big consommation d'énergie. Pour éviter du downtime dû à des pannes d'alimentation, vous avez décidé de tout faire pour être autonomes en électricité. Concrètement, cela signifie que vous allez construire un barrage hydroélectrique sur le fleuve le plus proche. Comme il vaudrait mieux que ce chantier coûte le moins cher possible, la question qui se pose est : comment minimiser la longueur du barrage ?

Le terrain où vous comptez construire est représenté par une grille carrée. Il se décompose en trois parties connexes (c'est-à-dire d'un seul tenant) :
- le fleuve contient le coin en haut à gauche et le coin en bas à droite
- une des rives contient le coin en haut à droite
- l'autre rive contient le coin en bas à gauche.

Le fleuve est constitué de cases d'eau, et les rives de cases de terre. Le barrage prend la forme d'un segment reliant une case de coordonnées (x1,y1) sur une rive à une autre case de coordonnées (x2,y2) sur l'autre rive ; sa longueur est alors sqrt((x1 − x2)² + (y1 − y2)²).

Données

Entrée

Ligne 1 : un entier N compris entre 3 et 40, indiquant la hauteur de la carte, qui est égale à sa largeur.
Lignes 2 à N+1 : les lignes de la carte représentées par des chaînes de N caractères. Les caractères de la ligne sont :
- . une case d'eau faisant partie du fleuve ;
- # une case de terre.

Sortie

Un entier, indiquant la longueur du barrage le plus court possible sur la rivière, arrondie à l'entier supérieur.


Exemple

15
.......########
.......########
........#######
.......########
.........######
.........######
..........#.###
............###
#.............#
##.#.........##
#####.........#
######.........
#######........
#######........
#######........

Ici, il y a deux façons de réaliser un barrage de longueur minimale :
- relier les deux points marqués X ci-dessous ;
- relier les deux points marqués O ci-dessous.

.......########
.......########
........#######
.......########
.........######
.........X#####
..........O.###
............###
#.............#
##.#.........##
####X.........#
#####O.........
#######........
#######........
#######........

Dans les deux cas, on obtient un barrage de longueur sqrt(50) soit environ 7,07 ; l'arrondi supérieur donne 8. Il faut donc afficher 8 en sortie.
"""
# ============================== INPUT =============================
folder = "C:/Users/mnnguyen/Documents/Exemple/sample-EBMKpMHK9bHWuLVvm1iSWp0a_UBScMubiEipC7_S3rs"
inputF = "input1.txt"
outputF = "output1.txt"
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

n=int(lines[0])
print(n)
grid=[]
for i in range(n):
    print(lines[i+1])
    grid.append(lines[i+1])

# print(grid)
right=set([(0,n-1)])
left=set([(n-1,0)])


print(left)

prevlen=0
while len(left)!=prevlen:
    prevlen=len(left)
    newadds=set()
    for l, c in left:
        for dl, dc in ((-1,0), (1,0), (0,-1), (0,1)):
            if not (0<=l+dl<n and 0<=c+dc<n): continue
            if grid[l+dl][c+dc]=='#':
                newadds.add((l+dl, c+dc))
    left = left.union(newadds)
print(left)

print(right)

prevlen=0
while len(right)!=prevlen:
    prevlen=len(right)
    newadds=set()
    for l, c in right:
        for dl, dc in ((-1,0), (1,0), (0,-1), (0,1)):
            if not (0<=l+dl<n and 0<=c+dc<n): continue
            if grid[l+dl][c+dc]=='#':
                newadds.add((l+dl, c+dc))
    right = right.union(newadds)

print(right)

best=99999
import math
for lc, ll in left:
    for rc, rl in right:
        best=min(best,math.ceil(math.hypot(lc-rc, ll-rl)))
print(best)

# ============================== RESULT =============================
file_object_out = open(folder + '/' + outputF)
print("Résultat :")
for line in file_object_out.readlines():
    print(line)
