# -*- coding: utf-8 -*-

# Effet d'ombre:
def Graux(BL):
    n =   [0.24, 0.46, 0.68, 0.84, 0.92, 1.0, 1.0]
    BL0 = [0.0,  0.1,  0.2,  0.3,  0.4,  0.5, 1.0]
    from Core.Table.table import rowInter
    return rowInter(BL, BL0, n)

def getNuance(sAcier):
    nuanceAcier = [235, 275, 355]
    if sAcier > max(nuanceAcier):
        return nuanceAcier[-1]
    i = 0
    while sAcier > nuanceAcier[i]:
        i += 1
    return nuanceAcier[i]
