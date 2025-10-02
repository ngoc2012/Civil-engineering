# -*- coding: utf-8 -*-

import re

# * ===========================================================================
# TODO: Données à partir de fichier LST de RIDO
def donneesRido(param, filename, codesParam = []):
    from Parser.Rido.param import param
    from Parser.Rido.resultsTable import resultsTable
    from Parser.Rido.elements import coucheRIDO, appuiRIDO

    with open(filename) as f:
        d = param()

        # * ===========================================================================
        # TODO: Première partie avec les codes RIDO
        paraParoiEnd = 0
        couchesSolsEnd = 0
        appuiID = 0
        fileLineNumber = 0
        for line in f:
            fileLineNumber += 1
            # * ===========================================================================
            # TODO: Get the unity
            if fileLineNumber == 3:
                # txt = re.search(r"(u|U):\.*\*", line)
                txt = re.search(r"(u|U):(\w+)", line)
                if txt == None:
                    param.unite = "t"
                else:
                    unite = txt.group(2)
                    if unite[0] == "T":
                        param.unite = "t"
                    elif unite[0] == "N":
                        param.unite = "kN"

            # * ===========================================================================
            # TODO: Données de base
            #         #Epvoile=0.82
            #         #EIpma=Eppm**3/12*Eba
            if re.match(r"\s*#", line):
                p = re.compile(r"(\s*#)|(\n)") # Enlever newline à la fin
                txt = re.split('=', p.sub("",line))
                attr = txt[0]
                if len(codesParam) > 0:
                    if attr in codesParam[0]:
                        attr = codesParam[1][codesParam[0].index(attr)]
                if hasattr(d, attr):
                    try:                                               
                        setattr(d, attr, float(txt[1]))
                    except:
                        setattr(d, attr, txt[1])
            # * ===========================================================================
            # TODO: Commandline
            if re.match(r"\s*\d+ ...", line):
                txt = re.split(r"\.\.\.", line[0:(len(line)-1)])
                lineNumber = int(txt[0])
                commandLine = re.split(r"\s+", txt[1])  # Exemple: ['', '23.5', '1.8', '1', '0.349216', '0.5773817', '3.571848', '0', '25', '0.6666667', '-0.6666667', '130.6211']
                # * ===========================================================================
                # TODO: Déterminer la fin des données de base
                if (paraParoiEnd == 0):
                    #    1 ...  27.3
                    #          : AIpm EIpmc
                    #    2 ...  14 91894.67
                    if (lineNumber > 2) & (len(commandLine) == 2):
                        paraParoiEnd = lineNumber
                
                # * ===========================================================================
                # TODO: Couches de sols
                if (couchesSolsEnd == 0) & (paraParoiEnd > 0):
                    #    3 ...  27.3
                    #    4 ...  23.5 1.8 1 0.349216 0.5773817 3.571848 0 25 0.6666667 -0.6666667 130.6211
                    # * Première ligne de la couche de sols => niveau supérieur de la première couche
                    if len(commandLine) == 2:
                        niveauSup = float(commandLine[1])
                    
                    if len(commandLine) == 12:
                        param.couches.append(coucheRIDO({
                            'sup': niveauSup,
                            'inf': commandLine[1],
                            'PVh': commandLine[2],
                            'PVd': commandLine[3],
                            'Ka': commandLine[4],
                            'K0': commandLine[5],
                            'Kp': commandLine[6],
                            'C' : commandLine[7],
                            'phi': commandLine[8],
                            'Da': commandLine[9],
                            'Dp': commandLine[10],
                            'Re': commandLine[11],
                        }))
                        niveauSup = float(commandLine[1])

                    # * Déterminer la fin des couches de sols
                    if (lineNumber > paraParoiEnd) & (len(commandLine) == 3):
                        couchesSolsEnd = lineNumber
                
                # * ===========================================================================
                # TODO: Analyser les commandes de RIDO
                if (couchesSolsEnd > 0) & (lineNumber > couchesSolsEnd):
                    command = ''.join(re.findall(r"[a-zA-Z]", commandLine[1]))
                    txt = re.split(command, commandLine[1])

                    params = []
                    if len(txt) > 1:
                        # * Paramètres de la commande
                        if len(txt[1]) > 0:
                            paramTxt = re.split(',', txt[1][1:(len(txt[1])-1)])
                            for txt in paramTxt:
                                params.append(float(txt))
                        
                        # * ===========================================================================
                        # TODO: Commandes but et tir de RIDO
                        command = command.lower()
                        if (command == "but") | (command == "tir"):
                            # * Si ce n'est pas une commande d'annulation des appuis
                            if params[0] > 0:
                                appuiID += 1
                                param.appuis.append(appuiRIDO({
                                    'id': appuiID,
                                    'type': command,  # "but" ou "tir"
                                    'niveau': float(commandLine[2]),
                                    'influence': float(commandLine[3]),
                                    'inclinaison': float(commandLine[4]),
                                    'precontrainte': float(commandLine[5]),
                                    'raideur': float(commandLine[6]),
                                }))

        # * ===========================================================================
        # TODO: Get the results tables
        resultsTable(param, filename)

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
# | 149.250 |    5.18   -1.01    2.05    1.62    0.26         |  1    1.22    0.37     339 |  2    2.31             339 |            |
# | 149.000 |    4.93   -0.99    2.42    1.34    0.29         |  1    1.38    0.37     339 |  2    2.48             339 |            |
# | 148.750 |    4.69   -0.97    2.72    1.06    0.34   -0.25 |  2    1.56    0.38     339 |  2    2.51             339 |            |
# | 148.500 |    4.45   -0.94    2.95    0.76    0.39   -0.50 |  2    1.90    0.55     339 |  2    2.55             339 |            |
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