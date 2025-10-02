# -*- coding: utf-8 -*-

import sys
sys.path.append("C:/Users/mnnguyen/Documents/Gcpm/codes")

import math

def displaySols(filename):
    
    from readCsv import readCsvList
    paramSols = readCsvList(filename, startLine=3)
    # import pandas as pd

    lesTypes = ["argile-limons",   "sable-grave", "craie", "marnes-et-calcaire-marneux", "roche-alteree-et-fragmentee"]

    # couches = []
    # paramSols = pd.read_csv(filename, encoding='utf-8')

    # paramSols.drop([0], axis=0, inplace=True)

    for i, couche in enumerate(paramSols):

        # print({"nom" : paramSols['nom'][i][0],  "sup":  paramSols['toit'][i][0],  "pl" : paramSols['pl'][i][0],    "pf" : paramSols['pf'][i][0],   "Em" : paramSols['Em'][i][0],    "qsCoef": 1.0,   "alpha": 1.0000, "craie" : paramSols['craie'][i][0] == 1, "coherent" : False, "typeSol": lesTypes[int(paramSols['typeSols'][i][0])-1],   "ancrage": False})

        print("* Sol " + str(i+1) + ": " + couche['nom'])
        if i < (len(paramSols) - 1):
            print("#BaseSol" + str(i+1) + "=" + str(paramSols[i+1]['sup']))
        else:
            print("#BaseSol" + str(i+1) + "=-100.0")

        print("#GammaSol" + str(i+1) + "=" + str(float(couche['gamma'])/10.0))
        print("#GammaSolS" + str(i+1) + "=" + str(float(couche['gammaS'])/10.0))
        print("#cSol" + str(i+1) + "=" + str(float(couche['c'])/10.0))
        print("#PhiSol" + str(i+1) + "=" + str(couche['phi']))
        if 'dap' in couche.keys():
            print("#CoeffPoussSol" + str(i+1) + "=" + str(couche['dap']))
        else:
            print("#CoeffPoussSol" + str(i+1) + "=2/3")
        if 'dpp' in couche.keys():
            print("#CoeffButSol" + str(i+1) + "=" + str(couche['dpp']))
        else:
            print("#CoeffButSol" + str(i+1) + "=-2/3")
        
        print("#EmS" + str(i+1) + "=" + str(round(float(couche['Em'])*100.0, 2)))
        print("#ple" + str(i+1) + "=" + str(round(float(couche['pl'])*100.0, 2)))
        print("#AlphaSol" + str(i+1) + "=" + str(round(couche['alpha'], 3)))
        print("#SchmittC" + str(i+1) + "=schmitt(EmS" + str(i+1) + ",AlphaSol" + str(i+1) + ",EIpmc)/1.05")
        print("#SchmittL" + str(i+1) + "=schmitt(EmS" + str(i+1) + ",AlphaSol" + str(i+1) + ",EIpml)/1.05")
        # print("#SchmittP" + str(i+1) + " = schmitt(EmS" + str(i+1) + ",AlphaSol" + str(i+1) + ",EIpmp)/1.05")
        # print("#KfpieuC" + str(i+1) + " = Kf(EmS" + str(i+1) + ",diaPieu,AlphaSol" + str(i+1) + ")/Leff")
        # print("#KfpieuL" + str(i+1) + " = KfpieuC" + str(i+1) + "*0.5")
        # print("#CFS" + str(i+1) + "=schmitt(EmS" + str(i+1) + ",AlphaSol" + str(i+1) + ",EIpml)/schmitt(EmS" + str(i+1) + ",AlphaSol" + str(i+1) + ",EIpmc)")
        print("***")

    print("")
    print("")

    for i, couche in enumerate(paramSols):
        print("* " + couche['nom'])
        print("BaseSol" + str(i+1) + " GammaSol" + str(i+1) + " GammaSolS" + str(i+1) + " 0 0 0 cSol" + str(i+1) + " PhiSol" + str(i+1) + " CoeffPoussSol" + str(i+1))
        # print("+ CoeffButSol" + str(i+1) + " schmitt(EmS" + str(i+1) + ", AlphaSol" + str(i+1) + ", EIpmc)/1.05")
        # print("+ CoeffButSol" + str(i+1) + " min(SchmittC" + str(i+1) + ", KfpieuC" + str(i+1) + ")")
        print("+ CoeffButSol" + str(i+1) + " SchmittC" + str(i+1))

    print("")
    print("")
    print("ela(1) TN BaseSol1 CFS1")
    print("ela(2) TN BaseSol1 CFS1")
    for i, couche in enumerate(paramSols):
        print("ela(1) BaseSol{:d} BaseSol{:d} CFS{:d}".format(i+1, i+2, i+2))
        print("ela(2) BaseSol{:d} BaseSol{:d} CFS{:d}".format(i+1, i+2, i+2))

    print("")
    print("")
    print("ela(1) TN BaseSol1 SchmittL1/SchmittC1")
    print("ela(2) TN BaseSol1 SchmittL1/SchmittC1")
    for i, couche in enumerate(paramSols):
        print("ela(1) BaseSol{:d} BaseSol{:d} SchmittL{:d}/SchmittC{:d}".format(i+1, i+2, i+2, i+2))
        print("ela(2) BaseSol{:d} BaseSol{:d} SchmittL{:d}/SchmittC{:d}".format(i+1, i+2, i+2, i+2))

    # print("")
    # print("")
    # print("ela(1) TN BaseSol1 SchmittP1/min(SchmittC1, KfpieuC1)")
    # for i in range(len(paramSols['nom'])-1):
    #     print("ela(1) BaseSol{:d} BaseSol{:d} SchmittP{:d}/min(SchmittC{:d}, KfpieuC{:d})".format(i+1, i+2, i+2, i+2, i+2))


    # print("ela(1) FF BaseSol1 min(SchmittL1, KfpieuL1)/min(SchmittC1, KfpieuC1)")

    # for i in range(len(paramSols['nom'])-1):
    #     print("ela(1) BaseSol{:d} BaseSol{:d} min(SchmittL{:d}, KfpieuL{:d})/min(SchmittC{:d}, KfpieuC{:d})".format(i+1, i+2, i+2, i+2, i+2, i+2))
    #     print("ela(2) BaseSol{:d} BaseSol{:d} min(SchmittL{:d}, KfpieuL{:d})/min(SchmittC{:d}, KfpieuC{:d})".format(i+1, i+2, i+2, i+2, i+2, i+2))

    for i in range(5):
        print("* Soutenement provisoire lit {:d}".format(i+1))
        print("#AppS{:d}=0.0".format(i+1))
        print("#TerrS{:d}=0.0".format(i+1))
        print("#EspS{:d}=1.0".format(i+1))
        print("#InclS{:d}=0".format(i+1))
        print("#PrechS{:d}=0".format(i+1))
        print("#CoefPrechS{:d}=0".format(i+1))
        print("#DiamBut{:d}=0.60".format(i+1))
        print("#EpBut{:d}=0.01".format(i+1))
        print("#NtorS{:d}=6".format(i+1))
        print("#SupTorS{:d}=150e-6".format(i+1))
        print("#LimElastS{:d}=1.65e5".format(i+1))
        print("#LlS{:d}=0".format(i+1))
        print("#LsS{:d}=0".format(i+1))
        print("#RaidS{:d}B=2000".format(i+1))
        print("*#RaidS{:d}T=Ea*NtorS{:d}*SupTorS{:d}/(LlS{:d}+LsS{:d}/2)".format(i+1, i+1, i+1, i+1, i+1))


