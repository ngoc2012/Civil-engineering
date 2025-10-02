# -*- coding: utf-8 -*-

def saDTU(diametre, fck, fe=500.0, aggressive = False, niveau = "EB", printTAB = False):
    # DTU 14 - NF P 11-221-1 §7.3.1.1
    # La majoration de 30η ne peut pas être appliquée dans le cas d'eaux saumâtres ou agressives.
    # η, ft28 en MPa, ∅ en mm, en MPa.
    # Dans le cas des sections droites tendues du côté en contact avec l'eau, trois cas doivent être distingués :
    #     — eau définie par son niveau EB : le calcul est effectué comme ci-dessus avec α ;
    #     — eau définie par son niveau EH : le calcul est effectué comme ci-dessus en substituant au coefficient α un
    #     coefficient égal à α ;
    #     — eau définie par son niveau EE : le calcul est effectué comme ci-dessus en substituant au coefficient α un
    #     coefficient égal à α .
    # - Résistance à la traction à 28 jours (BAEL A.2.1,12) et Fasciculae 62-V §A.3.1,3
    # La résistance caractéristique à la traction ftj s´obtient en appliquant à la
    # résistance conventionnelle fc définie en A.3.1,2 ci-dessus la formule préconisée par les règles B.A.E.L. (*).
    # fc = inf(fcj, fc28, fclim)/k1/k2
    ft28 = 0.6 + 0.06*fck
    # η un coefficient numérique, dit coefficient de fissuration, qui vaut 1,0 pour les ronds
    # lisses y compris les treillis soudés formés de fils tréfilés lisses et 1,6 pour les armatures à
    # haute adhérence, sauf le cas des fils de diamètre inférieur à 6 mm pour lesquels on prend 1,3.
    # BAEL - A.4.5,33
    if diametre < 6:
        neta = 1.3
    else:
        neta = 1.6
    
    alpha = 320
    if niveau == 'EH':
        alpha *= pow(2, 0.5)
    elif niveau == 'EE':
        alpha *= pow(3, 0.5)
    
    sa = alpha*pow(neta*ft28/diametre, 0.5)

    if aggressive == False:
        sa += 30*neta

    # print(diametre, fck, fe, ft28, neta, aggressive, niveau, sa, 2/3*fe)

    # if printTAB == True:
    #     from BA.bar import listDia
    #     niveaux = ['EB', 'EH', 'EE']
    #     txt = ''
    #     txt += 'fe = ' + str(fe) + '\n'
    #     txt += 'fck = ' + str(fck) + '\n'
    #     txt += 'aggressive = ' + str(aggressive) + '\n'
    #     for dia in listDia:
    #         txt += str(dia) + ' '
    #         for niv in niveaux:
    #             txt += str(round(saDTU(dia, fck, fe, aggressive, niv, printTAB = False),1)) + '  '
    #         txt += '\n'
    #     print txt

    return min(sa, 2.0/3.0*fe)