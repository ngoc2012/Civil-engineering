# -*- coding: utf-8 -*-

import math
def verifArmaPieu(section, chargeList, showParam = None):
    from Core.importJson import importJson
    from Core.Display.displayCLI import displayCLI
    from Core.attr import getChildAttr
    from BA.Section.verif import verif
    from BA.Section.output import output
    # output = dict()
    tolerence = 0.01
    
    # print("BA/Pieu/verifArmaPieu", section.materiaux)
    params = ['eaMin', 'ebMax', 'faMin', 'faMax', 'fbMax', 'fbMoy']
    for charge0 in chargeList:
        if charge0.etat in section.materiaux.limMat.keys():
            if charge0.approche not in section.out.keys():
                section.out[charge0.approche] = dict()
            if charge0.etat not in section.out[charge0.approche].keys():
                section.out[charge0.approche][charge0.etat] = output()
            
            for p in params:
                setattr(section.out[charge0.approche][charge0.etat], p, 0.0)

            # section.out[charge0.approche][charge0.etat].eaMin = 0.0
            # section.out[charge0.approche][charge0.etat].ebMax = 0.0
            # section.out[charge0.approche][charge0.etat].faMin = 0.0
            # section.out[charge0.approche][charge0.etat].faMax = 0.0
            # section.out[charge0.approche][charge0.etat].fbMax = 0.0
            # section.out[charge0.approche][charge0.etat].fbMoy = 0.0

    condition = True
    
    for charge0 in chargeList:
        charge0.output = output()
        if charge0.etat in section.materiaux.limMat.keys():
            if charge0.approche not in section.out.keys():
                section.out[charge0.approche] = dict()
            if charge0.etat not in section.out[charge0.approche].keys():
                section.out[charge0.approche][charge0.etat] = output()

            if (abs(charge0.N) > 0.001) | (abs(charge0.Mx) > 0.001) | (abs(charge0.My) > 0.001):
                # * ========================================
                # TODO: Vérifier la section
                # if charge0.N < 0.0:
                #     print(charge0)
                out = verif(section, charge0)
                # from BA.Section.sectionProp import contBetonMoy
                # # * ========================================
                # # ? Pour les pieux armés en flexion composée, une partie de la section ne sera pas
                # # ? en compression et les armatures vont reprendre également d'une partie de la charge
                # # ? la contrainte de compression moyenne sera moins qu'un pieu non armé.
                # out.fbMoy = contBetonMoy(out)

                for p in params:
                    # if "fbMoy" == p:
                    #     print("fbMoy", getattr(out,p), charge0.N/1000.0/(math.pi*section.diametre*section.diametre/4.0))
                    #     setattr(section.out[charge0.approche][charge0.etat], p, max(charge0.N/1000.0/(math.pi*section.diametre*section.diametre/4.0),getattr(out,p), getattr(section.out[charge0.approche][charge0.etat], p)))

                    # elif "Min" in p:
                    if "Min" in p:
                        setattr(section.out[charge0.approche][charge0.etat], p, min(getattr(out,p), getattr(section.out[charge0.approche][charge0.etat], p)))
                    else:
                        setattr(section.out[charge0.approche][charge0.etat], p, max(getattr(out,p), getattr(section.out[charge0.approche][charge0.etat], p)))
                    
                    setattr(charge0.output, p, getattr(out, p))

                # * ========================================
                # TODO: Vérifier les conditions
                limite = section.materiaux.limMat[charge0.etat]
                # print(limite)
                # print(charge0.N, out.fbMax, out.fbMoy)
                for key in limite.keys():
                    val = getattr(out, key)
                    if limite[key]['attr'] is not None:
                        attr = getChildAttr(section.materiaux, limite[key]['attr'])
                    else:
                        attr = 1.0
                    if limite[key]['compa'] == "sup":
                        if val < (limite[key]['coef'] * attr * (1.0-tolerence)):
                            print("BA/Pieu/verifArmaPieu: Erreur: A %s, la limite  %s n'est pas satisfaite, la valeur %.2f < la limite %.2f * %.2f =  %.2f" \
                                % (charge0.etat, key, val, limite[key]['coef'], attr, limite[key]['coef'] * attr))
                            condition = False
                            return False
                    elif limite[key]['compa'] == "inf":
                        if val > (limite[key]['coef'] * attr * (1.0+tolerence)):
                            condition = False
                            print("BA/Pieu/verifArmaPieu: Erreur: A %s, la limite  %s n'est pas satisfaite, la valeur %.2f > la limite %.2f * %.2f =  %.2f" \
                                % (charge0.etat, key, val, limite[key]['coef'], attr, limite[key]['coef'] * attr))
                            return False

                # section.out[charge0.approche][charge0.etat].eaMin = min(out.eaMin, section.out[charge0.approche][charge0.etat].eaMin)
                # section.out[charge0.approche][charge0.etat].ebMax = max(out.ebMax, section.out[charge0.approche][charge0.etat].ebMax)
                # section.out[charge0.approche][charge0.etat].faMin = min(out.faMin, section.out[charge0.approche][charge0.etat].faMin)
                # section.out[charge0.approche][charge0.etat].faMax = max(out.faMax, section.out[charge0.approche][charge0.etat].faMax)
                # section.out[charge0.approche][charge0.etat].fbMax = max(out.fbMax, section.out[charge0.approche][charge0.etat].fbMax)
                # section.out[charge0.approche][charge0.etat].fbMoy = max(out.fbMoy, section.out[charge0.approche][charge0.etat].fbMoy)

                
                # Vérification d'ouverture des fissures    

                # if showParam is not None:
                #     if showParam['show']:
                #         displayCLI(section.materiaux, showParam['materiaux'])
                #         displayCLI(charge0, showParam['charge'])
                #         displayCLI(out, showParam['out'])
                #         print("========================== * =============================")
    
    return condition    
