# -*- coding: utf-8 -*-

from Pieu.pieuPortance import pieuPortance

def pieuNonArme(newPieu, rapport, perso):
    print("========================================================")
    print("********************  %s (non armé) ********************" % newPieu.nom)
    print("========================================================")	
    newPieu.sectionP.barLong.nBars = 0
    newPieu.sectionP.barLong.diametre = 0.0

    if perso['diaMini']:
        # print(newPieu.getContBetonMax(newPieu.chargeList, {'etat':'FOND', 'approche': 'COMP'}), 0.65*newPieu.fck_eff/1.5,
        #         (newPieu.getContBetonMax(newPieu.chargeList, {'etat':'FOND', 'approche': 'COMP'}) > (0.65*newPieu.fck_eff/1.5)),
        #     newPieu.getContBetonMoy(newPieu.chargeList, {'etat':'CARA', 'approche': 'COMP'}), (0.3*newPieu.fck_eff),
        #     (newPieu.getContBetonMoy(newPieu.chargeList, {'etat':'CARA', 'approche': 'COMP'}) > (0.3*newPieu.fck_eff)),
        #     ((newPieu.plateforme - newPieu.inf) > newPieu.diaList['maxLength'][newPieu.diaList['diametre'].index(newPieu.diametre)]),
        #     newPieu.plateforme - newPieu.inf,
        #     newPieu.diaList['maxLength'][newPieu.diaList['diametre'].index(newPieu.diametre)],
        #     (newPieu.diaList['diametre'].index(newPieu.diametre) < (len(newPieu.diaList['diametre'])-1)))
        while ( 
        (newPieu.getContBetonMax(newPieu.chargeList, {'etat':'FOND', 'approche': 'COMP'}) > (0.65*newPieu.fck_eff/1.5)) \
        | (newPieu.getContBetonMoy(newPieu.chargeList, {'etat':'CARA', 'approche': 'COMP'}) > (0.3*newPieu.fck_eff)) \
        | ((newPieu.plateforme - newPieu.inf) > newPieu.diaList['maxLength'][newPieu.diaList['diametre'].index(newPieu.diametre)]) 
         )\
         & (newPieu.diaList['diametre'].index(newPieu.diametre) < (len(newPieu.diaList['diametre'])-1)):
            newPieu.getNextDia()
            if "fck_eff" not in perso.keys():
                newPieu.getFckEff()	
            
            newPieu = pieuPortance(newPieu, rapport, "up")

            print(("Diamètre = {:.2f} m (L = {:.2f} (Lmax = {:.2f}), section={:.2f}, inf={:.2f}, taux={:.2f})").format(newPieu.diametre, newPieu.plateforme - newPieu.inf, newPieu.diaList['maxLength'][newPieu.diaList['diametre'].index(newPieu.diametre)], newPieu.section, newPieu.inf, newPieu.tauxTravail ))
            print(("Contrainte limite à l'ELS: {:.2f} MPa , contrainte moyenne à l'ELS: {:.2f} MPa").format(0.3*newPieu.fck_eff, newPieu.getContBetonMoy(newPieu.chargeList, {'etat':'CARA', 'approche': 'COMP'})))
            print(("Contrainte limite à l'ELU: {:.2f} MPa , contrainte maximale à l'ELU: {:.2f} MPa").format(0.65*newPieu.fck_eff/1.5, newPieu.getContBetonMax(newPieu.chargeList, {'etat':'FOND', 'approche': 'COMP'})))
            print(("Contrainte minimale à l'ELU: {:.2f} MPa").format(newPieu.getContBetonMin(newPieu.chargeList, {'etat':'FOND', 'approche': 'COMP'})))
            # print(newPieu.fck_eff, newPieu.B)

    from BA.Section.output import output
    newPieu.sectionP.out['COMP'] = dict()
    newPieu.sectionP.out['COMP']['CARA'] = output()
    # print(newPieu.chargeList)
    newPieu.sectionP.out['COMP']['CARA'].fbMoy = newPieu.getContBetonMoy(newPieu.chargeList, {'etat':'CARA', 'approche': 'COMP'})
    # print(newPieu.__class__.__name__)
    newPieu.sectionP.out['COMP']['CARA'].fbMax = newPieu.getContBetonMax(newPieu.chargeList, {'etat':'CARA', 'approche': 'COMP'})

    if perso['portance']:
    	# * =========================================================
    	# TODO: Vérifier la capacité portante
    	if "inf" not in perso.keys():
    		newPieu = pieuPortance(newPieu, rapport, "up")
    
    newPieu.sectionP.getBarsMini(perso)	
        
    return newPieu
