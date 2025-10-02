# -*- coding: utf-8 -*-


import uno

localContext = uno.getComponentContext()
resolver = localContext.ServiceManager.createInstanceWithContext(
				"com.sun.star.bridge.UnoUrlResolver", localContext )
ctx = resolver.resolve( "uno:socket,host=localhost,port=2002;urp;StarOffice.ComponentContext" )

smgr = ctx.ServiceManager  
oDesktop = smgr.createInstanceWithContext( 'com.sun.star.frame.Desktop',ctx)

from com.sun.star.beans import PropertyValue
PropVal = PropertyValue()
PropVal.Name = 'Hidden'
PropVal.Value = True
# C:\Users\NGUYEN\Documents\Luclak
# "file:///C:/Users/mnnguyen/Documents/Luclak/Excel/
oDoc = oDesktop.loadComponentFromURL("file:///C:/Users/mnnguyen/Documents/Luclak/Excel/pieu_86.ods", '_blank', 0, (PropVal,))

DataSheets = oDoc.getSheets()
DDCSheet = DataSheets.getByName("DDC")

# nParAppui = DDCSheet.getCellRangeByName(DDCSheet.getCellRangeByName("B3").String).DataArray
# charges = DDCSheet.getCellRangeByName(DDCSheet.getCellRangeByName("B4").String).DataArray
combi = DDCSheet.getCellRangeByName(DDCSheet.getCellRangeByName("B5").String).DataArray
results = DDCSheet.getCellRangeByName(DDCSheet.getCellRangeByName("B6").String).DataArray
ID = DDCSheet.getCellRangeByName(DDCSheet.getCellRangeByName("B7").String).DataArray
typeCharge = DDCSheet.getCellRangeByName(DDCSheet.getCellRangeByName("B8").String).DataArray
sens = DDCSheet.getCellRangeByName(DDCSheet.getCellRangeByName("B9").String).DataArray
gamma_max = DDCSheet.getCellRangeByName(DDCSheet.getCellRangeByName("B10").String).DataArray
gamma_min = DDCSheet.getCellRangeByName(DDCSheet.getCellRangeByName("B11").String).DataArray
eta0 = DDCSheet.getCellRangeByName(DDCSheet.getCellRangeByName("B12").String).DataArray
eta1 = DDCSheet.getCellRangeByName(DDCSheet.getCellRangeByName("B13").String).DataArray
eta2 = DDCSheet.getCellRangeByName(DDCSheet.getCellRangeByName("B14").String).DataArray

PieuxSheet = DataSheets.getByName("Pieux")

nom = PieuxSheet.getCellRangeByName(PieuxSheet.getCellRangeByName("U15").String).DataArray
sup = PieuxSheet.getCellRangeByName(PieuxSheet.getCellRangeByName("O15").String).DataArray
pl = PieuxSheet.getCellRangeByName(PieuxSheet.getCellRangeByName("P15").String).DataArray
pf = PieuxSheet.getCellRangeByName(PieuxSheet.getCellRangeByName("V15").String).DataArray
Em = PieuxSheet.getCellRangeByName(PieuxSheet.getCellRangeByName("W15").String).DataArray
typeSols = PieuxSheet.getCellRangeByName(PieuxSheet.getCellRangeByName("R15").String).DataArray

oDoc.close(True)

# D:\Desktop\Projets\Dream Cosmetics Extension
# C:/Users/mnnguyen/Desktop/Etudes/Dream Cosmetics Extension/Etudes
oDoc = oDesktop.loadComponentFromURL("file:///C:/Users/mnnguyen/Desktop/Etudes//Dream Cosmetics Extension/G1-1525 - Base Reactions.ods", '_blank', 0, (PropVal,))

DataSheets = oDoc.getSheets()
DDCSheet = DataSheets.getByName("Base Reactions")
charges = DDCSheet.getCellRangeByName("A4:EE79").DataArray

oDoc.close(True)

version = "Ind1"


