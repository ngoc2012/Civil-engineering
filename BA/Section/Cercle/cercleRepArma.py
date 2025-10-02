# -*- coding: utf-8 -*-

def cercleRepArma(dispo):
    import math
    from BA.bar import bar, encombrBar, sectionBar
    diametre = dispo.diametre          # cm => m
    enrobage = dispo.enrobage/100    # cm => m

    # =====================================================================
    # TODO: Barres transversales
    barTList = bar()
    barTList.diametre = dispo.barTrans.diametre
    barTransEncomb = encombrBar(barTList.diametre)

    # * =====================================================================
    # TODO: Barres longitudinales
    barList = []
    nBars = dispo.barLong.nBars
    # print nBars
     
    for i in range(nBars):
        
        newbar = bar()
        newbar.diametre = dispo.barLong.diametre
        newbar.nBars = 1
        newbar.getEncombr()

        phi = (0.5 + i)*360/nBars   # °
        distXY = enrobage + barTransEncomb/1000.0 + newbar.encombrant/2/1000.0
        rayon = diametre/2 - distXY

        newbar.start.x = math.sin(math.radians(phi)) * rayon
        newbar.end.x = math.sin(math.radians(phi)) * rayon
        newbar.start.y = math.cos(math.radians(phi)) * rayon
        newbar.end.y = math.cos(math.radians(phi)) * rayon
        newbar.section = sectionBar(newbar.diametre/10.0)
        barList.append(newbar)
    return barList, barTList