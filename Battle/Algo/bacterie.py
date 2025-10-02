"""
Objectif

Votre labo organise le concours de la meilleure bactérie de France. Le principe est très simple : chaque participant dépose une bactérie dans une boîte de Petri ; pendant la nuit, les bactéries se multiplient et forment des colonies recouvrant la totalité de la boîte. Le vainqueur est celui qui a développé la plus grande colonie bactérienne.

Pour rendre le jeu plus intéressant, vous construisez une boîte de Petri avec des obstacles que les bactéries ne peuvent traverser. Une boîte de Petri peut alors être représentée par une grille carrée où :
- . représente un espace libre
- # représente un obstacle infranchissable
- un chiffre de 0 à 9 représente la bactérie d'un participant


Seules les cases entières sont décomptées. 

Si une case est colonisée en même temps par plusieurs bactéries, aucun point n'est attribué mais la case devient contagieuse et peut donc contaminer ses voisines ; ces cases sont marquées d'un = dans la boîte finale ci-dessus. Le second exemple ci-dessous illustre cette règle de contagion.

À chaque instant les bactéries se propagent dans les quatre directions en même temps (pas en diagonale). En supposant que les bactéries se reproduisent (et donc propagent) à la même vitesse, quelle est la taille de la plus grande colonie bactérienne ?


Données

Entrée

Ligne 1 : un entier N entre 1 et 100, la taille de la boîte de Petri
Lignes 2 à N+1 : une chaine de N caractères représentant une ligne de la boîte de Petri. Les caractères peuvent être un chiffre (une bactérie du type correspondant au chiffre), un # (obstacle infranchissable), . (une case vide).

Sortie

Un entier représentant la taille de la plus grande colonie bactérienne.

Exemple

L'exemple de la figure correspond à l'entrée :
7
..#.2..
.0####.
..#....
..#.###
..#....
..###..
....1..
Dans ce cas, la réponse attendue est 14, c'est le nombre de cases couvertes par la colonie 1 (verte) après la nuit.


Les cases partagées restent contagieuses, comme illustré par la boîte de Petri suivante :
5
0...1
##.##
##.##
##.##
2..##
La réponse attendue est 4 (taille de la colonie 2), en effet les colonies 0 et 1 continuent de se propager dans la colonne centrale (qu'elles partagent), certaines cases de la colonne centrale sont donc partagées par deux ou trois colonies et ne sont donc pas dénombrées.
"""
# ============================== INPUT =============================
folder = "C:/Users/mnnguyen/Documents/Exemple/sample-md53gECiTLjppAxojxhv7dwhaojInS9pq4t2sVoVtIs"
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

import copy

N = int(lines[0])

boite = [lines[i+1] for i in range(N)]

for b in boite:
    print(b)

status = [[0]*N for _ in range(N)]

for s in status:
    print(s)

# Liste des bacteries
for x in range(N):
    for y in range(N):
        if boite[x][y] != '#' and boite[x][y] != '.':
            status[x][y] = 2**(int(boite[x][y]))

print("1")
for s in status:
    print(s)

update = True

def neighbor(x,y,boite):
    lst = []
    for (px,py) in [(0,1), (0,-1), (1,0), (-1,0)]:
        if x + px >= 0 and x + px < N and y + py >= 0 and y + py < N and boite[x][y] != '#':
            lst.append((x+px, y+py))
    return lst

while update:
    update = False
    status_bak = copy.deepcopy(status)
    for x in range(N):
        for y in range(N):
            if status_bak[x][y] == 0 and boite[x][y] != '#':
                n_val = 0
                for (px,py) in neighbor(x,y,boite):
                    n_val = n_val | status_bak[px][py]
                status[x][y] = n_val
                if status[x][y] != 0:
                    update = True


tally = [0]*10

for x in range(N):
    for y in range(N):
        for i in range(10):
            if status[x][y] == 2**i:
                tally[i] += 1
list.sort(tally, reverse=True)

print(max(tally))
# lines

# print(solve())


# ============================== RESULT =============================
file_object_out = open(folder + '/' + outputF)
print("Résultat :")
for line in file_object_out.readlines():
    print(line)
