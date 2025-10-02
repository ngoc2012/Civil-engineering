# -*- coding: utf-8 -*-

from Core.unite import setUnite

from BA.bar import bar, encombrBar, sectionBar

from BA.Section.dispoSection import dispoSection

def rectRepArma(dispoBeton, dispoArm, materiaux):
    largeur = dispoBeton['largeur']/100      # cm => m
    enrobage = materiaux.beton.enrobage/100    # cm => m
    hauteur = dispoBeton['hauteur']/100      # cm => m

    # =====================================================================
    # Barres transversales
    barTList = []
    barTransDia = 0.0
    #print(dispoArm['barTrans'])
    for barTrans in dispoArm['barTrans']:
        #print(barTrans['diametre'])
        barTransDia = max(barTransDia, barTrans['diametre'])
        barTList.append(bar(barTrans))
    barTransEncomb = encombrBar(barTransDia)/1000         # mm => m

    # =====================================================================
    # Barres longitudinales
    barList = []
    # =====================================================================
    # Nappe supérieure
    distXYsupMax = 0.0
    # barLongSupEncombMax = 0.0
    for barLongSup in dispoArm['barLongSup']:
        barLongSupEncomb = encombrBar(barLongSup['diametre'])/1000     # mm => m
        distXYsup = enrobage + barTransEncomb + barLongSupEncomb/2 # m
        YaSup = hauteur/2 - distXYsup
        distXYsupMax = max(distXYsupMax, distXYsup)
        if barLongSup['nBars'] == 1:
            espacement = 0.0
        else:
            espacement = (largeur - 2*distXYsup)/(barLongSup['nBars']-1)  # m
        # barLongSupEncombMax = max(barLongSupEncombMax, barLongSupEncomb)
        for i in range(0,barLongSup['nBars']):
            barList.append(bar(barLongSup))
            bar0 = barList[len(barList)-1]
            bar0.nBars = 1
            bar0.getEncombr()
            bar0.start.x = -(largeur/2.0 - distXYsup) + espacement*i
            bar0.start.y = YaSup
            bar0.end.x = barList[len(barList)-1].start.x
            bar0.end.y = barList[len(barList)-1].start.y
            bar0.section = sectionBar(bar0.diametre/10)
            bar0.getTranslate()
    
    # Nappe inférieure
    distXYinfMax = 0.0
    # barLongInfEncombMax = 0.0
    for barLongInf in dispoArm['barLongInf']:
        barLongInfEncomb = encombrBar(barLongInf['diametre'])/1000     # mm => m
        distXYinf = enrobage + barTransEncomb + barLongInfEncomb/2 # m
        YaInf = -(hauteur/2 - distXYinf) # m
        distXYinfMax = max(distXYinfMax, distXYinf)
        if barLongInf['nBars'] == 1:
            espacement = 0.0
        else:
            espacement = (largeur - 2*distXYinf)/(barLongInf['nBars']-1)  # m
        # barLongInfEncombMax = max(barLongInfEncombMax, barLongInfEncomb)
        for i in range(0,barLongInf['nBars']):
            barList.append(bar(barLongInf))
            bar0 = barList[len(barList)-1]
            bar0.nBars = 1
            bar0.getEncombr()
            bar0.start.x = -(largeur/2 - distXYinf) + espacement*i
            bar0.start.y = YaInf
            bar0.end.x = barList[len(barList)-1].start.x
            bar0.end.y = barList[len(barList)-1].start.y
            bar0.section = sectionBar(bar0.diametre/10)
            bar0.getTranslate()

    # Nappes réparties
    for barLongRep in dispoArm['barLongRep']:
        for i in range(0, barLongRep['bar']['nBars']):
            for j in range(0,barLongRep['repetition']):
                YaRep = hauteur/2 - distXYsup - (j+1)*(hauteur-distXYsupMax-distXYinfMax)/(barLongRep['repetition']+1)
                distXY = enrobage + barTransEncomb + encombrBar(barLongRep['bar']['diametre'])/2000
                if barLongRep['bar']['nBars'] == 1:
                    espacement = 0.0
                else:
                    espacement = (largeur - 2*distXY)/(barLongRep['bar']['nBars']-1)  # m
                barList.append(bar(barLongRep['bar']))
                bar0 = barList[len(barList)-1]
                bar0.nBars = 1
                bar0.getEncombr()
                bar0.start.x = -(largeur/2.0 - distXY) + espacement*i
                bar0.start.y = YaRep
                bar0.end.x = barList[len(barList)-1].start.x
                bar0.end.y = barList[len(barList)-1].start.y
                bar0.section = sectionBar(bar0.diametre/10)
                bar0.getTranslate()
    
    return barList, barTList