def updateRIDO(rido):
    import subprocess
    cmd = "\"C:/Program Files (x86)/RIDO424/RIDO/RIDO.exe\" " + "\"" + rido + "\""
    # cmd = "\"C:/Program Files (x86)/RIDO424/RIDO/RIDEX.exe\" " + "\"" + rido + "\""
    print(cmd)
    proc = subprocess.Popen(cmd)
    proc.communicate()
    retcode = proc.returncode
    print("File RIDO " + rido + " recalculated.")

def writeRIDO(rido, txt):
    with open(rido, "w", encoding='latin-1') as f:
    	f.write(txt)

def getKhKv(param, g):
    gammaIval = {2:1.0, 3:1.2, 4:1.4}
    gammaI = gammaIval[param["categorie importance"]]
    agrVal = {2:0.7, 3:1.1, 4:1.6, 5:3.0}
    agr = agrVal[param["categorie importance"]]
    if param["zone sismique"] == 5:
        Sval = {"A": 1.0, "B": 1.2, "C":1.15, "D":1.35, "E":1.4}
        S = Sval[param["classe de sol"]]
        avgONag = 0.8
    else:
        Sval = {"A": 1.0, "B": 1.35, "C":1.5, "D":1.6, "E":1.8}
        S = Sval[param["classe de sol"]]
        avgONag = 0.9
    ag = gammaI*agr
    # Action sismique
    # Mur fléchis en BA
    r = 1.0
    # alpha: est le rapport de la valeur de calcul de l’accélération du sol pour le sol de classe A, ag, à l’accélération de la pesanteur, g ;
    alpha = ag/g
    kh = alpha*S/r
    if avgONag > 0.6:
        kv = 0.5*kh
    else:
        kv = 0.33*kh
    #print("S = ", S)
    #print("avg/ag = ", avgONag)
    #print("Coefficient d'importance gammaI: ", gammaI)
    #print("agr = ", agr)
    #print("ag = ", ag)
    #print("alpha = ", alpha)
    #print("kh = ", kh)
    #print("kv = ", kv)
    return kh, kv

