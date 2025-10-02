# -*- coding: utf-8 -*-

def rapportCSV(param):
    
    import pandas as pd
    
    coucheList = dict()

    lesTypes = ["argile-limons",   "sable-grave", "craie", "marnes-et-calcaire-marneux", "roche-alteree-et-fragmentee"]

    import codecs

    for nameSondage in param.keys():

        coucheList[nameSondage] = readSolCSV(param[nameSondage])
        # paramSols = pd.read_csv(param[nameSondage], encoding='utf-8')

        # coucheList[nameSondage] = []

        # for i in range(len(paramSols)):
        #     if 'typeSolsDTU' in paramSols.columns:
        #         coucheList[nameSondage].append({
        #             "nom" : paramSols.iloc[i]['Nom'],
        #             "sup":  float(paramSols.iloc[i]['Toit']),  
        #             "pl" : float(paramSols.iloc[i]['pl']),
        #             "pf" : float(paramSols.iloc[i]['pf']),   
        #             "Em" : float(paramSols.iloc[i]['Em']),
        #             "alpha" : float(paramSols.iloc[i]['alpha']),
        #             "qsCoef": float(paramSols.iloc[i]['qsCoef']),
        #             "craie" : int(paramSols.iloc[i]['Craie']) != 0, 
        #             "coherent" : int(paramSols.iloc[i]['Coherent']) != 0, 
        #             "typeSol": lesTypes[int(paramSols.iloc[i]['typeSols'])-1],
        #             "typeDTU": int(paramSols.iloc[i]['typeSolsDTU']),
        #             "catDTU": int(paramSols.iloc[i]['catDTU']),
        #             "ancrage": int(paramSols.iloc[i]['Ancrage']) != 0,
        #             "gamma": float(paramSols.iloc[i]['gamma']),
        #             "phi" : float(paramSols.iloc[i]['phi']),
        #             "c" : float(paramSols.iloc[i]['c'])
        #         })
        #     else:   
        #         coucheList[nameSondage].append({
        #             "nom" : paramSols.iloc[i]['Nom'],
        #             "sup":  float(paramSols.iloc[i]['Toit']),  
        #             "pl" : float(paramSols.iloc[i]['pl']),
        #             "pf" : float(paramSols.iloc[i]['pf']),   
        #             "Em" : float(paramSols.iloc[i]['Em']),
        #             "alpha" : float(paramSols.iloc[i]['alpha']),
        #             "qsCoef": float(paramSols.iloc[i]['qsCoef']),
        #             "craie" : int(paramSols.iloc[i]['Craie']) != 0, 
        #             "coherent" : int(paramSols.iloc[i]['Coherent']) != 0, 
        #             "typeSol": lesTypes[int(paramSols.iloc[i]['typeSols'])-1],
        #             "ancrage": int(paramSols.iloc[i]['Ancrage']) != 0,
        #             "gamma": float(paramSols.iloc[i]['gamma']),
        #             "phi" : float(paramSols.iloc[i]['phi']),
        #             "c" : float(paramSols.iloc[i]['c'])
        #         })


        

    return coucheList
    
def readSolCSV(filename):

    import pandas as pd

    lesTypes = ["argile-limons",   "sable-grave", "craie", "marnes-et-calcaire-marneux", "roche-alteree-et-fragmentee"]

    couches = []
    paramSols = pd.read_csv(filename, encoding='utf-8')

    paramSols.drop([0], axis=0, inplace=True)

    # print(paramSols.columns)

    for i in range(len(paramSols)):
        couches.append({
            "nom" : paramSols.iloc[i]['Nom'],
            "sup":  float(paramSols.iloc[i]['Toit']),  
            "pl" : float(paramSols.iloc[i]['pl']),
            "pf" : float(paramSols.iloc[i]['pf']),   
            "Em" : float(paramSols.iloc[i]['Em']),
            "alpha" : float(paramSols.iloc[i]['alpha']),
            "qsCoef": float(paramSols.iloc[i]['qsCoef']),
            # "craie" : int(paramSols.iloc[i]['Craie']) != 0, 
            "typeSol": lesTypes[int(paramSols.iloc[i]['typeSols'])-1],
            "ancrage": int(paramSols.iloc[i]['Ancrage']) != 0,
            "gamma": float(paramSols.iloc[i]['gamma']),
            "phi" : float(paramSols.iloc[i]['phi']),
            "c" : float(paramSols.iloc[i]['c'])
        })

        if 'typeDTU' in paramSols.columns:
            couches[-1]['typeDTU'] = int(paramSols.iloc[i]['typeDTU'])
            couches[-1]['catDTU'] = int(paramSols.iloc[i]['catDTU'])

        if 'typeTA95' in paramSols.columns:
            couches[-1]['typeTA95'] = paramSols.iloc[i]['typeTA95']

    # print(couches)
    return couches

