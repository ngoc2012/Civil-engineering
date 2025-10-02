# -*- coding: utf-8 -*-

from BA.Section.armELS import armELS

def armELU(MEd, b, h, d, fcd, sa, EaEb=15):
    # MEd : MNm
    # sa = fyd si diagramme horizontal ou à calculer selon valeur de es (déformation d'acier)
    # Valable pour fck <= 35MPa
    # print("Calcul d'armatures à l'ELU:")
    # print(MEd, b, d, fcd, sa)
    muybu = MEd/b/d/d/fcd

    alpha1_lim = fcd/(fcd + sa/EaEb)
    Mrb = alpha1_lim/2*(1-alpha1_lim/3)*b*d*d*fcd   # MNm

    # print("muybu = " + str(muybu))
    
    if muybu > 0.25:
        # print("Mrb = " + str(Mrb))
        # print("Besoin d'armatures comprimés :")
        A, Ap = armELS(MEd, b, h, d, fcd, sa, EaEb)
        # print A, Ap
        return armELS(MEd, b, h, d, fcd, sa, EaEb)
    else:
        alpha = 1.25*(1-pow(1-2*muybu, 0.5))
        z = d*(1-0.4*alpha)
        return (round(MEd/z/sa*10000,2), 0.0)