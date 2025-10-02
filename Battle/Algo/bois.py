

# ============================== INPUT =============================
# File
folder = "C:/Users/mnnguyen/Documents/Exemple/sample-bWH6k-b4EENBG7vEOHgjtgcVgnVoUtHgTJQ_2mewhJw"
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

length = []
for i in range(4):
    length.append(int(lines[i]))

bois = 0
for i in range(4):
    bois += length[i] - min(length)
print(bois)
print("smt", end = "")

# ============================== RESULT =============================
file_object_out = open(folder + '/' + outputF)
print("Résultat :")
for line in file_object_out.readlines():
    print(line)



