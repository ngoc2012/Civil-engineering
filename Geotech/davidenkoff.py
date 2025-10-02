# -*- coding: utf-8 -*-
def debit(param):
    # k: m/s
    # debit: m3/h
    if param['type'] == "rectangle":
        return 3600*2*param['k']*param['H']*param['L']/(param['phi1'] + param['phi2'])*(1 + param['B']/param['L'])*(1 - 0.3*param['B']/param['L'])
    if param['type'] == "carre":
        return 3600*0.7*param['k']*param['H']*8*param['B']/(param['phi1'] + param['phi2'])
    else:
        return 0.0


def davidenkoff(d1T1, d2T2, T2b):
    phi1 = 0.0
    phi2 = 0.0
    from Core.importJson import importJson
    folder = "C:/Users/mnnguyen/Documents/Gcpm/codes/Geotech/"
    davidenkoffJson = importJson(folder + "davidenkoff.json")
    Tblist = [float(i) for i in davidenkoffJson.keys()]
    Tblist0 = [davidenkoffJson[i] for i in davidenkoffJson.keys()]
    
    i1 = 0
    i2 = 0
    while (T2b > Tblist[i2]) & (i2 < (len(Tblist)-1)):
        i2 += 1
        i1 = i2-1
    
    from Core.Table.table import rowInter

    phi1 = rowInter(d1T1, Tblist0[0]['x'], Tblist0[0]['y'])

    phi21 = rowInter(d2T2, Tblist0[i1]['x'], Tblist0[i1]['y'])
    phi22 = rowInter(d2T2, Tblist0[i2]['x'], Tblist0[i2]['y'])

    phi2 = (T2b - Tblist[i1])/(Tblist[i2] - Tblist[i1])*(phi22-phi21) + phi21

    # print(Tblist, Tblist[i1], Tblist[i2])
    # print(Tblist0)
    # print(davidenkoffJson)
    # print(phi21, phi22, phi1, phi2)
    return (phi1, phi2)
