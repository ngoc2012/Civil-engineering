

# ============================== INPUT =============================
# File
folder = "C:/Users/mnnguyen/Documents/Exemple/sample-5xx4zqIdCTdKJ1pNSqibpMYIWyYe6Ndhvu-HMspT_aw"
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

# N le nombre de câbles RJ11
# M le nombre de requêtes de vos ingénieur
# N est compris entre 1 et 500 et M est compris entre 1 et 3N

N, M = map(int, lines[0].split(' '))
# print(N, M)
instants =set()
d = dict()
requetes = []
requetes0 = []
for i in range(M):
    debut, fin = map(int, lines[i+1].split(' '))
    requetes.append((debut, fin))
    requetes0.append((debut, fin))
    # if debut not in d:
    #     d[debut] = 1
    # else:
    #     d[debut] += 1
    
    # if fin not in d:
    #     d[fin] = -1
    # else:
    #     d[fin] -= 1
    
    instants = instants | {debut, fin}
    # print(debut, fin)

requetes0.sort()
print(requetes0)

nMax = 0
for r in requetes0:
    d[r[0]] 
# l.sort()
# print(l)
# print(d)
# if max([d[key] for key in d]) > N:
#     print("pas possible")
# else:
#     result = []
#     for l0 in requetes:
#         result.append(d[key] - 1)

# instants = list(instants)
# instants.sort()
# print(instants)
# print()
# print(sort(list(instants)))
# 

# ============================== RESULT =============================
file_object_out = open(folder + '/' + outputF)
print("Résultat :")
for line in file_object_out.readlines():
    print(line)



