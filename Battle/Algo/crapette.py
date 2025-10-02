"""
Objectif

La crapette est un jeu de cartes se jouant à deux dans lequel les joueurs s'affrontent pour effectuer une sorte de réussite avant que l'autre n'y parvienne.

Dans ce jeu, 8 cases sont utilisées pour y placer temporairement des piles de cartes en séries décroissantes de couleur alternante. Pour réussir, les bons joueurs réunissent ces piles dans le but de maximiser le nombre de cases vides.

Votre but est d'écrire un programme permettant de déplacer une pile de cartes consécutives ordonnées de façon décroissante depuis une case de départ vers autre une case en respectant les règles suivantes :
- On ne peut déplacer qu'une carte à la fois.
- Seule la carte du dessus d'une pile peut être déplacée.
- Une carte 2 doit être posée sur un 3, un 3 sur un 4, une dame sur un roi, etc. Il n'y a pas d'as.
- N'importe quelle carte peut-être posée sur une case vide.

Dans cette version simplifiée du jeu, on ne tient pas compte des couleurs des cartes.

Données

Entrée

Ligne 1 : un entier compris entre 1 et 7 (inclus) représentant le nombre de piles vides
Ligne 2 : un entier N compris entre 1 et 7 représentant le nombre de cartes sur la pile de départ
Ligne 3 : N entiers compris entre 2 et 13 séparés par des espaces représentant les cartes de la pile de départ (11, 12 et 13 représentent valet, dame et roi), du bas vers le haut. Les cartes sont ordonnées de façon décroissante et consécutives. La carte la plus petite est sur le dessus.

Sortie

Une liste de mouvements permettant de déplacer la pile de départ sur une autre pile si c'est possible, ou le mot fail sinon. Les mouvements sont séparés par des points-virgules ; chaque mouvement consiste en un entier compris entre 2 et 13 inclus décrivant la valeur de la carte à déplacer, puis un espace, puis un entier décrivant le numéro de la pile où placer la carte (la pile de départ est numérotée 0, les piles vides de 1 jusqu'à N).

À l'issue de ces commandes, la pile de départ doit avoir été reconstituée à l'identique sur n'importe laquelle des autres piles. Toutes les piles restantes doivent êtres vides.

Exemple

Entrée

3
3
10 9 8

Sortie

8 1;9 2;8 2;10 1;8 0;9 1;8 1
"""
# ============================== INPUT =============================
folder = "C:/Users/mnnguyen/Documents/Exemple/sample-heoHK6gsxWV7PuXwVuLhPimqjQgsoZsKKCBYeKweTNQ"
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

class NoSolution(Exception):
    pass

def swap_head(piles, from_, to):
    carte = piles[from_].pop()
    piles[to].append(carte)
    return "{carte} {to}".format(carte=carte, to=to)

def move(n, piles, depart, arrivee, vides):
    if n == 1:
        return swap_head(piles, depart, arrivee)

    if not vides:
        raise NoSolution

    intermediaire = vides.pop()
    vides_ = vides.copy()
    if not piles[arrivee]:
        vides.add(arrivee)

    a = move(n - 1, piles, depart, intermediaire, vides)
    c = swap_head(piles, depart, arrivee)

    vides = vides_
    if not piles[depart]:
        vides.add(depart)
    b = move(n - 1, piles, intermediaire, arrivee, vides)

    return "{a};{c};{b}".format(a=a,b=b,c=c)

def main():
    nVides = int(input())
    nCartes = int(input())
    cartes = list(map(int, input().split(' ')))

    piles = [cartes, []] + [[] for _ in range(nVides - 1)]
    vides = set([i + 2 for i in range(nVides - 1)])

    try:
        sol = move(nCartes, piles, 0, 1, vides)
        print(sol)
    except NoSolution:
        print('fail')

if __name__ == '__main__':
    main()

# lines

# print(solve())


# ============================== RESULT =============================
file_object_out = open(folder + '/' + outputF)
print("Résultat :")
for line in file_object_out.readlines():
    print(line)
