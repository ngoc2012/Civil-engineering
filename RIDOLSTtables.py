# -*- coding: utf-8 -*-

#  'utf-8' 'latin-1' or 'iso-8859-1'


# * ===========================================================================
# TODO: Get the results tables (phases) in files LST Rido
def RIDOLSTtables(filename, paramLST=None, depList=None):
    import re
    # from Parser.Rido.elements import phaseRido, niveauRIDO, appuiRIDO

    phases = []
    currentPhaseId = 0
    # description = []
    lastRow = [0]
    kranzLit = 0
    with open(filename, encoding='latin-1') as f:
        # with open(filename, encoding='utf-8') as f:
        lineNumber = 0
        for line in f:
            lineNumber += 1
            # * ===========================================================================
            # TODO: Phase description
            #00000000001111111111222222222233333333334444444444555555555566666666667777777777888888888899999999990000000000111111111122222222223
            #01234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890
            #                  * "Réalisation de la Paroi Moulée"   
            #                  * "Excavation pour mise en oeuvre de B1"  
            #                  * "Mise en oeuvre B1"      
            # if re.match(r"                  \*", line):
            if line[:21] == '                  * "':
                # p = re.compile(r"(\s*\*)|(\n)") # Enlever newline à la fin
                # description.append(p.sub("", line))
                # description = p.sub("", line)
                description = line[21:(len(line)-1)]

                # Remove all blank at the end
                i = len(description) - 1
                while description[i] == " ":
                    i -= 1
                i = max(i,1)
                description = description[:i]

                if len(phases) > 0:
                    phases[-1]['description'] = description

            
            
            def initialPhase(idNumber):
                return {
                    'id': idNumber,
                    'description': "",
                    'table': {},
                    'appuis': [],
                    'butee': {},
                    'commentaire': "",
                    'Mmax': 0.0,
                    'Mmin': 0.0,
                    'Nmax': 0.0,
                    'Nmin': 0.0,
                    'Vmax': 0.0,
                    'Vmin': 0.0,
                    'dMax': 0.0,
                    'dTeteMax': 0.0,
                    'deplacements': {},
                    'buteeSol1': 0.0,
                    'buteeSol2': 0.0,
                    'buteeTotalSol1': 0.0,
                    'buteeTotalSol2': 0.0,
                    'FFsol1': 10000.0,
                    'FFsol2': 10000.0,
                    'kranz': 10.0,
                    'kranzLit': 0,
                    'p1Vmax': 0.0,  # Pression sur hauteur vue
                    'charges': []
                }
            # * ===========================================================================
            # TODO: Numéro de la phase
            #00000000001111111111222222222233333333334444444444555555555566666666667777777777888888888899999999990000000000111111111122222222223
            #01234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890
            #                                      **  PHASE de CALCUL No  9 / PHASE de TRAVAUX No  8  **
            #                                      **  PHASE de CALCUL No 10 / PHASE de TRAVAUX No  8  **
            #                                                         **  PHASE No  5  **
            # if line[0:5] == "PHASE":
            if line[:60] == "                                      **  PHASE de CALCUL No":
                if currentPhaseId != int(line[60:64]):
                    currentPhaseId = int(line[60:64])
                    phases.append(dict())
                    phases[-1] = initialPhase(int(line[60:64]))
                    # description = []
            if line[:69] == "                                                         **  PHASE No":
                if currentPhaseId != int(line[69:74]):
                    currentPhaseId = int(line[69:74])
                    phases.append(dict())
                    phases[-1] = initialPhase(int(line[69:74]))
                    # description = []

            # * ===========================================================================
            #00000000001111111111222222222233333333334444444444555555555566666666667777777777888888888899999999990000000000111111111122222222223
            #01234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890
            #* SURCHARGE DE CAQUOT SUR SOL 1 =     1.500 T/m2  
            if line[:29] ==  "* SURCHARGE DE CAQUOT SUR SOL":  
                phases[-1]['charges'].append({
                    'type': 'Caquot',  # "but" ou "tir"
                    'cote': line[30],
                    'F': float(line[33:44]),
                })
            # * ===========================================================================
            # TODO: Table des résultats de la phase
            if line[0] == "|":
                if (re.match(r"\s*-*\d\s*", line[62:65]) != None) | (re.match(r"\s*-*\d\s*", line[81:88]) != None):    # 63 exactement (ex: -1, 2,1,0)
                    # * ===========================================================================
                    # TODO: Analyse chaque ligne de la table
                    currentPhase = phases[len(phases)-1]
                    # 00000000001111111111222222222233333333334444444444555555555566666666667777777777888888888899999999990000000000111111111122222222223
                    # 01234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890
                    # |  NIVEAU | DEPLAC.  ROTAT.  MOMENT  EF.TR. EF.VERT CH.REP. | ETAT PRES.  SURCH.  ELAST. | ETAT PRES.  SURCH.  ELAST. | NO  CHARGE |
                    #       0       1       2       3        4        5     6         7   8       9       10       11   12      13      14    15    16
                    start = [2, 12, 20, 27, 35, 43, 51, 62, 66, 72, 81, 91,  94, 103, 110, 119, 123]
                    end =   [9, 19, 27, 35, 43, 51, 59, 66, 72, 81, 88, 94, 101, 109, 117, 122, 130]
                    txt = [line[start[i]:end[i]] for i in range(len(start))]
                    tableRow = []
                    for i, t in enumerate(txt):
                        if re.search(r"\d", t):
                            tableRow.append(float(t))
                        else:
                            if (len(phases[-1]['table'].keys()) > 0) & (i not in [15, 16]):
                                tableRow.append(lastRow[i])
                            else:
                                tableRow.append(0)
                        

                    # * ===========================================================================
                    # TODO: Valeurs de chaque ligne
                    
                    phases[-1]['table'][tableRow[0]] = {
                        'niveau': tableRow[0],
                        'deplacement': tableRow[1],
                        'rotation': tableRow[2],
                        'M': tableRow[3],
                        'V': tableRow[4],
                        'N': tableRow[5],
                        'chargeRepartie': tableRow[6],
                        'sol1': {
                            'etat': tableRow[7],
                            'pression': tableRow[8],
                            'surcharge': tableRow[9],
                            'kh': tableRow[10],
                        },
                        'sol2': {
                            'etat': tableRow[11],
                            'pression': tableRow[12],
                            'surcharge': tableRow[13],
                            'kh': tableRow[14],
                        },
                    }
                    
                    if paramLST != None:
                        for fmc in paramLST['efforts']:
                            
                            if fmc['niveau'] == tableRow[0]:
                                if fmc['prePhase'] == currentPhaseId:
                                    fmc['dep'][0] = tableRow[1]
                                if fmc['phase'] == currentPhaseId:
                                    fmc['dep'][1] = tableRow[1]
                                
                                if tableRow[15] != 0:
                                    fmc['preCharge'] = float(tableRow[16])


                    # Phase 1 pas d'écran mais déplacement important
                    
                    phases[-1]['Mmax'] = max(phases[-1]['Mmax'], tableRow[3])
                    phases[-1]['Mmin'] = min(phases[-1]['Mmin'], tableRow[3])
                    phases[-1]['Vmax'] = max(phases[-1]['Vmax'], tableRow[4])
                    phases[-1]['Vmin'] = min(phases[-1]['Vmin'], tableRow[4])
                    phases[-1]['Nmax'] = max(phases[-1]['Nmax'], tableRow[5])
                    phases[-1]['Nmin'] = min(phases[-1]['Nmin'], tableRow[5])
                    
                    if tableRow[7] == 0:
                        phases[-1]['FFsol1'] = min(phases[-1]['FFsol1'], tableRow[0])
                    
                    if tableRow[11] == 0:
                        phases[-1]['FFsol2'] = min(phases[-1]['FFsol2'], tableRow[0])

                    if paramLST != None:
                        tete = min(paramLST['param']['ASpm'], paramLST['param']['plateforme'])
                        if (abs(tableRow[3]) > 0):
                            if tableRow[0] < paramLST['param']['ASpm']:
                                phases[-1]['dMax'] = max(phases[-1]['dMax'], tableRow[1])
                                
                        if depList != None:
                            for n in depList:
                                if n not in phases[-1]['deplacements'].keys():
                                    phases[-1]['deplacements'][n] = 0.0
                                if abs(tableRow[0] - n) < 0.01:
                                    phases[-1]['deplacements'][n] = max(phases[-1]['deplacements'][n], tableRow[1])

                        if (tableRow[0] > (tete - 0.02)) & (tableRow[0] <= tete) & (line[27:35].replace(" ","") != ""):
                            phases[-1]['dTeteMax'] = max(phases[-1]['dTeteMax'], tableRow[1])

                        if tableRow[11] == 0:
                            # print(tableRow[11], tableRow[8], phases[-1]['p1Vmax'])
                            phases[-1]['p1Vmax'] = max(phases[-1]['p1Vmax'], tableRow[8])

                    # * ===========================================================================
                    # TODO: Effort des appuis
                    if tableRow[15] != 0:
                        # * Appliquer aux éléments phase()
                        if len(lastRow) > 0:
                            niveau = float(lastRow[0])
                        else:
                            niveau = float(tableRow[0])

                        # appui0 = [a for a in phases[-2]['appuis']]
                        # if len(appui0) == 0:
                        #     appui0 = [{
                        #         'charge': 0.0,
                        #         'deplacement': phases[-2]['table'][tableRow[0]]['deplacement'],
                        #         'K': 0.0
                        #     }]

                        # if abs(float(lastRow[1]) - appui0[0]['deplacement']) > 0:
                        #     Kphase = 1000.0*(float(tableRow[16]) - appui0[0]['charge'])/(float(lastRow[1]) - appui0[0]['deplacement'])
                        # else:
                        #     Kphase = appui0[0]['K']

                        phases[-1]['appuis'].append({
                            'id': tableRow[15],
                            'niveau': niveau,
                            'charge': float(tableRow[16]),
                            'deplacement': float(lastRow[1]),
                            'K': 0.0,
                        })

                        if paramLST != None:
                            for appui in paramLST['appuis']:
                                if appui['id'] == tableRow[15]:                                    
                                    appui['FELU'] = min(appui['FELU'], tableRow[16])
                                    appui['montage'] = min(appui['montage'], phases[-1]['id'])
                                    appui['demontage'] = max(appui['demontage'], phases[-1]['id'])
                                    phases[-1]['appuis'][-1]['type'] = appui['type']
                                    phases[-1]['appuis'][-1]['angle'] = appui['angle']
                                    phases[-1]['appuis'][-1]['Lu'] = appui['Lu']
                                    phases[-1]['appuis'][-1]['Ll'] = appui['Ll']
                                    phases[-1]['appuis'][-1]['Ls'] = appui['Ls']
                    
                    lastRow = tableRow
            
            # * ===========================================================================
            # TODO: Coefficients de butée
            #0000000001111111111222222222233333333334444444444555555555566666666667777777777888888888899999999990000000000111111111122222222223
            #1234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890
            # RAPPORT (REACTION EFFECTIVE)/(REACTION PASSIVE) POUR LE SOL 2 = 0.713 = (.02 T/m)/(.02 T/m)
            if line[0:29] == " RAPPORT (REACTION EFFECTIVE)":
                if int(line[60:63]) == 1:
                    phases[-1]['butee']['sol1'] = float(line[64:70])
                    phases[-1]['buteeSol1'] = float(line[64:70])
                    phases[-1]['buteeTotalSol1'] = float(line[74:].split("T/m)/(")[0])
                    
                if int(line[60:63]) == 2:
                    try:
                        phases[-1]['butee']['sol2'] = float(line[64:70])
                        phases[-1]['buteeSol2'] = float(line[64:70])
                        phases[-1]['buteeTotalSol2'] = float(line[74:].split("T/m)/(")[0])
                    except ValueError:
                        phases[-1]['butee']['sol2'] = 0.0
                        phases[-1]['buteeSol2'] = 0.0
                        phases[-1]['buteeTotalSol2'] = 0.0

                    # currentPhase.buteeSol2 = float(line[64:70])
                # (36.13 T/m)/(381.15 T/m)
            if line == " SIMPLEMENT INDICATIF\n":
                keysButee = list(phases[-1]['butee'].keys())
                phases[-1]['butee'][keysButee[-1]+'txt'] = str(phases[-1]['butee'][keysButee[-1]]) + " (SI)"
                phases[-1]['butee'][keysButee[-1]] = 0.0
                phases[-1]['buteeS' + keysButee[-1][1:]] = 0.0
            
            # if line == " SANS INTERET CAR EN TOUT OU PARTIE LA PRESSION DU SOL < LA PRESSION DES TERRES AU REPOS\n":
            #     keysButee = list(phases[-1]['butee'].keys())
            #     # print("2",currentPhaseId, keysButee)
            #     phases[-1]['butee'][keysButee[-1]+'txt'] = str(phases[-1]['butee'][keysButee[-1]]) + " (SO)"
            #     phases[-1]['butee'][keysButee[-1]] = 0.0
            #     phases[-1]['buteeS' + keysButee[-1][1:]] = 0.0
            #                  0000000001111111111222222222233333333334444444444555555555566666666667777777777888888888899999999990000000000111111111122222222223
            #                  1234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890
            if line[0:44] ==  "    MASSIF DE KRANZ POUR LES TIRANTS NUMERO ":
                kranzLit = int(line[44:46])
                # print(line, kranzLit)

            if line[0:13] ==  "        RATIO":
                # print(lineNumber, line)
                
                if (line[42:47] != "*****"):
                #     phases[-1]['kranz'] = 1.0
                # else:
                    if float(line[41:47]) < phases[-1]['kranz']:
                        phases[-1]['kranzLit'] = kranzLit
                    phases[-1]['kranz'] = min(phases[-1]['kranz'], float(line[41:47]))
            
           
            # * ===========================================================================
            # TODO: Somme de pression due aux surcharges
            # if line[0:29] == " EFFET HORIZONTAL CUMULE DES ":
            #     if int(line[50:53]) == 1:
            #         currentPhase.sommeChargeSol1 = float(line[56:65])
            #     if int(line[50:53]) == 2:
            #         currentPhase.sommeChargeSol2 = float(line[56:65])
    
    if paramLST != None:
        tolerence = 1.0
        # tolerence1 = 1.0
        for phase in phases:
            phase['reactionTotale'] = 0.0
            for a in phase['appuis']:
                # print()
                phase['reactionTotale'] += a['charge']

            # print(paramLST['param']) 
            phase['niveauVnul'] = paramLST['param']['AIpm']
            phase['niveauVnulFF'] = paramLST['param']['AIpm']
            niveauTolerance = paramLST['param']['AIpm']
            niveauVnul = []
            
            niveaux = list(phase['table'].keys())
            # print(niveaux)
            if len(niveaux) > 0:
                # niveauVnul
                phase['niveauVnul'] = niveaux[0]

                V = [phase['table'][n]['V'] for n in niveaux]
                # if max(max(V), -min(V)) > tolerence:
                #     # Niveau min non zéro
                #     n0 = [i for i, V0 in enumerate(V) if abs(V0) > tolerence]
                #     # print(n0)
                #     n1 = [i for i in range(max(n0), 0, -1) if abs(V[i]) < tolerence]
                #     n2 = [i for i in range(max(n0), 0, -1) if V[i]*V[i-1] < 0]
                #     if len(n1) == 0:
                #         n1 = [0]
                #     if len(n2) == 0:
                #         n2 = [0]
                #     phase['niveauVnul'] = niveaux[max(max(n1), max(n2))]

                # if len(phase['appuis']) > 0:
                #     if phase['niveauVnul'] >= min([a['niveau'] for a in phase['appuis']]):
                #         phase['niveauVnul'] = paramLST['param']['AIpm']
                
                niveauxTolerance = [niv for i, niv in enumerate(niveaux) if abs(V[i]) > tolerence]

                if len(niveauxTolerance) > 0:
                    niveauTolerance = min(niveauxTolerance)

                for i in range(len(niveaux)):
                    if (i > 0):
                        if (V[i]*V[i-1] <= 0) & (not ((abs(V[i]) < 0.01) & (abs(V[i-1]) < 0.01))) :
                            niveauVnul.append(niveaux[i] - abs(V[i])/(abs(V[i]) + abs(V[i-1]))*(niveaux[i] - niveaux[i-1]))

                # niveauVnulFF
                # print(phase['id'], paramLST['param']['FF'], phase['FFsol1'], phase['FFsol2'], niveauTolerance)
                # print(niveauVnul)
                for niv in niveauVnul:
                    if niv < phase['FFsol2']:
                        # print(niv, phase['table'][niv]['V'])
                        phase['niveauVnulFF'] = max(phase['niveauVnulFF'], niv)
                    if niv > niveauTolerance:
                        # print(niv, phase['table'][niv]['V'])
                        phase['niveauVnul'] = min(phase['niveauVnul'], niv)

    if (paramLST!= None):
        for ef in paramLST['efforts']:
            ef['K'] = round((ef['F'] - ef['preCharge'])/(ef['dep'][1] - ef['dep'][0])*1000.0)
            print(ef)

    for phase in phases:
        if phase['deplacements'] != {}:
            print(phase['deplacements'])

    return phases

