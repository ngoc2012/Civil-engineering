# -*- coding: utf-8 -*-

def rapportODS(param):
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
    
    data = dict()

    oDoc = oDesktop.loadComponentFromURL("file:///" + param['filename'], '_blank', 0, (PropVal,))

    DataSheets = oDoc.getSheets()

    coucheList = dict()

    lesTypes = ["argile-limons",   "sable-grave", "craie", "marnes-et-calcaire-marneux", "roche-alteree-et-fragmentee"]

    for j in range(DataSheets.Count):
        MySheet = DataSheets[j]
        # print(MySheet.Name)
        rangeListe = MySheet.getCellRangeByName(param['param']['range']).DataArray

        for profil in param['param']['profil']:
            paramSols = dict()
            for i, key in enumerate(param['param']['liste']):
                rangeName = MySheet.getCellRangeByName(rangeListe[0][i]).DataArray[profil-1][0]
                # print(profil-1, rangeListe[0][i], rangeName)
                # print("smt")
                paramSols[key] = MySheet.getCellRangeByName(rangeName).DataArray
                # print("smt")
            
            nameSondage = MySheet.Name + '_' + str(profil)

            coucheList[nameSondage] = []

            for i in range(len(paramSols['nom'])):
                # coucheList[MySheet.Name].append({"nom" : nom[i][0],  
                # "sup":  sup[i][0],  "pl" : pl[i][0],    "pf" : pf[i][0],   
                # "Em" : Em[i][0],    "qsCoef": 1.0,   "alpha": 1.0000, 
                # "craie" : False, "coherent" : False, 
                # "typeSol": lesTypes[int(typeSols[i][0])-1],   "ancrage": False})
                coucheList[nameSondage].append({"nom" : paramSols['nom'][i][0],
                "sup":  paramSols['toit'][i][0],  "pl" : paramSols['pl'][i][0],
                "pf" : paramSols['pf'][i][0],   "Em" : paramSols['Em'][i][0],
                "qsCoef": 1.0,   "alpha": 1.0000, "craie" : paramSols['craie'][i][0] == 1, 
                "coherent" : False, "typeSol": lesTypes[int(paramSols['typeSols'][i][0])-1],   
                "ancrage": False})


            # for i in range(len(paramSols['nom'])):

                # print({"nom" : paramSols['nom'][i][0],  "sup":  paramSols['toit'][i][0],  "pl" : paramSols['pl'][i][0],    "pf" : paramSols['pf'][i][0],   "Em" : paramSols['Em'][i][0],    "qsCoef": 1.0,   "alpha": 1.0000, "craie" : paramSols['craie'][i][0] == 1, "coherent" : False, "typeSol": lesTypes[int(paramSols['typeSols'][i][0])-1],   "ancrage": False})

                # print("* Sol " + str(i+1) + ": " + paramSols['nom'][i][0])
                # if i < (len(paramSols['nom']) - 1):
                #     print("#BaseSol" + str(i+1) + "=" + str(paramSols['toit'][i+1][0]))
                # else:
                #     print("#BaseSol" + str(i+1) + "=-100.0")
                # print("#GammaSol" + str(i+1) + "=" + str(paramSols['gamma'][i][0]))
                # print("#GammaSolS" + str(i+1) + "=" + str(paramSols['gammaS'][i][0]))
                # print("#cSol" + str(i+1) + "=" + str(paramSols['c'][i][0]/10.0))
                # print("#PhiSol" + str(i+1) + "=" + str(paramSols['phi'][i][0]))
                # print("#CoeffPoussSol" + str(i+1) + "=2/3")
                # print("#CoeffButSol" + str(i+1) + "=-2/3")
                # print("#EmSol" + str(i+1) + "=" + str(paramSols['Em'][i][0]*100.0))
                # print("#AlphaSol" + str(i+1) + "=" + str(paramSols['alpha'][i][0]))
                # print("#CoeffFluSol" + str(i+1) + "=schmitt(EmSol" + str(i+1) + ",AlphaSol" + str(i+1) + ",EIpml)/schmitt(EmSol" + str(i+1) + ",AlphaSol" + str(i+1) + ",EIpmc)")
                # print("***")

                # print("* " + str(i+1) + " - " + paramSols['nom'][i][0])
                # print("BaseSol" + str(i+1) + " GammaSol" + str(i+1) + " GammaSolS" + str(i+1) + " 0 0 0 cSol" + str(i+1) + " PhiSol" + str(i+1) + " CoeffPoussSol" + str(i+1))
                # print("+ CoeffButSol" + str(i+1) + " schmitt(EmSol" + str(i+1) + ", AlphaSol" + str(i+1) + ", EIpmc)/1.05")

    oDoc.close(True)

    return coucheList
    
