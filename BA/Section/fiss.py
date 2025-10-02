# -*- coding: utf-8 -*-

def fiss(section, charge, fibreTendu = "-y"):
    """
    =============== Espacement maximal des fissures =============================
    Lorsque les armatures adhérentes sont disposées dans la zone tendue avec un entraxe suffisamment faible
    (espacement<=5(c+phi/2)), l'espacement final maximal des fissures peut être calculé au moyen de l'Expression (7.11)
    (voir Figure 7.2)
    """
    phi1 = 0
    phi2 = 0
    for bar in section.dispo.barList:
        if bar.fa < 0:
            phi1 += bar.nBars*bar.diametre*bar.diametre
            phi2 += bar.nBars*bar.diametre
    phi = phi1/phi2
    k1 = 0.8
    """
    k1 est un coefficient qui tient compte des propriétés d'adhérence des armatures adhérentes :
        = 0,8 pour les barres à haute adhérence
        = 1,6 pour les armatures ayant une surface effectivement lisse (armatures de précontrainte, par exemple)
    """
    k2 = 0.5    # flexion 
    """
    k2 est un coefficient qui tient compte de la distribution des déformations :
        = 0,5 en flexion
        = 1,0 en traction pure.
    Dans le cas d'une traction excentrée ou pour certaines zones localisées, il convient d'utiliser des valeurs intermé-
    diaires de k2 que l'on peut déterminer de la manière suivante :
    k2 = (e1 + e2)/(2*e1)                       (7.13)
    où e1 est le plus grand et e2 le plus petit allongement relatif en fibre extrême, la section étant supposée fissurée

    k3 à utiliser est celle recommandée pour
    des enrobages inférieurs ou égaux à 25 mm. Pour des enrobages plus grands, la valeur de k3 à utiliser est
    k3 = 3,4 (25 / c)2/3 (c en mm).
    """
    k3 = 3.4
    k4 = 0.425
    c = 
    # c est l'enrobage des armatures longitudinales
    sr_max = k3*c + k1*k2*k4*phi/qp_eff     # NF EN 1992-1-1 §7.3.4 (3)

    """
    Cas non traité:
    Lorsque l'espacement des armatures adhérentes excède 5(c + phi/2) (voir Figure 7.2) ou lorsqu'il n'y a pas d'armatures adhérentes à l'intérieur du béton tendu, on peut définir une limite supérieure à l'ouverture des fissures en
    admettant un espacement maximal des fissures :
    sr,max = 1,3 (h – x)
    """

    """
    s_s est la contrainte dans les armatures de béton armé tendues, en supposant la section fissurée. Dans le cas
    des éléments en béton précontraint par pré-tension, s_s peut être remplacée par delta s_p, variation de contrainte
    dans les armatures de précontrainte depuis l'état correspondant à l'absence de déformation du béton au
    même niveau
    a_e 
    """
    a_e = Ea/Ecm
    ro_pEff = (As + xi1*Ap_p)/A_cEff
    """
    
    Ac,eff est l'aire de la section effective de béton autour des armatures tendues, c'est-à-dire l'aire de la section de
    béton autour des armatures de traction, de hauteur hc,ef, où hc,ef est la plus petite des trois valeurs ci-après :
    2,5(h – d), (h – x)/3 ou h/2 (voir Figure 7.1)

    xi1 est le rapport de la capacité d'adhérence des armatures de précontrainte à la capacité d'adhérence des
    armatures de béton armé, corrigé du rapport de leurs diamètres :

    La section As doit se lire A's et représente la section des armatures de béton armé situées dans la section Ac,eff :
    Dans le cas d’éléments précontraints :
        — la limite de (h – x)/3 pour le calcul de Ac,eff n’est pas applicable ;
        — delta s_p est la variation de contrainte dans les armatures de précontrainte depuis l’état correspondant à l’absence
        de déformation du béton au même niveau jusqu’à la limite élastique fp0,1k.
    """
    return sr_max*max(s_s-kt*f_ctEff/ro_pEff(1+a_e*ro_pEff),0.6*s_s)/Es