def readSolCSVRido(filename):
    import pandas as pd

    lesTypes = ["argile-limons",   "sable-grave", "craie", "marnes-et-calcaire-marneux", "roche-alteree-et-fragmentee"]

    couches = []
    paramSols = pd.read_csv(filename, encoding='utf-8')

    paramSols.drop([0], axis=0, inplace=True)

    txt = ""
    for i in range(len(paramSols['Nom'])):

        # print({"nom" : paramSols['nom'][i][0],  "sup":  paramSols['toit'][i][0],  "pl" : paramSols['pl'][i][0],    "pf" : paramSols['pf'][i][0],   "Em" : paramSols['Em'][i][0],    "qsCoef": 1.0,   "alpha": 1.0000, "craie" : paramSols['craie'][i][0] == 1, "coherent" : False, "typeSol": lesTypes[int(paramSols['typeSols'][i][0])-1],   "ancrage": False})

        txt += "* Sol " + str(i+1) + ": " + paramSols.iloc[i]['Nom'] + "\n"
        if i < (len(paramSols['Nom']) - 1):
            txt += "#BaseSol" + str(i+1) + "=" + str(paramSols.iloc[i+1]['Toit']) + "\n"
        else:
            txt += "#BaseSol" + str(i+1) + "=-100.0\n"

        txt += "#GammaSol" + str(i+1) + "=" + str(float(paramSols.iloc[i]['gamma'])/10.0) + "\n"
        txt += "#GammaSolS" + str(i+1) + "=" + str(float(paramSols.iloc[i]['gammaS'])/10.0) + "\n"
        txt += "#cSol" + str(i+1) + "=" + str(float(paramSols.iloc[i]['c'])/10.0) + "\n"
        txt += "#PhiSol" + str(i+1) + "=" + str(paramSols.iloc[i]['phi']) + "\n"
        txt += "#CoeffPoussSol" + str(i+1) + "=2/3\n"
        txt += "#CoeffButSol" + str(i+1) + "=-2/3\n"
        txt += "#EmS" + str(i+1) + "=" + str(round(float(paramSols.iloc[i]['Em'])*100.0, 2)) + "\n"
        txt += "#AlphaSol" + str(i+1) + "=" + str(round(paramSols.iloc[i]['alpha'], 3)) + "\n"
        txt += "#CFS" + str(i+1) + "=schmitt(EmS" + str(i+1) + ",AlphaSol" + str(i+1) + ",EIpml)/schmitt(EmS" + str(i+1) + ",AlphaSol" + str(i+1) + ",EIpmc)\n"
        txt += "***\n"

    txt += "\n"
    txt += "\n"

    for i in range(len(paramSols['Nom'])):
        txt += "* " + str(i+1) + " - " + paramSols.iloc[i]['Nom'] + "\n"
        txt += "BaseSol" + str(i+1) + " GammaSol" + str(i+1) + " GammaSolS" + str(i+1) + " 0 0 0 cSol" + str(i+1) + " PhiSol" + str(i+1) + " CoeffPoussSol" + str(i+1) + "\n"
        txt += "+ CoeffButSol" + str(i+1) + " schmitt(EmS" + str(i+1) + ", AlphaSol" + str(i+1) + ", EIpmc)/1.05\n"

    txt += "\n"
    txt += "\n"
    txt += "ela(1) TN BaseSol1 CFS1\n"
    txt += "ela(2) TN BaseSol1 CFS1\n"
    for i in range(len(paramSols['Nom'])-1):
        txt += "ela(1) BaseSol{:d} BaseSol{:d} CFS{:d}\n".format(i+1, i+2, i+2)
        txt += "ela(2) BaseSol{:d} BaseSol{:d} CFS{:d}\n".format(i+1, i+2, i+2)
    
    return txt