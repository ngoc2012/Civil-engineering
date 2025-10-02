

# ============================== INPUT =============================
# File
folder = "C:/Users/mnnguyen/Documents/Exemple/sample-nntmOs4YgDFMSpmjRGx6VBdLWsBzy1mqNkkSms8XZ1w"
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

n = int(lines[0])
prenom = []
paille = []
for i in range(n):
    txt = lines[i+1].split(' ')
    prenom.append(txt[0])
    paille.append(int(txt[1]))

# print(paille.index(min(paille)))
# print(prenom)
# print(paille)
print(prenom[paille.index(min(paille))])

# ============================== RESULT =============================
file_object_out = open(folder + '/' + outputF)
print("Résultat :")
for line in file_object_out.readlines():
    print(line)



