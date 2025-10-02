# -*- coding: utf-8 -*-

# Butée mobilisée admissible déterminé par pf
def butee(rapport, niveauSup, niveauInf, hauteurReduction):
    
    pfTotal = {}

    def coef(niveau, sup, inf):
        if niveau > sup:
            return 0.0
        if niveau <= inf:
            return 1.0
        return 0.5 + 0.5*(sup-niveau)/(sup - inf)

    sup1 = niveauSup-hauteurReduction
    for key in rapport.keys():
        # print(key)
        pfTotal[key] = 0.0
        for couche in rapport[key]:
            sup = min(niveauSup, couche.sup)
            inf = max(niveauInf, couche.inf)
            if sup > inf:
                # print("butee", sup, inf, sup1)
                # print("butee", key, couche.pf, sup, coef(sup, niveauSup, sup1), inf, coef(inf, niveauSup, sup1), (sup - inf), (sup - inf)*couche.pf*(coef(sup, niveauSup, sup1)/2 + coef(inf, niveauSup, sup1)/2)*100.0, pfTotal[key])

                if inf > sup1:
                    pfTotal[key] += (sup - inf)*couche.pf*(coef(sup, niveauSup, sup1)/2 + coef(inf, niveauSup, sup1)/2)*100.0
                else:
                    pfTotal[key] += (sup - sup1)*couche.pf*(coef(sup, niveauSup, sup1)/2 + 0.5)*100.0
                    pfTotal[key] += (sup1 - inf)*couche.pf*100.0
    
    return min([value for key, value in pfTotal.items()])