# ===========================================================================
# Tableau des résultats
# 0000000001111111111222222222233333333334444444444555555555566666666667777777777888888888899999999990000000000111111111122222222223
# 1234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890
#                   * "Phase 5 : Excavation pour mise en oeuvre tirant T2" 
# PHASE  2  --------------------------------------------------------------------------------------------------------------------------
#           |                                                 |          S O L  1          |          S O L  2          |            |
#           |                   R I D E A U                   | EXCAVATION:     27.30 m    | EXCAVATION:     24.40 m    |   BUTONS/  |
#           |                                                 | NAPPE D'EAU:    25.30 m    | NAPPE D'EAU:    23.90 m    |   TIRANTS  |
#           |                                                 | SURC. CAQUOT:    2.22 T/m2 | SURC. CAQUOT:    0.00 T/m2 |            |
# ------------------------------------------------------------------------------------------------------------------------------------
# 0000000001111111111222222222233333333334444444444555555555566666666667777777777888888888899999999990000000000111111111122222222223
# 1234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890
# |  NIVEAU | DEPLAC.  ROTAT.  MOMENT  EF.TR. EF.VERT CH.REP. | ETAT PRES.  SURCH.  ELAST. | ETAT PRES.  SURCH.  ELAST. | NO  CHARGE |
# |  26.406 |    0.63                                         |  2    2.97            1020 |  2    2.97            1020 |            |
# |  26.312 |    0.63                                         |  2    3.02            1020 |  2    3.02            1020 |            |
# |  26.219 |    0.63                                         |  2    3.06            1020 |  2    3.06            1020 |            |
# |  26.125 |    0.63          PAS DE RIDEAU                  |  2    3.10            1020 |  2    3.10            1020 |            |
# |  26.031 |    0.63                                         |  2    3.15            1020 |  2    3.15            1020 |            |
# |  25.938 |    0.63                                         |  2    3.19            1020 |  2    3.19            1020 |            |
# |  25.520 |   31.61   -3.52    1.82    2.38    0.71         |  1    1.89    0.78     131 |  0                         |            |
# |  25.410 |   31.22   -3.52    2.09    2.59    0.78         |  1    1.96    0.78     131 |  0                         |            |
# |  25.300 |   30.83   -3.52    2.39    2.81    0.84    0.00 |  1    2.03    0.78     131 |  0                         |            |
# |  25.100 |   30.13   -3.51    2.99    3.24    0.96    0.20 |  1    2.10    0.78     131 |  0                         |            |
# |  21.094 |    1.54   -1.21   17.21   16.43   17.35    7.91 |  2    2.78    0.14    1020 |  2    5.07            1020 |            |
# |  21.468 |   43.83   -2.49-1035.26 -246.00   40.15   37.60 |  2   38.92   16.47     806 |  0                         |            |
# |  21.335 |   43.50   -2.50-1067.17 -235.69   40.34   38.90 |  2   40.16   16.47     806 |  0                         |            |
# |  21.202 |   43.17   -2.50-1097.70 -225.05   40.53   40.20 |  2   41.41   16.47     806 |  0                         |            |
# |  21.070 |   42.84   -2.51-1126.79 -214.06   40.71   41.50 |  2   42.66   16.47     806 |  0                         |            |
# |  21.000 |    1.42   -1.17   18.78   16.97   17.51    8.00 |  2    2.93    0.14    1020 |  2    5.05            1020 |            |
# |         |                                                 | -1                         |  2   47.56           31822 |            |
# |  20.900 |    1.31   -1.12   20.28   13.20   17.65    8.10 | -1                         |  2   43.98           31822 |            |
# |  20.800 |    1.20   -1.07   21.43    9.79   17.79    8.20 | -1                         |  2   40.56           31822 |            |
# |  24.900 |   29.43   -3.50    3.69    3.73    1.09    0.40 |  1    2.17    0.78     131 |  0                         |            |
# |         |                                                 |  1    2.17    0.78     131 |  0                         |  1    0.00 |
# |  16.731 |    5.76   -2.26    6.82   -3.29    4.82    1.40 |  2    6.57    1.28     302 |  2    6.40             302 |            |
# |  16.609 |    5.48   -2.25    6.43   -3.09    4.84    1.40 |  2    6.72    1.28     302 |  2    6.38             302 |            |
# |         |                                                 |                            |                            |            |
# |       m |      mm rd/1000   m.T/m     T/m     T/m    T/m2 |       T/m2    T/m2    T/m3 |       T/m2    T/m2    T/m3 |          T |
# ====================================================================================================================================
# **           PRO-FOND            **                                                                                 **  07/08/18  **
# -----------------------------------                                                                                 ----------------

