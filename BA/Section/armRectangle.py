# -*- coding: utf-8 -*-

from Core.unite import setUnite

from BA.Section.armELU import armELU
from BA.Section.armELS import armELS

def armRectangle(section0, charge0, cdg = 2.0):
    # cdg: diamètre encombrant des cadres + 1/2 diamètre barre principale
    beton = section0.materiaux.beton
    arma = section0.materiaux.arma
    largeur = setUnite(section0, "largeur", "m")
    hauteur = setUnite(section0, "hauteur", "m")
    enrobage = setUnite(beton, "enrobage", "m")

    if (charge0.Mx > 0.0):
        Mx = setUnite(charge0, 'Mx', "MNm")
        N = setUnite(charge0, 'N', "MNm")
        if charge0.etat in ["FOND", "ACC"]:
            return armELU(Mx, largeur, hauteur, hauteur-enrobage-cdg/100.0, beton.fcd[charge0.etat], arma.fyd[charge0.etat], arma.Ea/beton.Eb[charge0.etat])
        if charge0.etat in ["CARA", "QP", "FREQ"]:
            return armELS(Mx, largeur, hauteur, hauteur-enrobage-cdg/100.0, beton.sbc, arma.fyd[charge0.etat], arma.Ea/beton.Eb[charge0.etat])
        return 0.0, 0.0
    else:
        return 0.0, 0.0