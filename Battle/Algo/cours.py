"""
Objectif

Tous les enfants de l'école veulent devenir champion de la cour de récré au formidable jeu des MagiCartes. Cela demande beaucoup d'entrainement, malheureusement on vous embête à la place avec des heures de cours (et puis quoi encore !). Vous décidez donc d'élaborer une stratégie pour GAGNER. Le professeur Harrison Jones n'a pas très bonne vue, pas sûr qu'il s'aperçoive de votre absence si vous manquiez quelques cours pour vous entrainer.

Il a cependant une très bonne audition, et est un peu suspicieux, s'il ne vous entend pas discuter avec vos petits camarades du fond de la classe pendant plus de K cours consécutifs, il aura la puce à l'oreille et s'empressera de prévenir la vie scolaire (ce que vous voulez à tout prix éviter : votre carnet de correspondance ayant été mangé par votre chien) !

Connaissant votre emploi du temps hebdomadaire, le but de ce challenge est de déterminer la meilleure combinaison de cours à manquer, permettant de maximiser le nombre d'heures que vous passerez à vous entrainer sans vous faire démasquer par le professeur. Vous pouvez donc choisir de sécher tous les cours que vous souhaitez, tant que vous n'en ratez pas plus d'un certain nombre consécutifs.

Données

Entrée

Ligne 1 : Un entier N compris entre 10 et 1000 le nombre de plages de cours d'une semaine.
Ligne 2 : Un entier compris entre 1 et N représentant le nombre de cours consécutifs que vous pouvez sécher sans vous faire prendre.
Lignes 3 à N+1 : un entier compris entre 1 et 500 décrivant la durée d'un cours.

Sortie

Le nombre maximal d'heure que vous pouvez passer à vous entrainer sans vous faire attraper !

Exemple

Entrée

10
3
6
4
2
7
3
5
1
7
9
1

Sortie

42

Dans cet exemple, vous décidez de venir uniquement au 3ème et au 7ème cours, vous n'en ratez donc jamais plus de 3 de suite. Vous ratez donc 6+4+7+3+5+7+9+1 = 42 heures de cours !
"""
# ============================== INPUT =============================
folder = "C:/Users/mnnguyen/Documents/Exemple/sample-s7LO7agYh9FTaHZjSwF9xQZSFv9pd56ZHRqlkGyrY0E"
nFile = "3"
inputF = "input" + nFile + ".txt"
outputF = "output" + nFile + ".txt"
file_object = open(folder + '/' + inputF)
lines = []
for line in file_object.readlines():
    lines.append(line.rstrip('\n'))

# lines = [
# "",
# ""
# ]

# import line_profiler

# ===================================================================
# ============================== CODE ===============================

# @profile

n = int(lines[0])
nMax = int(lines[1])
cours = [int(lines[2 + i]) for i in range(n)]
total = sum(cours)

print(n, nMax, total)
# print([(i,cours[i]) for i in range(n)])
# print(cours)
# import csv
# with open("C:/Users/mnnguyen/Documents/Luclak\Battle\Algo/cours.csv", 'w', newline='') as csvfile:
#     spamwriter = csv.writer(csvfile, delimiter=',', quotechar='|', quoting=csv.QUOTE_MINIMAL)
#     for i in range(n):
#         # spamwriter.writerow([n, nMax])
#         # spamwriter.writerow(range(n))
#         # spamwriter.writerow(cours)
#         spamwriter.writerow([i+1, i, cours[i]])

def lastMin(cours, start, end):
    # Last min
    minVal = total
    pos = 0
    for i in range(start, end, 1):
        if cours[i] <= minVal:
            minVal = cours[i]
            pos = i
    return pos
# First estimation
liste = [lastMin(cours, 0, (nMax+1))]
while liste[-1] < (n-nMax):
    # print(liste)
    liste.append(lastMin(cours, liste[-1]+1, liste[-1]+nMax+1))

minVal = sum([cours[i] for i in liste])
print("liste =", liste, "minVal =", minVal, "total - minVal =", total - minVal)