# PHASE  2   (SUITE)
# ------------------------------------------------------------------------------------------------------------------------------------
# |  NIVEAU | DEPLAC.  ROTAT.  MOMENT  EF.TR. EF.VERT CH.REP. | ETAT PRES.  SURCH.  ELAST. | ETAT PRES.  SURCH.  ELAST. | NO  CHARGE |
# |         |                                                 |                            |                            |            |
# |  16.244 |    4.66   -2.23    5.43   -2.36    4.86    1.40 |  2    7.18    1.28     302 |  2    6.35             302 |            |
# |  14.000 |   -0.25   -2.17    0.00    0.00    5.02    1.40 |  2   10.16    1.28    1080 |  2    5.97            1080 |            |
# |         |                                                 |                            |                            |            |
# |       m |      mm rd/1000   m.T/m     T/m     T/m    T/m2 |       T/m2    T/m2    T/m3 |       T/m2    T/m2    T/m3 |          T |
# ------------------------------------------------------------------------------------------------------------------------------------
# |         |                                                 |                               +1 = POUSSEE AUGMENTEE    |            |
# |         |         DEPLACEMENT MAXIMUM =   37.89 mm        |            CODIFICATION    :   0 = EXCAVATION           |            |
# |         |              MOMENT MAXIMUM =   19.56 m.T/m     |            DE L'ETAT       :   1 = POUSSEE              |            |
# |         |  REACTION VERTICALE EN PIED =   -5.02 T/m       |            DU SOL          :   2 = ELASTIQUE            |            |
# |         |                                                 |                                3 = BUTEE                |            |
# ------------------------------------------------------------------------------------------------------------------------------
#  RAPPORT (REACTION EFFECTIVE)/(REACTION PASSIVE) POUR LE SOL 1 = 0.106 = (53.94 T/m)/(507.30 T/m) SANS INTERET
#  SANS INTERET CAR EN TOUT OU PARTIE LA PRESSION DU SOL < LA PRESSION DES TERRES AU REPOS
#  RAPPORT (REACTION EFFECTIVE)/(REACTION PASSIVE) POUR LE SOL 2 = 0.308 = (68.78 T/m)/(223.19 T/m) SANS INTERET
#  SANS INTERET CAR EN TOUT OU PARTIE LA PRESSION DU SOL < LA PRESSION DES TERRES AU REPOS

#  EFFET HORIZONTAL CUMULE DES SURCHARGES SUR LE SOL 1 =     12.35 T/m     
#  EFFET HORIZONTAL CUMULE DES SURCHARGES SUR LE SOL 2 =      0.00 T/m   
# 0000000001111111111222222222233333333334444444444555555555566666666667
# 1234567890123456789012345678901234567890123456789012345678901234567890
#         REACTION HORIZONTALE PAROI      -59.082 T/m     
#         REACTION VERTICALE   PAROI        1.322 T/m     
#         REACTION HORIZONTALE SOL         27.694 T/m     
#         REACTION HORIZONTALE SOL BAS      3.239 T/m     
#         REACTION VERTICALE   SOL BAS    172.113 T/m     
#         ANGLE D'ANCRAGE                  15.000 DEGRES
#         EFFORT D'ANCRAGE                 12.000 T/m     
#         EFFORT DESTABILISANT             29.143 T/m     
#         RATIO                             2.429
