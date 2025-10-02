# -*- coding: utf-8 -*-

# from Parser.connectODS import *

def getCombi(param):
    from readCsv import readCsvList
    loiCombi = readCsvList(param['folder'] + "/" + param['loiCombi'], startLine=1)

    # ==============================================================================
    # ++++++++++++++++++++++++++ COMBINAISONS +++++++++++++++++++++++++++
    import itertools
    G = [c for c in loiCombi if c['Type'] == "G"]
    Q = [c for c in loiCombi if c['Type'] == "Q"]
    ACC = [c for c in loiCombi if c['Type'] == "ACC"]

    # gamma Max, Min if (gammaGmax != gammaGmin)
    minG = []
    G0 = [c for c in G if (c['gammaUmax'] != c['gammaUmin']) | (c['gammaSmax'] != c['gammaSmin'])]
    for i in range(len(G0)):
        minG += itertools.combinations([c['Name'] for c in G0], i+1)
    # print(minG)

    # itertools.product: Cartesian product A x B of the sets A={x,y}, B= {1,2} => {{x,1}, {x,2}, {y,1}, {y,2}} 
    # permutations('ABCD', 2) --> AB AC AD BA BC BD CA CB CD DA DB DC
    # permutations(range(3)) --> 012 021 102 120 201 210
    # product('ABCD', 'xy') --> Ax Ay Bx By Cx Cy Dx Dy
    # product(range(2), repeat=3) --> 000 001 010 011 100 101 110 111
    combiQ = [[]]
    for i in range(len(Q)):
        combiQ += itertools.permutations([c['Name'] for c in Q], i+1)
    # print(combiQ)

    combiACC = []
    for i in range(len(ACC)):
        combiACC += itertools.permutations([c['Name'] for c in ACC], i+1)
    # print(combiACC)

    # print("combiG_Q")
    combiG_Q = []
    for i in itertools.product(minG, combiQ):
        combiG_Q.append(list(i[0]) + list(i[1]))
    # print(combiG_Q)

    # print("combiG_Q_ACC")
    combiG_Q_ACC = []
    for i in itertools.product(combiG_Q, combiACC):
        combiG_Q_ACC.append(list(i[0]) + list(i[1]))
    # print(combiG_Q_ACC)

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