

# ============================== INPUT =============================
# File
folder = "C:/Users/mnnguyen/Documents/Exemple/sample-MStNbTN6a1F2WHhONmtTdktncVZHdz09Ojqgl8NyhOxIq9MdJq32k8IZ"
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


N, M, C = map(int, lines[0].split())
# pierres
p = []
for i in range(N):
    p.append([1] + list(map(int, lines[i+1].split())) )

for i in range(M):
    p.append([2] + list(map(int, lines[N+1].split())))

for p0 in p:
    p0.append(p0[1]/p0[2])
    # print(p0[0]/p0[1])

index = sorted(range(len(p)), key=lambda k: p[k][3], reverse=True)
p = [p[i] for i in index]

# print(index)
# maxVal = C/p[0][1]*p[0][2]

print(p)

print(maxVal)

# ============================== RESULT =============================
file_object_out = open(folder + '/' + outputF)
print("Résultat :")
for line in file_object_out.readlines():
    print(line)



