

# ============================== INPUT =============================
# File
folder = "C:/Users/mnnguyen/Documents/Exemple/sample-5xx4zqIdCTdKJ1pNSqibpMYIWyYe6Ndhvu-HMspT_aw"
nFile = "6"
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

# ===================================================================
# ============================== CODE ===============================

# N le nombre de câbles RJ11
# M le nombre de requêtes de vos ingénieur
# N est compris entre 1 et 500 et M est compris entre 1 et 3N

def checkPre(debut, fin, cL):
    for c in cL:
        if not ((debut >= requetes[c][1]) | (fin <= requetes[c][0])):
            return False
    return True

def checkCable(i, debut, fin):
    haveCable = False
    j = 0
    while (not haveCable) & (j<len(cableListe)):
        if ((debut >= cableListe[j][1]) | (fin <= cableListe[j][0])) \
            & checkPre(debut, fin, cableListe[j][2]):
            cableListe[j][0] = debut
            cableListe[j][1] = fin
            cableListe[j][2].append(i)
            nCable[i] = j + 1
            return True
        j += 1
    return haveCable
        

def getCable():
    cableNumber = 0
    for i in range(M):
        haveCable = checkCable(i, requetes[i][0], requetes[i][1])
        if not haveCable:
            return "pas possible"
    
    return ' '.join([str(i) for i in nCable])

N, M = map(int, lines[0].split(' '))
# print(N, M)

# debut, fin, cable liste precédente
cableListe = [[0, 0, []] for i in range(N)]

requetes = []
for i in range(M):
    debut, fin = map(int, lines[i+1].split(' '))
    # print(debut, fin)
    requetes.append((debut, fin))

nCable = [0 for i in range(M)]

print(getCable())
# ============================== RESULT =============================
file_object_out = open(folder + '/' + outputF)
print("Résultat :")
for line in file_object_out.readlines():
    print(line)