lesTypes = ["argile-limons",   "sable-grave", "craie", "marnes-et-calcaire-marneux", "roche-alteree-et-fragmentee"]
SP1 = []
for i in range(len(nom)):
    SP1.append({"nom" : nom[i][0],  "sup":  sup[i][0],  "pl" : pl[i][0],    "pf" : pf[i][0],   "Em" : Em[i][0],    "qsCoef": 1.0,   "alpha": 1.0000, "craie" : False, "coherent" : False, "typeSol": lesTypes[int(typeSols[i][0])-1],   "ancrage": False})
    # print("{{\"nom\" : \"{}\",  \"sup\":  {},  \"pl\" : {:.2},    \"pf\" : {:.2},   \"Em\" : {:.2},    \"qsCoef\": 1.0,   \"alpha\": 1.0000, \"craie\" : False, \"coherent\" : False, \"typeSol\": \"{}\",   \"ancrage\": False}},".format(
    #     nom[i][0], sup[i][0], pl[i][0], pf[i][0], Em[i][0], lesTypes[int(typeSols[i][0])-1]))

# ==============================================================================
# ++++++++++++++++++++++++++ COMBINAISONS +++++++++++++++++++++++++++
import itertools
ID_G = [i for i in range(len(typeCharge)) if typeCharge[i][0] == "G"]
ID_Q = [x[0] for i,x in enumerate(ID) if typeCharge[i][0] == "Q"]
ID_Q = list(set(ID_Q))
ID_ACC = [x[0] for i,x in enumerate(ID) if typeCharge[i][0] == "ACC"]
ID_ACC = list(set(ID_ACC))

combiQ = []
for i in range(len(ID_Q)):
    for ID_Q0 in itertools.permutations(ID_Q, i+1):
        # print(ID_Q0)
        liste_nQ = []
        for ID_Q1 in ID_Q:
            liste_nQ.append([i for i in range(len(ID)) if ID[i][0] == ID_Q1])
        # print(liste_nQ)
        for element in itertools.product(*liste_nQ):
            # print(element)
            combiQ.append(element)

combiACC = []
for i in range(len(ID_ACC)):
    for ID_ACC0 in itertools.permutations(ID_ACC, i+1):
        # print(ID_ACC0)
        liste_nACC = []
        for ID_ACC1 in ID_ACC:
            liste_nACC.append([i for i in range(len(ID)) if ID[i][0] == ID_ACC1])
        # print(liste_nACC)
        for element in itertools.product(*liste_nACC):
            # print(element)
            combiACC.append(element)

combiList_G_Q = [ID_G + list(x) for x in combiQ]
# print(combiList_G_Q)
combiList_G_ACC_Q = [ID_G + list(x[0]) + list(x[1]) for x in itertools.product(combiACC, combiQ)]
# print(combiList_G_ACC_Q)

# ==============================================================================
# ++++++++++++++++++++++++++ CAS DE CHARGES +++++++++++++++++++++++++++
Fx_liste = dict()
N_liste = dict()

nrow = int(len(charges)/19)
ncol = int(len(charges[0])/5)

nPieux = nrow*ncol

print("Nombre de pieux total : {}".format(nPieux)) 
# nPieux = 2

cas_charges = dict()
cas_liste = ["maxNmaxFx", "minNmaxFx", "maxFxmaxN", "maxFxminN"]
etat_liste = ['FOND_MAX', 'FOND_MIN', 'CARA', 'QP', 'ACC']

chargesListeFinale = []
nom_liste = []

# file:///C:/Users/mnnguyen/Desktop/Etudes/Dream Cosmetics Extension/Etudes/
oDoc = oDesktop.loadComponentFromURL("file:///C:/Users/mnnguyen/Desktop/Etudes/Dream Cosmetics Extension/Etudes/" + version + "/tables/resultsTable.ods", '_blank', 0, (PropVal,))

DataSheets = oDoc.getSheets()
DDCSheet = DataSheets.getByName("resultsTable")
results = DDCSheet.getCellRangeByName(DDCSheet.getCellRangeByName("A1").String).DataArray

oDoc.close(True)