class Node:
    def __init__(self, index, value):
        self.index = index
        self.value = value
        self.level = 0
        self.mapRight = []
        self.mapLeft = []
        self.currentRight = 0
        self.CurrentLeft = 0

    def __eq__(self, other):
        # return self.x == other.x and self.y == other.y
        return True

    def __hash__(self):
        return self.index

    def __repr__(self):
        return 'index: {}, value: {}, mapLeft: {}, mapRight: {}'.format(self.index, self.value, self.mapLeft, self.mapRight)

# lambda return a value of the list cours with index k
index = sorted(range(len(cours)), key=lambda k: cours[k])

index = [i for i in index if (cours[i] <= minVal)]

print("index = ", [(i, cours[i]) for i in index])

nodeListe = dict()
for i in range(len(index)):
    newNode = Node(index[i], cours[index[i]])
    newNode.mapRight = [ind for ind in index if (ind > index[i])]
    newNode.mapLeft = [ind for ind in index if (ind < index[i])]
    # print(newNode)
    nodeListe[index[i]] = newNode


def nextRightNode(node, stack):
    global stackTotal, minRight, listeRight

    stack.append(node)
    stackTotal += node.value
    if (node.index < (n-nMax)) & (stackTotal < minVal):
        r = 0
        # print("7:", stackTotal, node.mapRight[r], minVal)
        while (stackTotal + cours[node.mapRight[r]]) <= minVal:
            # print('8:', node.mapRight[r], node.index, node.mapRight[r] - node.index, nMax)
            if (node.mapRight[r] - node.index) <= (nMax+1):
                nextRightNode(nodeListe[node.mapRight[r]], stack)
            r += 1
            if r > (len(node.mapRight)-1):
                break
    # print("Right 2:", [node.index for node in stack], stackTotal)
    if (stack[-1].index >= (n-nMax-1)) & (len(stack) > 0):
        if stackTotal <= minRight:
            minRight = stackTotal
            listeRight = [node.index for node in stack]
            # print("3: minRight = ", minRight)
    node = stack.pop()
    stackTotal -= node.value

def nextLeftNode(node, stack):
    global stackTotal, minLeft, listeLeft

    stack.append(node)
    # print("3:", [node.index for node in stack], stackTotal)
    # print("4:", node)
    stackTotal += node.value
    if (node.index > nMax) & (stackTotal < minVal):
        r = 0
        while (stackTotal + cours[node.mapLeft[r]]) <= minVal:
            if (node.index - node.mapLeft[r]) <= (nMax+1):
                nextLeftNode(nodeListe[node.mapLeft[r]], stack)
            r += 1
            if r > (len(node.mapLeft)-1):
                break
    
    # print("Left 2:", [node.index for node in stack], stackTotal)
    # print(node)
    if (stack[-1].index <= nMax) & (len(stack) > 0):
        if stackTotal <= minLeft:
            minLeft = stackTotal
            listeLeft = [node.index for node in stack]
            # print("3: minLeft = ", minLeft)
    node = stack.pop()
    stackTotal -= node.value

listeFinale = []
for i in range(len(nodeListe)):
    stackTotal = 0
    minRight = minVal + 0
    listeRight = []
    # print(nodeListe)
    nextRightNode(nodeListe[index[i]], [])
    # print("minRight: ", listeRight, minRight)
    # print([node.index for node in stack])
    stackTotal = 0
    minLeft = minVal + 0
    listeLeft = []
    nextLeftNode(nodeListe[index[i]], [])

    minVal0 = minRight + minLeft - nodeListe[index[i]].value
    listeFinale0 = [listeLeft[-1-i] for i in range(len(listeLeft)-1)] + listeRight
    # print("total0: ", total-minVal0, "minVal0: ", minVal0, listeFinale0)
    if len(listeFinale0) > 1:
        if (listeFinale0[0] <= nMax) & (listeFinale0[-1] >= (n-nMax-1)):
            if minVal0 <= minVal:
                minVal = minVal0
                listeFinale = listeFinale0

                # print("total: ", total-minVal, "minVal: ", minVal, listeFinale)


print(total-minVal, minVal, listeFinale)

# ============================== RESULT =============================
file_object_out = open(folder + '/' + outputF)
print("Résultat :")
for line in file_object_out.readlines():
    print(line)