def getK(beta, psi, PhiDp, theta, deltaD):
    #beta = math.radians(beta)
    #psi = math.radians(psi)
    #PhiDp = math.radians(PhiDp)
    #theta = math.radians(theta)
    #deltaD = math.radians(deltaD)

    if deltaD == 0:
        return pow(math.sin(psi + PhiDp - theta), 2) / math.cos(theta) / pow(math.sin(psi), 2) / math.sin(psi - theta - deltaD) / pow( 1 - pow(math.sin(deltaD) * math.sin(PhiDp + beta - theta) / math.sin(psi + theta) / math.sin(psi + beta) , 0.5) , 2)
    if beta <= (PhiDp - theta):
        return pow(math.sin(psi + PhiDp - theta), 2) / math.cos(theta) / pow(math.sin(psi), 2) / math.sin(psi - theta - deltaD) / pow( 1 + pow(math.sin(PhiDp + deltaD) * math.sin(PhiDp - beta - theta) / math.sin(psi - theta - deltaD) / math.sin(psi + beta) , 0.5) , 2)
    else:
        return pow(math.sin(psi + PhiDp - theta), 2) / math.cos(theta) / pow(math.sin(psi), 2) / math.sin(psi - theta - deltaD) / pow( 1 + pow(math.sin(PhiDp + deltaD) * math.sin(PhiDp - beta - theta) / math.sin(psi - theta - deltaD) / math.sin(psi + beta) , 0.5) , 2)

def getTheta(param, g):
    khA, kvA = getKhKv(param, g)
    khB, kvB = getKhKv(param, g)
    tanThetaA = khA / (1.0 + kvA)
    tanThetaB = khB / (1.0 - kvB)
    thetaA = math.atan(tanThetaA)
    thetaB = math.atan(tanThetaB)
    gA = g*(1.0 + kvA)/math.cos(thetaA)
    gB = g*(1.0 - kvB)/math.cos(thetaB)
    #print("gA = ", gA, "gB = ", gB, "DthetaA = ", DthetaA0, "DthetaB = ", DthetaB0, "thetaA = ", thetaA, "thetaB = ", thetaB)
    return kvA, kvB, thetaA, thetaB

def getTheta1(param, g):
    DthetaA0 = 100.0
    DthetaB0 = 100.0
    thetaA = 100.0
    thetaB = 100.0
    gA = 10.0
    gB = 10.0
    while max(DthetaA0, DthetaB0) > 0.001:
        thetaA0 = thetaA + 0.0
        thetaB0 = thetaB + 0.0
        khA, kvA = getKhKv(param, gA)
        khB, kvB = getKhKv(param, gB)
        tanThetaA = khA / (1.0 + kvA)
        tanThetaB = khB / (1.0 - kvB)
        thetaA = math.atan(tanThetaA)
        thetaB = math.atan(tanThetaB)
        gA = gA*(1.0 + kvA)/math.cos(thetaA)
        gB = gB*(1.0 - kvB)/math.cos(thetaB)
        DthetaA0 = abs(thetaA - thetaA0)
        DthetaB0 = abs(thetaB - thetaB0)
        print("gA = ", gA, "gB = ", gB, "DthetaA = ", DthetaA0, "DthetaB = ", DthetaB0, "thetaA = ", thetaA, "thetaB = ", thetaB)
    return kvA, kvB, thetaA, thetaB