for nP in range(nPieux):
    irow = nP - int(nP/nrow)*nrow
    icol = int(nP/nrow)
    nom_liste.append(charges[irow*19][icol*5])
    print("Combinaison pieu : {}".format(charges[irow*19][icol*5]))
    for cas in cas_liste:
        cas_charges[cas] = dict()
        for etat in etat_liste:
            if cas in ["maxNmaxFx", "maxFxmaxN"]:
                cas_charges[cas][etat] = { "N": 0.0,  "Mx": 0.0,  "Fx": 0.0, "etat": 'FOND' if (etat in ['FOND_MAX', 'FOND_MIN']) else etat, "approche": "COMP", "pos": {"z": 0.0}}
            else:
                cas_charges[cas][etat] = { "N": 0.0,  "Mx": 0.0,  "Fx": 0.0, "etat": 'FOND' if (etat in ['FOND_MAX', 'FOND_MIN']) else etat, "approche": "TRAC", "pos": {"z": 0.0}}

    # for comb in [combiList_G_Q[0]]:
    for comb in combiList_G_Q:
        # comb = combiList_G_Q[len(combiList_G_Q)-1]

        # Position de la surcharge dominante dans la liste
        liste_Q = [i for i in comb if typeCharge[i][0] == 'Q']
        nQ1 = liste_Q[0]

        gamma_max_liste = [gamma_max[i][0] for i in comb]
        gamma_min_liste = [gamma_min[i][0] for i in comb]

        eta0_liste = [eta0[i][0] for i in comb]
        eta0_liste[nQ1] = 1.0

        eta1_liste = [eta2[i][0] for i in comb]
        eta1_liste[nQ1] = eta1[nQ1][0]

        eta2_liste = [eta2[i][0] for i in comb]

        # Fx = [charges[i][0 + nP*3] for i in comb]
        # Fy = [charges[i][1 + nP*3] for i in comb]
        # N = [charges[i][2 + nP*3] for i in comb]

        Fx = [charges[i+irow*19][2 + icol*5] for i in comb]
        Fy = [charges[i+irow*19][3 + icol*5] for i in comb]
        N = [charges[i+irow*19][4 + icol*5] for i in comb]
        
        # print(icol, irow)
        # print(Fx)
        # FOND: gamma*G + gamma*Q<1> + gamma*eta0*Q<i>
        # CARA: G + Q<1> + eta0*Q<i>
        # FREQ: G + eta1<1>*Q<1> + eta2*Q<i>
        # QP : G + eta2*Q<i>
        Fx_liste['FOND_MAX'] = pow(pow(sum(map(lambda Xi, Yi, Zi: Xi * Yi * Zi, gamma_max_liste, eta0_liste, Fx)), 2) + pow(sum(map(lambda Xi, Yi, Zi: Xi * Yi * Zi, gamma_max_liste, eta0_liste, Fy)), 2), 0.5) 
        N_liste['FOND_MAX'] = sum(map(lambda Xi, Yi, Zi: Xi * Yi * Zi, gamma_max_liste, eta0_liste, N))

        Fx_liste['FOND_MIN'] = pow(pow(sum(map(lambda Xi, Yi, Zi: Xi * Yi * Zi, gamma_min_liste, eta0_liste, Fx)), 2) + pow(sum(map(lambda Xi, Yi, Zi: Xi * Yi * Zi, gamma_min_liste, eta0_liste, Fy)), 2), 0.5) 
        N_liste['FOND_MIN'] = sum(map(lambda Xi, Yi, Zi: Xi * Yi * Zi, gamma_min_liste, eta0_liste, N))

        Fx_liste['CARA'] = pow(pow(sum(map(lambda Xi, Yi: Xi * Yi, eta0_liste, Fx)), 2) + pow(sum(map(lambda Xi, Yi: Xi * Yi, eta0_liste, Fy)), 2), 0.5) 
        N_liste['CARA'] = sum(map(lambda Xi, Yi: Xi * Yi, eta0_liste, N))

        Fx_liste['QP'] = pow(pow(sum(map(lambda Xi, Yi: Xi * Yi, eta2_liste, Fx)), 2) + pow(sum(map(lambda Xi, Yi: Xi * Yi, eta2_liste, Fy)), 2), 0.5) 
        N_liste['QP'] = sum(map(lambda Xi, Yi: Xi * Yi, eta2_liste, N))

        for etat in ['FOND_MAX', 'FOND_MIN', 'CARA', 'QP']:
            if N_liste[etat] > cas_charges['maxNmaxFx'][etat]['N']:
                cas_charges['maxNmaxFx'][etat]['N'] = N_liste[etat]
                cas_charges['maxNmaxFx'][etat]['Fx'] = Fx_liste[etat]
            elif N_liste[etat] == cas_charges['maxNmaxFx'][etat]['N']:
                if Fx_liste[etat] > cas_charges['maxNmaxFx'][etat]['Fx']:
                    cas_charges['maxNmaxFx'][etat]['N'] = N_liste[etat]
                    cas_charges['maxNmaxFx'][etat]['Fx'] = Fx_liste[etat]
            
            if N_liste[etat] < cas_charges['minNmaxFx'][etat]['N']:
                cas_charges['minNmaxFx'][etat]['N'] = N_liste[etat]
                cas_charges['minNmaxFx'][etat]['Fx'] = Fx_liste[etat]
            elif N_liste[etat] == cas_charges['minNmaxFx'][etat]['N']:
                if Fx_liste[etat] > cas_charges['minNmaxFx'][etat]['Fx']:
                    cas_charges['minNmaxFx'][etat]['N'] = N_liste[etat]
                    cas_charges['minNmaxFx'][etat]['Fx'] = Fx_liste[etat]

            if Fx_liste[etat] > cas_charges['maxFxmaxN'][etat]['Fx']:
                    cas_charges['maxFxmaxN'][etat]['N'] = N_liste[etat]
                    cas_charges['maxFxmaxN'][etat]['Fx'] = Fx_liste[etat]
            elif Fx_liste[etat] == cas_charges['maxFxmaxN'][etat]['Fx']:
                if N_liste[etat] > cas_charges['maxFxmaxN'][etat]['N']:
                    cas_charges['maxFxmaxN'][etat]['N'] = N_liste[etat]
                    cas_charges['maxFxmaxN'][etat]['Fx'] = Fx_liste[etat]
            
            if Fx_liste[etat] > cas_charges['maxFxminN'][etat]['Fx']:
                cas_charges['maxFxminN'][etat]['N'] = N_liste[etat]
                cas_charges['maxFxminN'][etat]['Fx'] = Fx_liste[etat]
            elif Fx_liste[etat] == cas_charges['maxFxmaxN'][etat]['Fx']:
                if N_liste[etat] < cas_charges['maxFxminN'][etat]['N']:
                    cas_charges['maxFxminN'][etat]['N'] = N_liste[etat]
                    cas_charges['maxFxminN'][etat]['Fx'] = Fx_liste[etat]

    # for comb in [combiList_G_ACC_Q[0]]:
    for comb in combiList_G_ACC_Q:

        # Position de la surcharge dominante dans la liste
        liste_Q = [i for i in comb if typeCharge[i][0] == 'Q']
        nQ1 = liste_Q[0]

        eta1_liste = [eta2[i][0] for i in comb]
        eta1_liste[nQ1] = eta1[nQ1][0]

        eta2_liste = [eta2[i][0] for i in comb]

        # Fx = [charges[i][0 + nP*3] for i in comb]
        # Fy = [charges[i][1 + nP*3] for i in comb]
        # N = [charges[i][2 + nP*3] for i in comb]

        Fx = [charges[i+irow*19][2 + icol*5] for i in comb]
        Fy = [charges[i+irow*19][3 + icol*5] for i in comb]
        N = [charges[i+irow*19][4 + icol*5] for i in comb]

        # ACC: G + ACC + eta1<1>*Q<1> + eta2*Q<i>
        # a faire

        # ACC, SISM: G + ACC + eta2*Q<i>
        Fx_liste['ACC'] = pow(pow(sum(map(lambda Xi, Yi: Xi * Yi, eta2_liste, Fx)), 2) + pow(sum(map(lambda Xi, Yi: Xi * Yi, eta2_liste, Fy)), 2), 0.5) 
        N_liste['ACC'] = sum(map(lambda Xi, Yi: Xi * Yi, eta2_liste, N))

        # cas_liste = ["maxNmaxFx", "minNmaxFx", "maxFxmaxN", "maxFxminN"]

        for etat in ['ACC']:
            if N_liste[etat] > cas_charges['maxNmaxFx'][etat]['N']:
                cas_charges['maxNmaxFx'][etat]['N'] = N_liste[etat]
                cas_charges['maxNmaxFx'][etat]['Fx'] = Fx_liste[etat]
            elif N_liste[etat] == cas_charges['maxNmaxFx'][etat]['N']:
                if Fx_liste[etat] > cas_charges['maxNmaxFx'][etat]['Fx']:
                    cas_charges['maxNmaxFx'][etat]['N'] = N_liste[etat]
                    cas_charges['maxNmaxFx'][etat]['Fx'] = Fx_liste[etat]
            
            if N_liste[etat] < cas_charges['minNmaxFx'][etat]['N']:
                cas_charges['minNmaxFx'][etat]['N'] = N_liste[etat]
                cas_charges['minNmaxFx'][etat]['Fx'] = Fx_liste[etat]
            elif N_liste[etat] == cas_charges['minNmaxFx'][etat]['N']:
                if Fx_liste[etat] > cas_charges['minNmaxFx'][etat]['Fx']:
                    cas_charges['minNmaxFx'][etat]['N'] = N_liste[etat]
                    cas_charges['minNmaxFx'][etat]['Fx'] = Fx_liste[etat]

            if Fx_liste[etat] > cas_charges['maxFxmaxN'][etat]['Fx']:
                    cas_charges['maxFxmaxN'][etat]['N'] = N_liste[etat]
                    cas_charges['maxFxmaxN'][etat]['Fx'] = Fx_liste[etat]
            elif Fx_liste[etat] == cas_charges['maxFxmaxN'][etat]['Fx']:
                if N_liste[etat] > cas_charges['maxFxmaxN'][etat]['N']:
                    cas_charges['maxFxmaxN'][etat]['N'] = N_liste[etat]
                    cas_charges['maxFxmaxN'][etat]['Fx'] = Fx_liste[etat]
            
            if Fx_liste[etat] > cas_charges['maxFxminN'][etat]['Fx']:
                cas_charges['maxFxminN'][etat]['N'] = N_liste[etat]
                cas_charges['maxFxminN'][etat]['Fx'] = Fx_liste[etat]
            elif Fx_liste[etat] == cas_charges['maxFxmaxN'][etat]['Fx']:
                if N_liste[etat] < cas_charges['maxFxminN'][etat]['N']:
                    cas_charges['maxFxminN'][etat]['N'] = N_liste[etat]
                    cas_charges['maxFxminN'][etat]['Fx'] = Fx_liste[etat]


    # print(comb)

    # print(Fx)
    # print(Fx, Fy, N)
    # print(gamma_max_liste)
    # print(eta0_liste)
    # print(eta1_liste)
    # print(eta2_liste)

    # print(N_liste)
    # print(Fx_liste)
    # print(cas_charges)

    # import json
    # print(json.dumps(cas_charges, sort_keys=True, indent=4))

    chargesListe = []
    for cas in cas_liste:
        for etat in etat_liste:
            if (pow(cas_charges[cas][etat]['Mx'],2) + pow(cas_charges[cas][etat]['Fx'],2) + pow(cas_charges[cas][etat]['N'],2)) > 0.0:
                chargesListe.append(cas_charges[cas][etat])
    
    chargesListeFinale.append(chargesListe)



