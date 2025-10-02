# -*- coding: utf-8 -*-

# from Parser.connectODS import *

def getCombi(param):
    # import pandas as pd

    # loiCombi = pd.read_csv(param['folder'] + "/" + param['loiCombi'])

    # ID = loiCombi['Id'].tolist()
    # label = [int(i) for i in loiCombi['Label'].tolist()]
    # typeCharge = loiCombi['Type'].tolist()
    # sens = loiCombi['Sens'].tolist()
    # gamma_max = [float(i) for i in loiCombi['gammaMax'].tolist()]
    # gamma_min = [float(i) for i in loiCombi['gammaMin'].tolist()]
    # psi0 = [float(i) for i in loiCombi['psi0'].tolist()]
    # psi1 = [float(i) for i in loiCombi['psi1'].tolist()]
    # psi2 = [float(i) for i in loiCombi['psi2'].tolist()]

    # import pandas as pd

    # loiCombi = pd.read_csv(param['folder'] + "/" + param['loiCombi'])

    # ID = loiCombi['Id'].tolist()
    # label = [int(i) for i in loiCombi['Label'].tolist()]
    # typeCharge = loiCombi['Type'].tolist()
    # sens = loiCombi['Sens'].tolist()
    # gamma_max = [float(i) for i in loiCombi['gammaMax'].tolist()]
    # gamma_min = [float(i) for i in loiCombi['gammaMin'].tolist()]
    # psi0 = [float(i) for i in loiCombi['psi0'].tolist()]
    # psi1 = [float(i) for i in loiCombi['psi1'].tolist()]
    # psi2 = [float(i) for i in loiCombi['psi2'].tolist()]

    # oDoc.close(True)

    from readCsv import readCsvList
    loiCombi = readCsvList(param['folder'] + "/" + param['loiCombi'], startLine=1)

    # ==============================================================================
    # ++++++++++++++++++++++++++ COMBINAISONS +++++++++++++++++++++++++++
    import itertools
    # label_G = [i for i in range(len(typeCharge)) if typeCharge[i][0] == "G"]
    # label_Q = [x[0] for i,x in enumerate(label) if typeCharge[i][0] == "Q"]
    # label_Q = list(set(label_Q))
    # label_ACC = [x[0] for i,x in enumerate(label) if typeCharge[i][0] == "ACC"]
    # label_ACC = list(set(label_ACC))

    # label_G = [i for i in range(len(typeCharge)) if typeCharge[i] == "G"]
    # label_Q = [x for i,x in enumerate(label) if typeCharge[i] == "Q"]
    # label_Q = list(set(label_Q))
    # label_ACC = [x for i,x in enumerate(label) if typeCharge[i] == "ACC"]
    # # label_ACC = [x for i,x in enumerate(label) if typeCharge[i] in ["ACC", "SISM"]]
    # label_ACC = list(set(label_ACC))

    G = [charge for charge in loiCombi if charge['Type'] == "G"]
    Q = [charge for charge in loiCombi if charge['Type'] == "Q"]
    ACC = [charge for charge in loiCombi if charge['Type'] == "ACC"]

    # gamma Max, Min if (gammaGmax != gammaGmin)
    minG = []
    G0 = [c for c in G if c['gammaGmax'] != c['gammaGmin']]
    for i in range(len(G0)):
        minG += itertools.combinations([c['Id'] for c in G0], i+1)
    print(minG)

    # itertools.product: Cartesian product A x B of the sets A={x,y}, B= {1,2} => {{x,1}, {x,2}, {y,1}, {y,2}} 
    # permutations('ABCD', 2) --> AB AC AD BA BC BD CA CB CD DA DB DC
    # permutations(range(3)) --> 012 021 102 120 201 210
    # product('ABCD', 'xy') --> Ax Ay Bx By Cx Cy Dx Dy
    # product(range(2), repeat=3) --> 000 001 010 011 100 101 110 111
    combiQ = []
    for i in range(len(Q)):
        combiQ += itertools.permutations([c['Id'] for c in Q], i+1)
    print(combiQ)

    # for i in range(len(label_Q)):
    #     # Cac cap Q co the xay ra
    #     for label_Q0 in itertools.permutations(label_Q, i+1):
    #         liste_nQ = []
    #         for label_Q1 in label_Q0:
    #             liste_nQ.append([i for i in range(len(label)) if label[i] == label_Q1])
    #         # Cac dao vi tri co the xay ra
    #         for element in itertools.product(*liste_nQ):
    #             combiQ.append(element)

    combiACC = []
    for i in range(len(ACC)):
        combiACC += itertools.permutations([c['Id'] for c in ACC], i+1)
    print(combiACC)

    print("combiG_Q")
    combiG_Q = []
    for i in itertools.product(minG, combiQ):
        combiG_Q.append(list(i[0]) + list(i[1]))
    print(combiG_Q)

    print("combiG_Q_ACC")
    combiG_Q_ACC = []
    for i in itertools.product(combiG_Q, combiACC):
        combiG_Q_ACC.append(list(i[0]) + list(i[1]))
    print(combiG_Q_ACC)
    # for i in range(len(label_ACC)):
    #     for label_ACC0 in itertools.permutations(label_ACC, i+1):
    #         liste_nACC = []
    #         for label_ACC1 in label_ACC0:
    #             liste_nACC.append([i for i in range(len(label)) if label[i] == label_ACC1])
    #         for element in itertools.product(*liste_nACC):
    #             combiACC.append(element)

    # combi = dict()
    # # Combinaisons non accidentelles: charges permanentes + surcharges
    # # FOND: gamma*G + gamma*Q<1> + gamma*psi0*Q<i>
    # # CARA: G + Q<1> + psi0*Q<i>
    # # FREQ: G + psi1<1>*Q<1> + psi2*Q<i>
    # # QP : G + psi2*Q<i>
    # # combi['combiList_G_Q'] = [label_G + list(x) for x in combiQ]
    # combiList_G_Q = [label_G + list(x) for x in combiQ]
    # combiList_G_Q = [label_G] + combiList_G_Q # Combi sans Q
    
    # # Combinaisons accidentelles : charges permantentes + un accident + surcharges
    # # ACC: G + ACC + psi1<1>*Q<1> + psi2*Q<i>
    # # SISM: G + ACC + psi2*Q<i>
    # # combi['combiList_G_ACC_Q'] = [label_G + list(x[0]) + list(x[1]) for x in itertools.product(combiACC, combiQ)]
    
    # combiList_G_ACC_Q = [label_G + list(x[0]) + list(x[1]) for x in itertools.product(combiACC, combiQ)]
    # combiList_G_ACC_Q = [label_G + list(x) for x in combiACC] + combiList_G_ACC_Q # Combi sans Q
    # # from Core.Json.obj2json import obj2json
    # # with open(param['folder'] + "/combi.json", "w") as f:
	# #     f.write(obj2json(combi)) 
    # # def liste2txt(liste):

    # # import csv
    # # filename = param['folder'] + "/" + param['combi']
    # # with open(param['folder'] + "/" + param['combi'], 'w', newline='') as csvfile:
    # #     spamwriter = csv.writer(csvfile, delimiter=',', quotechar='|', quoting=csv.QUOTE_MINIMAL)

    # #     # columnsCSV = list(loiCombi)

    # #     # for key in output.keys():
    # #     #     # print(key, output[key])
    # #     #     spamwriter.writerow([key] + output[key])

    # #     for combi0 in combiList_G_Q:
    # #         spamwriter.writerow(['combiList_G_Q'] + combi0)

    # #     for combi0 in combiList_G_ACC_Q:
    # #         spamwriter.writerow(['combiList_G_ACC_Q'] + combi0)

    filename = param['folder'] + "/" + param['combi']
    txt = ""
    for p in combiG_Q:
        txt += ','.join(["combiG_Q"] + [str(c) for c in p]) + '\n'
    for p in combiG_Q_ACC:
        txt += ','.join(["combiG_Q_ACC"] + [str(c) for c in p]) + '\n'
    with open(filename, "w") as f:
    	f.write(txt)
    print("File ", filename, " created")

    # return {"combiG_Q": combiG_Q, "combiG_Q_ACC": combiG_Q_ACC}