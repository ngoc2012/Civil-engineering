# -*- coding: utf-8 -*-

def coupeRIDO(paramLST, phases, etats, hSection):
    
    from Core.Dict.getList import txt2List
  
    from Parser.Coupe.Rido.donneesRidoJson import donneesRidoJson
    # data = donneesRidoJson(coupeParam)

    output = dict()
    # output['deplacement'] = dict()
    # output['deplacement']['tete'] = dict()
    # output['deplacement']['max'] = 0.0
    # output['deplacement']['min'] = 0.0
    # output['deplacement']['tete']['max'] = 0.0
    # output['deplacement']['tete']['min'] = 0.0

    # etatList = []
    # for etatName in ['CARA', 'FOND', 'ACC']:
    #     if coupeParam[etatName] != 0:
    #         etatList.append(etatName)

    for etatName in etats.keys():
        output[etatName] = dict()
        
        # output[etatName]['buteeSol1max'] = 0.0
        # output[etatName]['buteeSol2max'] = 0.0

        output[etatName]['niveau'] = set()
        output[etatName]['Mmax'] = dict()
        output[etatName]['Mmin'] = dict()
        output[etatName]['Vmax'] = dict()

        # output[etatName]['phase'] = txt2List(coupeParam[etatName])
 
        # output['deplacement'] = dict()
        # output['deplacement']['tete'] = dict()
        # output['deplacement']['max'] = 0.0
        # output['deplacement']['min'] = 0.0
        # output['deplacement']['tete']['max'] = 0.0
        # output['deplacement']['tete']['min'] = 0.0

    for phase in phases:
        iPhase = int(phase['id'])
        for niveau, row in phase['table'].items():
            # if (iPhase in etats['CARA']['phases']) | (iPhase in etats['FOND']['phases']):
            #     output['deplacement']['max'] = max(output['deplacement']['max'], row['deplacement'])
            #     output['deplacement']['min'] = min(output['deplacement']['min'], row['deplacement'])
            #     if ((paramLST['param']['ASpm'] - niveau) < 1.0) & (niveau <= paramLST['param']['ASpm']):
            #         output['deplacement']['tete']['max'] = max(output['deplacement']['tete']['max'], row['deplacement'])
            #         output['deplacement']['tete']['min'] = min(output['deplacement']['tete']['min'], row['deplacement'])

            for etatName, etat in etats.items():
                coef = 1.0
                if etatName == 'FOND':
                    coef = 1.35
                if iPhase in etat['phases']:
                    if niveau not in output[etatName]['niveau']:
                        output[etatName]['niveau'].add(niveau)
                        output[etatName]['Mmax'][niveau] = 0.0
                        output[etatName]['Mmin'][niveau] = 0.0
                        output[etatName]['Vmax'][niveau] = 0.0

                    output[etatName]['Mmax'][niveau] = max(output[etatName]['Mmax'][niveau], coef*row['M'])
                    output[etatName]['Mmin'][niveau] = min(output[etatName]['Mmin'][niveau], coef*row['M'])
                    output[etatName]['Vmax'][niveau] = max(max(output[etatName]['Vmax'][niveau], coef*row['V']), -coef*row['V'])
                    
                    # output[etatName]['buteeSol1max'] = max(output[etatName]['buteeSol1max'], phase['butee']['sol1'])
                    # output[etatName]['buteeSol2max'] = max(output[etatName]['buteeSol2max'], phase['butee']['sol2'])
    
    from BA.Diagramme.arret import decalerMoment
    for etatName in etats.keys():
        listZ = list(output[etatName]['niveau'])				
        listZ = sorted(listZ, reverse=True)
        output[etatName]['niveau'] = listZ
        output[etatName]['Mmax'] = [output[etatName]['Mmax'][niv] for niv in listZ]
        output[etatName]['Mmin'] = [output[etatName]['Mmin'][niv] for niv in listZ]
        output[etatName]['Vmax'] = [output[etatName]['Vmax'][niv] for niv in listZ]

        # * =============================================================================
        # TODO: Décaler le diagramme de moments
        output[etatName]['MmaxDecale'] = decalerMoment(output[etatName]['niveau'], output[etatName]['Mmax'], hSection)
        output[etatName]['MminDecale'] = decalerMoment(output[etatName]['niveau'], output[etatName]['Mmin'], hSection)
        
    return output