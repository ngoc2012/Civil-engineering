
# ============================== ALGO =============================
"""
Objectif

Vous travaillez comme programmeur à bord du vaisseau ..., dont le capitaine caractériel vient de décider de traverser un champ d'astéroïde malgré les chances de succès de 1/3720.
Votre rôle est d'empêcher les astéroïdes de venir menacer de trop près la carrosserie du précieux engin. Vous disposez heureusement d'images de mauvaise résolution acquises par le performant système de vidéoprotection. Vous décidez donc d'écrire un programme analysant ces images pour y détecter les astéroïdes, et envoyer leur position au système de défense rapprochée qui les pulvérisera, et ainsi vous éviter les foudres du capitaine.
Votre programme devra accepter en entrée une carte rectangulaire quadrillée où certaines cases contiennent de l'astéroïde et d'autres du vide sidéral, et identifier le nombre d'astéroïdes présents sur l'image. Un seul astéroïde peut être composé de plusieurs cases adjacentes (les diagonales ne comptent pas) et devra être compté une seule fois !
Format des données

Entrée

- Ligne 1 : deux entiers M et N compris entre 2 et 100 séparés par un espace indiquant respectivement le nombre de lignes et de colonnes de l'image.
- Lignes 2 à M+1 : N caractères représentant une ligne de l'image. Chaque caractère a 2 valeurs possibles : X indiquant de l’astéroïde, ou . du vide.

Sortie

Un nombre entier, indiquant le nombre d'astéroïdes détectés sur l'image.
8 22
.....................X
.........XXX..........
X..XXXXXX.......X.....
X..XX..XX....XXXXX....
X..XX..XX...XX...XX...
X..XX..XX...X..X.XX...
...XXXXXX...X.....X...
............XXXXXXX...
Sortie
6

Note : Attention, certains astéroïdes peuvent contenir du vide, et même d'autres astéroïdes ! Dans l'exemple ci-dessus, le gros astéroïde présent en bas à droite contient à l'intérieur de lui-même un petit astéroïde d'une seule case.
"""
def rec(T, N, M, i, j):
    if T[i][j] == "X":
        T[i][j] = "."
        T = rec(T, N, M, i-1, j) if i > 0   else T
        T = rec(T, N, M, i, j-1) if j > 0   else T
        T = rec(T, N, M, i+1, j) if i < N-1 else T
        T = rec(T, N, M, i, j+1) if j < M-1 else T
    return T

def solve():
    N, M = map(int, input().split())
    T, c = [], 0
    for i in range(N):
        T += [list(input())]
    for i in range(N):
        for j in range(M):
            T, c = (rec(T, N, M, i, j), c+1) if T[i][j] == "X" else (T, c)
    return c


print(solve())