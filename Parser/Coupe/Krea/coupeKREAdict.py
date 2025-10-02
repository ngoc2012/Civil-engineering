# -*- coding: utf-8 -*-

def coupeKREAdict(coupeParam):
    # from Core.Display.displayColumn import displayColumn
    from Core.Dict.getList import txt2List
    # from Parser.Coupe.etat import etat
    # * =============================================================================
    # TODO: Enveloppe des moments des états
    # phase = resultats['ELS_Wall'][resultats['ELS_Wall']['iPhase'] == 1]
    
    output = dict()

    from Parser.Coupe.Krea.kreaResultats import kreaResultats
    resultats = kreaResultats(coupeParam['folder'] + '/' + coupeParam['nom'])

    from Parser.Coupe.Krea.kreaSYN import kreaSYN
    syntheses = kreaSYN(coupeParam['folder'] + '/' + coupeParam['nom'] + '_SYNTHESE.xml')

    from Parser.Coupe.Krea.kreaK4P import kreaK4P
    K4P = kreaK4P(coupeParam, coupeParam['folder'] + '/' + coupeParam['nom'] + '.K4P')

    output['synthese'] = syntheses
    output['K4P'] = K4P
    output['resultats'] = resultats

    # print(K4P['phases'])
    
    phase = resultats['ELS_Wall'][resultats['ELS_Wall']['iPhase'] == 1]

    output['deplacement'] = dict()
    output['deplacement']['tete'] = dict()
    output['deplacement']['max'] = 0.0
    output['deplacement']['min'] = 0.0
    output['deplacement']['tete']['max'] = 0.0
    output['deplacement']['tete']['min'] = 0.0

    etatList = []
    for etatName in ['CARA', 'FOND', 'ACC']:
        if coupeParam[etatName] != 0:
            etatList.append(etatName)
    
    # print(etatList)

    for etatName in etatList:
        output[etatName] = dict()
        
        output[etatName]['buteeSol1max'] = 0.0
        output[etatName]['buteeSol2max'] = 0.0

        output[etatName]['niveau'] = [0.0 for k in range(len(phase))]
        output[etatName]['Mmax'] = [0.0 for k in range(len(phase))]
        output[etatName]['Mmin'] = [0.0 for k in range(len(phase))]
        output[etatName]['Vmax'] = [0.0 for k in range(len(phase))]

        output[etatName]['phase'] = txt2List(coupeParam[etatName])
        # phases = getList([etat0['phases']])

        
        if etatName in ['QP', 'CARA']:
            etatKREA = "ELS_Wall"
        else:
            etatKREA = "ELU_MISS_Wall"

        for k in range(len(resultats[etatKREA])):
            iPhase = int(resultats[etatKREA].iloc[k]['iPhase'])
            i = int(resultats[etatKREA].iloc[k]['i'])    # Tronçon
            j = int(resultats[etatKREA].iloc[k]['j'])    # Bout
            niveau = float(resultats[etatKREA].iloc[k]['Z'])    # Bout

            if etatKREA == "ELS_Wall":
                M = float(resultats[etatKREA].iloc[k]['M'])
                deplacement = float(resultats[etatKREA].iloc[k]['wx'])
                # print(deplacement)
                if ((coupeParam['niveauTete'] - niveau) < 1.0) & (niveau <= coupeParam['niveauTete']): 
                    output['deplacement']['tete']['max'] = max(output['deplacement']['tete']['max'], deplacement)
                    output['deplacement']['tete']['min'] = min(output['deplacement']['tete']['min'], deplacement)
                else:
                    output['deplacement']['max'] = max(output['deplacement']['max'], deplacement)
                    output['deplacement']['min'] = min(output['deplacement']['min'], deplacement)
                # print(output['deplacement'])

            elif etatKREA == "ELU_MISS_Wall":
                M = float(resultats[etatKREA].iloc[k]['Md'])

            ind = 2*(i-1)+j-1
            
            Mmax = 0.0
            Mmin = 0.0
            Vmax = 0.0

            if iPhase in output[etatName]['phase']:
                

                output[etatName]['niveau'][ind] = niveau
                output[etatName]['Mmax'][ind] = max(output[etatName]['Mmax'][ind], M)
                output[etatName]['Mmin'][ind] = min(output[etatName]['Mmin'][ind], M)
                if etatKREA == "ELS_Wall":
                    output[etatName]['Vmax'][ind] = max(output[etatName]['Vmax'][ind], abs(float(resultats[etatKREA].iloc[k]['V'])))
                elif etatKREA == "ELU_MISS_Wall":
                    output[etatName]['Vmax'][ind] = max(output[etatName]['Vmax'][ind], abs(float(resultats[etatKREA].iloc[k]['Vd'])))

                output[etatName]['buteeSol1max'] = 0.0
                output[etatName]['buteeSol2max'] = 0.0

            # niveau1 += 1
        # self.etatList[etatName] = newEtat
        # print(newEtat.deplacement)
        # print(self.niveau)
        # from Core.display import displayColumn
        # displayColumn([newEtat.niveau, newEtat.deplacement, newEtat.Mmax, newEtat.Mmin, newEtat.Vmax])

    # print(output['deplacement'])
    # * =============================================================================
    # TODO: Décaler le diagramme de moments
    from BA.Diagramme.arret import decalerMoment   
    # print("Décaler les moments...").decode('utf-8') 
    for etatName in etatList:
        # decalerMaxMmin(etat0, 0.8*self.Eppm)

        output[etatName]['MmaxDecale'] = decalerMoment(output[etatName]['niveau'], output[etatName]['Mmax'], coupeParam['epaisseur'])
        output[etatName]['MminDecale'] = decalerMoment(output[etatName]['niveau'], output[etatName]['Mmin'], coupeParam['epaisseur'])
    
    return output