# nParAppui_liste = [nParAppui[i][0]-1 for i in range(len(nParAppui))]

# for nP in range(nPieux):
#     chargesListe = chargesListeFinale[nP]
#     for cas_charges in chargesListe:
#         # Poids semelle:
#         cas_charges['N'] += 1.2*1.2*1.0*25
#         if nP in nParAppui_liste:
#             cas_charges['N'] /= nParAppui[nParAppui_liste.index(nP)][1]
#             cas_charges['Fx'] /= nParAppui[nParAppui_liste.index(nP)][1]

for nP in range(nPieux):
    chargesListe = chargesListeFinale[nP]
    for cas_charges in chargesListe:
        # Poids semelle:
        cas_charges['N'] += 1.2*1.2*1.0*25
        cas_charges['N'] /= results[nP][3]
        cas_charges['Fx'] /= results[nP][3]

# print([chargesListe[0]])

import sys
sys.path.insert(1, "C:\\Users\\mnnguyen\\Documents\\Luclak")

from Pieu.projet import projetPieu

donnees = {
    "pieuPerso": [
        {
            "id": {"start": 1, "end":nPieux+1},

            "typeFondation" : "MIGU",
            "pointe": False,
            "diametre": 0.20,
            "plateforme": 0.00,
            "sup": 0.00,
            "supEff": -1.00,
            "defautImpl" : 0.1,     
            "defautIncl" : 0.02,
            "controleRenforce" : False,
            "nivAncrageMini": -2.00,
            "sondages": ["SP1"],
            "maillage": 100.0,
            "tauxMax": 0.99,
            "barTrans": {
                "diaTaux": 0.4,
                "espTaux": 15.0
            },
            "diaBarsMax": 
            {
                "diaPieu" :	[	0.42, 	0.52, 	0.62, 	0.72, 	0.82, 	0.92, 	1.02],
                "diaBars":	[	20.0, 	25.0, 	25.0, 	25.0, 	25.0, 	25.0, 	40.0]
            },
            "arrets": 
            {
                "diaPieu" :		[	0.42, 	0.52, 	0.62, 	0.72, 	0.82, 	0.92, 	1.02],
                "LbarsHaut":	[	6.0, 	7.0, 	7.0, 	7.0, 	7.0, 	8.0 , 	9.0 ]
            },

            "excentrement":0.0,
            "portance": True,
            "diaMini": False
        },
    ],
    "coucheList": {
        "SP1": SP1,
    }
}

