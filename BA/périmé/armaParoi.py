# -*- coding: utf-8 -*-

from Paroi.calculArmaRido import calculArmaRido
from Paroi.dispoParoi import dispoParoi
from Paroi.coupe import coupeParam, plotEtatList, enveloppeArma, plotContrainte
from Paroi.verifArmaRido import verifArmaRido
from BA.Paroi.Coupe.plotEtatArm import plotEtatArm
from BA.Paroi.Coupe.plotXib import plotXib

def armaParoi(dispoParoiList, coupes):
    import os
    for dispo in dispoParoiList:
        coupeList = []
        for coupeName in dispo['coupeList']:
            for coupeData in coupes:
                if coupeName == coupeData['name']:
                    coupeList.append(coupeParam(coupeData))
        
        # coupeList[0].param.displayPhase(3)

        dispoPar = dispoParoi(dispo['dispoParoi'])
        dispoPar.fileOutput = os.path.dirname(coupeList[0].filename) + "//" + dispo['name']
        dispoPar.action = dispo['action']
        
        if dispo['action'] != None:
            plotEtatList(coupeList, dispo['name'], False)

        if dispo['action'] == "verif":
            # Vérification des contraintes et des déformations
            verifArmaRido(coupeList)
            plotContrainte(coupeList, dispo['name'], 10)
            plotEtatArm(coupeList, dispo['name'], 'f', plotEnv = False, show = False)
            plotEtatArm(coupeList, dispo['name'], 't', plotEnv = False, show = False)
            plotXib(coupeList, dispo['name'], 'f', False)
            plotXib(coupeList, dispo['name'], 't', False)

        elif dispo['action'] in ["save", "load"]:
            

            # Calculer les armatures et sauvegarder les résultats dans un fichier
            print("Calculer les armatures et sauvegarder les résultats dans un fichier")
            calculArmaRido(dispo, coupeList)
            niveau, Afouille, Aterre = enveloppeArma(coupeList)
            dispoPar.getDispoParoi(niveau, Afouille, Aterre)

            plotEtatArm(coupeList, dispo['name'], 'f', plotEnv = False, show = False)
            plotEtatArm(coupeList, dispo['name'], 'f', plotEnv = False, show = False)

            if dispo['action'] == "load":
                # Table of alls results
                # from Core.display import display
                # display(dispoPar)
                # Poids minimal:
                n = 1
                poidsList = sorted(dispoPar.poids)
                iList = []
                for i in xrange(n):
                    if poidsList[i] not in iList:
                        iMinList = [j for j,x in enumerate(dispoPar.poids) if x==poidsList[i]]
                        for iMin in iMinList:
                            dispoPar.getCombiArm(dispoPar.At[iMin], dispoPar.Af[iMin], dispoPar.combiTerre[iMin], dispoPar.combiFouille[iMin], dispoPar.espacementList[iMin])
                            poidsTotal = str(round(dispoPar.dispoTerre[i].poids + dispoPar.dispoFouille[i].poids, 0))
                            print("Cas :" + str(iMin) + ", poids total: " + poidsTotal)
                            dispoPar.plotDispo(i, str(iMin)+"_"+poidsTotal, False)
                    iList.append(poidsList[i])