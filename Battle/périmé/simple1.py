

# ============================== INPUT =============================
# File
folder = "C:/Users/mnnguyen/Documents/sample-SSQYH_Z54_vgJCI8IWHUiImy8pWQ7SG8MBdkfo7FquY"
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

# ===================================================
# ***************************************************
nodes = dict()
# ***************************************************
# ===================================================  

# ===================================================
# Standard input
for i, line in enumerate(lines):
    if i == 0:
        # n = int(line)
        # x, y = map(int, line.split(' '))
# ===================================================
# ***************************************************
        nLigne, nStationTotal = map(int, line.split(' '))
    elif i == 1:
        dep, arr = map(int, line.split(' '))
        print(dep, arr)
    elif i == 2:
        # out = line.split(' ')
        # nStationLigne = [int(j) for j in out]
        nStationLigne = list(map(int, line.split(' ')))
        print(nStationLigne)
# ***************************************************
# ===================================================    
    else:
        # out = list(map(int, line.split(' ')))
        # x, y = map(int, line.split(' '))
        # next

        lignes.append(list(map(int, line.split(' '))))

# ===================================================
# ***************************************************

print(lignes)
# Position of the station:
depLine = []
depIndex = []

# Route
route = []
for i, l in enumerate(lignes):
    if dep in l:
        depLine.append(lignes[i])
        depIndex.append(l.index(dep))

trouve = False
print(depLine, depIndex)

# def checkLine()

for i, depLine0 in enumerate(depLine):
    currentLine = depLine0
    currentIndex = depIndex[i]
    currentStation = depLine0[currentIndex]
    print(currentLine, currentStation)
    # Turn left
    for j in range(currentIndex-1, -1, -1):
        currentStation = currentLine[j]
        if currentStation == arr:
            trouve = True
            print()
            break
    
    # Turn right
    for j in range(currentIndex + 1, len(depLine0), 1):
        currentStation = currentLine[j]
        if currentStation == arr:
            trouve = True
            break
    


# ***************************************************
# ===================================================  

print("smt", end = "")

# ============================== CODE ===============================
# ===================================================================

# ============================== RESULT =============================
file_object_out = open(folder + '/' + outputF)
print("Résultat :")
for line in file_object_out.readlines():
    print(line)



