# -*- coding: utf-8 -*-


# * ===========================================================================
# TODO: Get the results tables (phases) in files LST Rido
def resultsTableJson(filename):
    import re
    # from Parser.Rido.elements import phaseRido, niveauRIDO, appuiRIDO

    phases = []
    currentPhaseId = 0
    description = ""
    lastRow = []
    with open(filename) as f:
        for line in f:
            # * ===========================================================================
            # TODO: Phase description
            if re.match(r"                  \*", line):
                p = re.compile(r"(\s*\*)|(\n)") # Enlever newline à la fin
                description = p.sub("", line)
            
            # * ===========================================================================
            # TODO: Numéro de la phase
            if line[0:5] == "PHASE":
                if currentPhaseId != int(line[6:10]):
                    currentPhaseId = int(line[6:10])
                    phases.append(dict())
                    phases[-1]['id'] = int(line[6:10])
                    phases[-1]['description'] = description
                    phases[-1]['table'] = dict()
                    phases[-1]['appuis'] = []
                    phases[-1]['butee'] = {
                        'sol1': 0.0,
                        'sol2': 0.0
                    }
                    # print(line)
                    # print(currentPhaseId)
                    # print "PHASE : " + str(phases[len(phases)-1].id)
            
            # * ===========================================================================
            # TODO: Table des résultats de la phase
            if line[0] == "|":
                if re.match(r"\s*-*\d\s*", line[62:65]):    # 63 exactement (ex: -1, 2,1,0)
                    # * ===========================================================================
                    # TODO: Analyse chaque ligne de la table
                    currentPhase = phases[len(phases)-1]
                    start = [2, 12, 20, 27, 35, 44, 52, 62, 67, 74, 82, 91,  96, 103, 111, 120, 124]
                    end =   [9, 19, 27, 34, 42, 51, 59, 65, 72, 80, 88, 94, 101, 109, 117, 122, 130]
                    tableRow = []
                    for i in range(0,len(start)):
                        # Get the text from certain position
                        txt = line[start[i]:end[i]]
                        if re.search(r"\d", txt):
                            # Take every number in the line
                            tableRow.append(float(txt))
                        else:
                            # |  24.900 |   29.43   -3.50    3.69    3.73    1.09    0.40 |  1    2.17    0.78     131 |  0                         |            |
                            # |         |                                                 |  1    2.17    0.78     131 |  0                         |  1    0.00 |
                            # S'il n'y a pas de niveau ou efforts => prendre la dernière ligne
                            if (i < 7) & (len(lastRow) > i):
                                tableRow.append(lastRow[i])
                            elif (i < 7) & (i > 1):
                                if re.search(r"\d", line[3:9]):
                                # |  26.219 |    0.63                                         |  2    3.06            1020 |  2    3.06            1020 |            |
                                # |  26.125 |    0.63          PAS DE RIDEAU                  |  2    3.10            1020 |  2    3.10            1020 |            |
                                # |  26.031 |    0.63                                         |  2    3.15            1020 |  2    3.15            1020 |            |
                                    tableRow.append(0.0)
                            else:
                                tableRow.append(0.0)

                    # * ===========================================================================
                    # TODO: Valeurs de chaque ligne
                    lastRow = tableRow
                    phases[-1]['table'][tableRow[0]] = {
                        # 'niveau': tableRow[0],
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

                    # phases[-1]['table'].append({
                    #     'niveau': tableRow[0],
                    #     'deplacement': tableRow[1],
                    #     'rotation': tableRow[2],
                    #     'M': tableRow[3],
                    #     'V': tableRow[4],
                    #     'N': tableRow[5],
                    #     'chargeRepartie': tableRow[6],
                    #     'sol1': {
                    #         'etat': tableRow[7],
                    #         'pression': tableRow[8],
                    #         'surcharge': tableRow[9],
                    #         'kh': tableRow[10],
                    #     },
                    #     'sol2': {
                    #         'etat': tableRow[11],
                    #         'pression': tableRow[12],
                    #         'surcharge': tableRow[13],
                    #         'kh': tableRow[14],
                    #     },
                    # })

                    # * ===========================================================================
                    # TODO: Effort des appuis
                    if tableRow[15] != 0:
                        # * Appliquer aux appuis de l'élément param()
                        # for appui in d.appuis:
                        #     if appui.id == tableRow[15]:
                        #         appui.charge.append({'phase': currentPhaseId, 'val': tableRow[16]})
                        
                        
                        # * Appliquer aux éléments phase()
                        phases[-1]['appuis'].append({
                            'id': tableRow[15],
                            'charge': tableRow[16],
                        })
                        # currentPhase.appuis.append(appuiRIDO({
                        #     'id': tableRow[15],
                        #     'charge': tableRow[16],
                        # }))
            
            # * ===========================================================================
            # TODO: Coefficients de butée
            if line[0:29] == " RAPPORT (REACTION EFFECTIVE)":
                if int(line[60:63]) == 1:
                    phases[-1]['butee']['sol1'] = float(line[64:70])
                    # currentPhase.buteeSol1 = float(line[64:70])
                if int(line[60:63]) == 2:
                    phases[-1]['butee']['sol2'] = float(line[64:70])
                    # currentPhase.buteeSol2 = float(line[64:70])
            
            # * ===========================================================================
            # TODO: Somme de pression due aux surcharges
            # if line[0:29] == " EFFET HORIZONTAL CUMULE DES ":
            #     if int(line[50:53]) == 1:
            #         currentPhase.sommeChargeSol1 = float(line[56:65])
            #     if int(line[50:53]) == 2:
            #         currentPhase.sommeChargeSol2 = float(line[56:65])
    
    return phases

# ===========================================================================
# Tableau des résultats
# 0000000001111111111222222222233333333334444444444555555555566666666667777777777888888888899999999990000000000111111111122222222223
# 1234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890
# PHASE  2  --------------------------------------------------------------------------------------------------------------------------
#           |                                                 |          S O L  1          |          S O L  2          |            |
#           |                   R I D E A U                   | EXCAVATION:     27.30 m    | EXCAVATION:     24.40 m    |   BUTONS/  |
#           |                                                 | NAPPE D'EAU:    25.30 m    | NAPPE D'EAU:    23.90 m    |   TIRANTS  |
#           |                                                 | SURC. CAQUOT:    2.22 T/m2 | SURC. CAQUOT:    0.00 T/m2 |            |
# ------------------------------------------------------------------------------------------------------------------------------------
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