def updateSeisme(filename, rido, param):

    g = 10.0

    from readCsv import readCsvList
    paramSols = readCsvList(filename, startLine=3)

    # from RIDORIOdonnees import RIDORIOdonnees
    # data = RIDORIOdonnees(rido)

    from threading import Thread

    import pathlib
    import datetime
    lstName = rido[:-3] + "LST"

    import os
    if (not os.path.isfile(lstName)):
        thread = Thread(target=updateRIDO(rido))
        thread.start()

    lstFile = pathlib.Path(lstName)
    ridoFile = pathlib.Path(rido)
    if (datetime.datetime.fromtimestamp(lstFile.stat().st_mtime) < datetime.datetime.fromtimestamp(ridoFile.stat(). st_mtime)):
        thread = Thread(target=updateRIDO(rido))
        thread.start()
    
    from RIDOLSTdonnees import RIDOLSTdonnees
    data = RIDOLSTdonnees(lstName)
    #print(data['charges'])


    seismeComment = "* Charges sismique\n"
    txtSeisme = seismeComment + ""
        
    niveauxInf = [couche['sup'] for i,couche in enumerate(paramSols) if i>0 ]
    niveauxInf += [min(niveauxInf[-1]-2.0, data['param']['AIpmH'] - 2.0)]

    #print("FF = ", data['param']['FF'])
    gammaPhip = 1.25 # §3.1 (3)
    psi = math.radians(param['psi'])
    beta = math.radians(param['beta'])
    kvA, kvB, thetaA, thetaB = getTheta(param, g)
    poidsTerreSup = data['charges'][0]['F']*10.0
    poidsTerreInf = data['charges'][0]['F']*10.0
    for j, couche in enumerate(paramSols):
        
        couche['inf'] = niveauxInf[j]
        if (couche['sup'] > data['param']['FF']):
            print(couche['nom'], couche['sup'], couche['inf'], couche['gamma'])
            inf = max(couche['inf'], data['param']['FF'])
            delta = param['delta']*couche['phi']
            deltaD = math.atan(math.tan(math.radians(delta)) / gammaPhip)
            PhiDp = math.atan(math.tan(math.radians(couche['phi'])))
            #print(beta*180.0/math.pi, psi*180.0/math.pi, PhiDp*180.0/math.pi, thetaA*180.0/math.pi, deltaD*180.0/math.pi)
            KA = getK(beta, psi, PhiDp, thetaA, deltaD)
            KB = getK(beta, psi, PhiDp, thetaB, deltaD)
            #print("KA = ", KA)
            #print("KB = ", KB)
            poidsTerreInf = poidsTerreSup + couche['gamma']*(couche['sup'] - inf)
            #print("poidsTerreSup = ", poidsTerreSup)
            #print("poidsTerreInf = ", poidsTerreInf)
            EdA = 0.5*(1 - kvA)*KA*(poidsTerreSup + poidsTerreInf)
            EdB = 0.5*(1 + kvB)*KB*(poidsTerreSup + poidsTerreInf)
            print("EdA = ", EdA)
            print("EdB = ", EdB)
            Ed = math.ceil(max(EdA, EdB)*10.0)/100.0
            poidsTerreSup = poidsTerreInf + 0.0
            #print("cha " + str(couche['sup']) + " " + str(inf) + " " + str(Ed) + " " + str(Ed))
            txtSeisme += "cha " + str(couche['sup']) + " " + str(inf) + " " + str(Ed) + " " + str(Ed) + "\n"

    
    txtSeisme += 'cal(0,1)\n'
    print(txtSeisme)
    #print("===========================")
    txt = ""
    lines = []
    seismeStart = False
    with open(rido, encoding='latin-1') as f:
        for line in f:
            lines.append(line)
            if line == seismeComment:
                seismeStart = True
            if line.lower() == "fin\n":
                seismeStart = False
                txt += txtSeisme
            if not seismeStart:
                txt += line
    
    
    #print(txt)
    # print(startTxtSols, endTxtSols, startCommandSols, endCommandSols, startSolsLT, endSolsLT)

    from threading import Thread
    thread = Thread(target=writeRIDO(rido, txt))
    thread.start()
    thread = Thread(target=updateRIDO(rido))
    thread.start()
    
    #for i,maille in enumerate(maillage):
    #    if (i == (len(maillage)-1)):
    #        print("AIpm 0")
    #    else:
    #        print(str(round(maille['inf']*1000.0)/1000.0) + " 0")

    #print("*******************************")
    #for i,maille in enumerate(maillage):
    #    print("ine(" + str(i+1) + ") EIpmc " + str(maille['Rc']))

    #print("*******************************")
    #for i,maille in enumerate(maillage):
    #    print("ine(" + str(i+1) + ") EIpmc " + str(maille['Rc']/2.0))

    #print("File ", rido, " modified")