for nP in range(nPieux):
    if results[nP][2] == 1.0:
        d = { "id": {"start": nP+1, "end":nP+2},  "nom": nom_liste[nP], "arma":False,  "charges": chargesListeFinale[nP], 
        "sectionMetal": {
            "diaExt" : 88.9-1.5,   # Corrosion 1,5mm
            "ep": float(results[nP][5])-1.5,
            "beche": {
                "diaExt" : 193.7-1.5,   # Corrosion 1,5mm
                "ep": 16.0-1.5,
            }
        },
        "horz":{'redSurf': True, "calcul": False}, "nParAppui": results[nP][3]}
    else:
        d = { "id": {"start": nP+1, "end":nP+2},  "nom": nom_liste[nP], "arma":False,  "charges": chargesListeFinale[nP], 
        "sectionMetal": {
            "diaExt" : 88.9-1.5,   # Corrosion 1,5mm
            "ep": 6.3-1.5,
        },
        "horz":{'redSurf': True, "calcul": False}, "nParAppui": results[nP][3]}
    # if nP in nParAppui_liste:
    #     d["nParAppui"] = nParAppui[nParAppui_liste.index(nP)][1]
    donnees['pieuPerso'].append(d)
    # { "id": {"start": 1, "end":2},  "nom": "P1", "arma":False,  "charges": chargesListe})

table = projetPieu(donnees)

# C:\Users\mnnguyen\Desktop\Projets\Dream Cosmetics Extension
oDoc = oDesktop.loadComponentFromURL("file:///C:/Users/mnnguyen/Desktop/Etudes/Dream Cosmetics Extension/Etudes/" + version + "/tables/resultsTable.ods", '_blank', 0, (PropVal,))

DataSheets = oDoc.getSheets()
DDCSheet = DataSheets.getByName("resultsTable")
results = DDCSheet.getCellRangeByName(DDCSheet.getCellRangeByName("A1").String)

for i in range(len(table)):
    for j in range(len(table[0])):
        if type(table[i][j]) == str:
            DDCSheet.getCellByPosition(6+j,i).String = table[i][j]
        else:
            DDCSheet.getCellByPosition(6+j,i).Value = table[i][j]
# Wih X=0 (col.A) ; Y=3 (row.4)


Args = PropertyValue()
# Args.Name = 'FilterName'
# Args.Value = "StarCalc 5.0"

oDoc.storeAsURL("file:///C:/Users/mnnguyen/Desktop/Etudes/Dream Cosmetics Extension/Etudes/" + version + "/tables/resultsTable.ods", (Args,))

oDoc.close(True)
