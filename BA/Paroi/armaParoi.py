# -*- coding: utf-8 -*-

def armaParoi(dispoParoiList, coupeList):
    import os
    from BA.Paroi.armaRido import calculArmaRido
    from BA.Paroi.DispoParoi.dispoParoi import dispoParoi
    from BA.Paroi.coupe import plotEtatList, enveloppeArma, plotContrainte
    from BA.Paroi.verifArmaRido import verifArmaRido
    from BA.Paroi.Coupe.plotEtatArm import plotEtatArm
    from BA.Paroi.Coupe.plotXib import plotXib
    
    for dispo in dispoParoiList:

        dispoPar = dispoParoi(dispo['dispoParoi'])
        dispoPar.fileOutput = os.path.dirname(coupeList[0].filename) + "//" + dispo['name']
        dispoPar.action = dispo['action']
        
        if dispo['action'] != None:
            plotEtatList(coupeList, dispo['name'], False)

        if dispo['action'] == "verif":
            # * ====================================================================
            # TODO: Vérification des contraintes et des déformations
            verifArmaRido(coupeList)
            plotContrainte(coupeList, dispo['name'], 10)
            plotEtatArm(coupeList, dispo['name'], 'f', plotEnv = False, show = False)
            plotEtatArm(coupeList, dispo['name'], 't', plotEnv = False, show = False)
            plotXib(coupeList, dispo['name'], 'f', False)
            plotXib(coupeList, dispo['name'], 't', False)

        elif dispo['action'] in ["save", "load"]:
            # * ====================================================================
            # TODO: Calculer les armatures et sauvegarder les résultats dans un fichier
            calculArmaRido(dispo, coupeList)
            niveau, Afouille, Aterre = enveloppeArma(coupeList)
            dispoPar.getDispoParoi(niveau, Afouille, Aterre)

            plotEtatArm(coupeList, dispo['name'], 'f', plotEnv = False, show = False)
            plotEtatArm(coupeList, dispo['name'], 'f', plotEnv = False, show = False)

            if dispo['action'] == "load":
                # * ====================================================================
                # TODO: Table of alls results
                # Poids minimal:
                n = 1
                poidsList = sorted(dispoPar.poids)
                iList = []
                for i in range(n):
                    if poidsList[i] not in iList:
                        iMinList = [j for j,x in enumerate(dispoPar.poids) if x==poidsList[i]]
                        for iMin in iMinList:
                            dispoPar.getCombiArm(dispoPar.At[iMin], dispoPar.Af[iMin], dispoPar.combiTerre[iMin], dispoPar.combiFouille[iMin], dispoPar.espacementList[iMin])
                            poidsTotal = str(round(dispoPar.dispoTerre[i].poids + dispoPar.dispoFouille[i].poids, 0))
                            print("Cas :" + str(iMin) + ", poids total: " + poidsTotal)
                            dispoPar.plotDispo(i, str(iMin)+"_"+poidsTotal, False)
                    iList.append(poidsList[i])