def updateSols(filename, rido):

    from readCsv import readCsvList
    paramSols = readCsvList(filename, startLine=3)

    # from RIDORIOdonnees import RIDORIOdonnees
    # data = RIDORIOdonnees(rido)

    from threading import Thread

    import pathlib
    import datetime
    lstName = rido[:-3] + "LST"

    import os
    if (not os.path.isfile(lstName)):
        thread = Thread(target=updateRIDO(rido))
        thread.start()

    lstFile = pathlib.Path(lstName)
    ridoFile = pathlib.Path(rido)
    # print(lstName)
    if (datetime.datetime.fromtimestamp(lstFile.stat().st_mtime) < datetime.datetime.fromtimestamp(ridoFile.stat(). st_mtime)):
        thread = Thread(target=updateRIDO(rido))
        thread.start()
    
    from RIDOLSTdonnees import RIDOLSTdonnees
    data = RIDOLSTdonnees(lstName)

    txtSols = ""
    commandSols = ""
        
    solsLT = "* \"Caracteristiques long terme de sol\"\n"
    
    niveauxInf = [couche['sup'] for i,couche in enumerate(paramSols) if i>0 ]
    niveauxInf += [min(niveauxInf[-1]-2.0, data['param']['AIpmH'] - 2.0)]
    # print(niveauxInf)

    maillage = []

    def getMaille(L, ele):
        listEle = []
        Ltotal = 0.0
        while Ltotal < (L - 1.5*ele):
            listEle.append(ele)
            Ltotal += ele
        listEle.append(L - Ltotal)
        print(listEle)
        return listEle
        
    print(data['param']['Portee'])
    print(float(data['param']['Ebc']))
    Ebc = 2000000.0
    i = 0
    for j, couche in enumerate(paramSols):
        
        couche['inf'] = niveauxInf[j]
        #if not ((couche['inf'] > data['param']['TN']) | (couche['sup'] <= data['param']['AIpm'])):
        if couche['inf'] < data['param']['TN']:
            # print(couche['nom'],couche['sup'], couche['inf'] )

            if data['type'] in ["PMC", "TC"]:
                sup = min(data['param']['ASpm'], couche['sup'])
                inf = max(data['param']['AIpm'], couche['inf'])
                print(couche['nom'], sup, inf )
                listEle = getMaille(sup-inf, couche['maille'])
                for ii, L in enumerate(listEle):
                    profondeur = sup - sum([L0 for jj,L0 in enumerate(listEle) if jj < ii]) - L/2
                    d = data['param']['plateforme'] - profondeur
                    epEff = data['param']['Eppm'] - d*data['param']['defautInclinaison']*2.0

                    maillage.append({
                        "h": L,
                        "sup": profondeur + L/2,
                        "inf": profondeur - L/2,
                        "d": d,
                        "epEff": epEff,
                        "Rc": round(float(data['param']['Ebc'])*epEff/(pow(data['param']['Portee'],2)/4.0)*10.0)/10.0
                    })
                    print(maillage[-1])
                # nElements = math.ceil((sup-inf)/couche['maille'])
                # for iElement in range(nElements):
                #     profondeur = sup - (iElement + 0.5)*(sup - inf)/nElements
                #     d = data['param']['plateforme'] - profondeur
                #     epEff = data['param']['Eppm'] - d*data['param']['defautInclinaison']*2.0

                #     maillage.append({
                #         "h": (sup - inf)/nElements,
                #         "sup": sup - iElement*(sup - inf)/nElements,
                #         "inf": sup - (iElement + 1.0)*(sup - inf)/nElements,
                #         "d": d,
                #         "epEff": epEff,
                #         "Rc": round(Ebc*epEff/(pow(data['param']['Portee'],2)/4.0)*10.0)/10.0
                #     })
                #     # print(maillage[-1])
            
            if data['type'] == "PSC":
                R = data['param']['diametre']/2.0 + 0.1 + 0.01*(data['param']['ASpm'] - data['param']['FF']) + data['param']['diaPieu']/2.0
                sup = min(data['param']['ASpm'], couche['sup'])
                inf = max(data['param']['AIpm'], couche['inf'])
                # print(couche['nom'], sup, inf )
                nElements = math.ceil((sup-inf)/couche['maille'])
                for iElement in range(nElements):
                    profondeur = sup - (iElement + 0.5)*(sup - inf)/nElements
                    d = data['param']['plateforme'] - profondeur

                    # epEff = data['param']['Eppm'] - d*0.01*2.0
                    espPieuReel = 2.0*math.pi*R/math.ceil(2.0*math.pi*R/data['param']['espPieu'])
                    if pow(data['param']['diaPieu']/2.0, 2) > pow((espPieuReel/2.0 + d*0.01*2.0)/2.0, 2):
                        epEff = pow(pow(data['param']['diaPieu']/2.0, 2) - pow((espPieuReel/2.0 + d*0.01*2.0)/2.0, 2), 0.5)*2.0
                    else:
                        epEff = 0.0
                    
                    print("espPieuReel = ", profondeur, d,  epEff)
                    # print("epEff", d, epEff, data['param']['espPieu']/2.0 + d*0.01*2.0, data['param']['diaPieu']/2.0)

                    maillage.append({
                        "h": (sup - inf)/nElements,
                        "sup": sup - iElement*(sup - inf)/nElements,
                        "inf": sup - (iElement + 1.0)*(sup - inf)/nElements,
                        "d": d,
                        "epEff": epEff,
                        "Rc": round(Ebc*epEff/(pow(data['param']['Portee'],2)/4.0)*10.0)/10.0
                    })
                    # print(maillage[-1])

            i += 1
            txtSols += "* Sol " + str(i) + ": " + couche['nom'] + "\n"
            txtSols += "#BaseSol" + str(i) + "=" + str(couche['inf']) + "\n"
            txtSols += "#GammaSol" + str(i) + "=" + str(float(couche['gamma'])/10.0) + "\n"
            txtSols += "#GammaSolS" + str(i) + "=" + str(float(couche['gammaS'])/10.0) + "\n"
            txtSols += "#cSol" + str(i) + "=" + str(float(couche['c'])/10.0) + "\n"
            txtSols += "#PhiSol" + str(i) + "=" + str(couche['phi']) + "\n"
            if 'dap' in couche.keys():
                txtSols += "#CoeffPoussSol" + str(i) + "=" + str(couche['dap']) + "\n"
            else:
                txtSols += "#CoeffPoussSol" + str(i) + "=2/3" + "\n"
            if 'dpp' in couche.keys():
                txtSols += "#CoeffButSol" + str(i) + "=" + str(couche['dpp']) + "\n"
            else:
                txtSols += "#CoeffButSol" + str(i) + "=-2/3" + "\n"
            
            txtSols += "#EmS" + str(i) + "=" + str(round(float(couche['Em'])*100.0, 2)) + "\n"
            txtSols += "#ple" + str(i) + "=" + str(round(float(couche['pl'])*100.0, 2)) + "\n"
            txtSols += "#AlphaSol" + str(i) + "=" + str(round(couche['alpha'], 3)) + "\n"
            txtSols += "#SchmittC" + str(i) + "=schmitt(EmS" + str(i) + ",AlphaSol" + str(i) + ",EIpmc)/1.05" + "\n"
            txtSols += "#SchmittL" + str(i) + "=schmitt(EmS" + str(i) + ",AlphaSol" + str(i) + ",EIpml)/1.05" + "\n"
            txtSols += "***\n"

            commandSols += "* " + couche['nom'] + "\n"
            commandSols += "BaseSol" + str(i) + " GammaSol" + str(i) + " GammaSolS" + str(i) + " 0 0 0 cSol" + str(i) + " PhiSol" + str(i) + " CoeffPoussSol" + str(i) + "\n"
            commandSols += "+ CoeffButSol" + str(i) + " SchmittC" + str(i) + "\n"
            
            phip = couche['phi']
            cp = couche['c']
            if ("phip" in couche.keys()):
                phip = couche["phip"]
            
            if ("cp" in couche.keys()):
                cp = couche["cp"]
            
            if (couche["phi"]!= phip) | (couche["c"] != cp):
                solsLT += "flu(" + str(i) + ") 0 0 " + str(cp/10.0) + " " + str(phip) + " CoeffPoussSol" + str(i) + " CoeffButSol" + str(i) + "\n"
                
                # print(data['param']['FF'], couche['sup'])
                # if (data['param']['FF'] > couche['inf']):
                #     solsLT += "flu(2) 0 0 " + str(cp/10.0) + " " + str(phip) + " CoeffPoussSol" + str(i) + " CoeffButSol" + str(i) + "\n"
            
            if (i == 1):
                solsLT += "ela(1) TN BaseSol1 SchmittL1/SchmittC1\n"
                if (data['param']['FF'] > couche['inf']):
                    solsLT += "ela(2) TN BaseSol1 SchmittL1/SchmittC1\n"
            
            if (i > 1):
                solsLT += "ela(1) BaseSol{:d} BaseSol{:d} SchmittL{:d}/SchmittC{:d}\n".format(i-1, i, i, i)
                if (data['param']['FF'] > couche['inf']):
                    solsLT += "ela(2) BaseSol{:d} BaseSol{:d} SchmittL{:d}/SchmittC{:d}\n".format(i-1, i, i, i)
                # solsLT += "ela(1) BaseSol{:d} BaseSol{:d} SchmittL{:d}/SchmittC{:d}\n".format(i, i+1, i+1, i+1)
                # solsLT += "ela(2) BaseSol{:d} BaseSol{:d} SchmittL{:d}/SchmittC{:d}\n".format(i, i+1, i+1, i+1)
    
    solsLT += "cal(0,1)\n"
   
    startTxtSols = 100000
    endTxtSols = 0

    startCommandSols = 100000
    endCommandSols = 0

    startSolsLT = 100000
    endSolsLT = 0

    lines = []
    longTerme = False
    with open(rido, encoding='latin-1') as f:
        i = 0
        for line in f:
            lines.append(line)
            if line[:6] == "* Sol ":
                startTxtSols = min(startTxtSols, i+1)
                endTxtSols = max(endTxtSols, i+1+13)

            if line[:7] == "BaseSol":
                startCommandSols = min(startCommandSols, i)
                endCommandSols = max(endCommandSols, i+2)
            
            if (line[:3] == "ela") | (line[:3] == "flu"):
                longTerme = True
                startSolsLT = min(startSolsLT, i)
                endSolsLT = max(endSolsLT, i+2)

            i += 1
    
    if longTerme:
        positions = [startTxtSols, endTxtSols, startCommandSols, endCommandSols, startSolsLT, endSolsLT]
        txt = ""
        positions = [0] + positions + [len(lines)+1]
        txtInserts = [txtSols, commandSols, solsLT, ""]
        for i in range(0,len(positions), 2):
            txt += "".join(lines[positions[i]:(positions[i+1]-1)]) + txtInserts[int(i/2)]
    else:
        positions = [startTxtSols, endTxtSols, startCommandSols, endCommandSols]
        txt = ""
        positions = [0] + positions + [len(lines)+1]
        txtInserts = [txtSols, commandSols, ""]
        for i in range(0,len(positions), 2):
            txt += "".join(lines[positions[i]:(positions[i+1]-1)]) + txtInserts[int(i/2)]
    
    # print(txt)
    # print(startTxtSols, endTxtSols, startCommandSols, endCommandSols, startSolsLT, endSolsLT)

    from threading import Thread
    thread = Thread(target=writeRIDO(rido, txt))
    thread.start()
    thread = Thread(target=updateRIDO(rido))
    thread.start()
    
    for i,maille in enumerate(maillage):
        if (i == (len(maillage)-1)):
            print("AIpm 0")
        else:
            print(str(round(maille['inf']*1000.0)/1000.0) + " 0")

    print("*******************************")
    for i,maille in enumerate(maillage):
        print("ine(" + str(i+1) + ") EIpmc " + str(maille['Rc']))

    print("*******************************")
    for i,maille in enumerate(maillage):
        print("ine(" + str(i+1) + ") EIpmc " + str(maille['Rc']/2.0))

    print("File ", rido, " modified")

if __name__ == "__main__":

    import sys
    if len(sys.argv) > 2:
        filename = sys.argv[2]
    if len(sys.argv) > 3:
        rido = sys.argv[3]

    if sys.argv[1] == "displaySols":
    	displaySols(filename)
        
    if sys.argv[1] == "updateSols":
        updateSols(filename, rido)
