# -*- coding: utf-8 -*-

import re

# * ===========================================================================
# TODO: Données à partir de fichier LST de RIDO
def donneesRidoJson(paramCoupe):

    filename = paramCoupe['folder'] + '/' + paramCoupe['nom'] + '.LST'

    from Core.Dict.getList import txt2List

    uniteVal = 1.0

    data = dict()

    from Parser.Coupe.Rido.resultsTableJson import resultsTableJson
    data['phases'] = resultsTableJson(filename)
    
    data['param'] = dict()
    data['couches'] = []
    data['butons'] = []
    data['tirants'] = []
    data['nTirants'] = 0

    coucheID = 0
    txtCommand = ""

    nLitButon = 0

    with open(filename) as f:
        # d = param()

        # * ===========================================================================
        # TODO: Première partie avec les codes RIDO
        paraParoiEnd = 0
        couchesSolsEnd = 0
        appuiID = 0
        fileLineNumber = 0
        recentCommentLine = ""
        for line in f:
            fileLineNumber += 1
            # * ===========================================================================
            # TODO: Get the unity
            if fileLineNumber == 3:
                # txt = re.search(r"(u|U):\.*\*", line)
                txt = re.search(r"(u|U):(\w+)", line)
                if txt == None:
                    data['param']['unite'] = "t"
                    uniteVal = 10.0
                else:
                    unite = txt.group(2)
                    if unite[0] == "T":
                        data['param']['unite'] = "t"
                        uniteVal = 10.0
                    elif unite[0] == "N":
                        data['param']['unite'] = "kN"

            # * ===========================================================================
            # TODO: Données de base
            #         #Epvoile=0.82
            #         #EIpma=Eppm**3/12*Eba
            if re.match(r"\s*#", line):
                p = re.compile(r"(\s*#)|(\n)") # Enlever newline à la fin
                txt = re.split('=', p.sub("",line))
                attr = txt[0]
                # data['param'][txt[0]] = ''.join(txt[1:])
                if txt[1] in data['param'].keys():
                    data['param'][txt[0]] = data['param'][txt[1]]
                else:
                    if type(txt[1]) is str:
                        # print("before ", txt[1], data['param'].keys())
                        for key in data['param'].keys():
                            txt[1] = txt[1].replace(key, str(data['param'][key]))
                        # print("after ", txt[1])
                        if re.search(r"[a-zA-Z]", txt[1]) == None:
                            data['param'][txt[0]] = eval(txt[1])
                        else:
                            data['param'][txt[0]] = txt[1]
                    else:
                        data['param'][txt[0]] = txt[1]

            # * ===========================================================================
            # TODO: Comment line
            if re.match(r"\s*\*", line):
                p = re.compile(r"(\s*\*)|(\n)") # Enlever newline à la fin
                recentCommentLine = p.sub("", line)

            txtCommand += line
            # * ===========================================================================
            # TODO: Command line (décrypé)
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
                    # floatcommandLine = [float(i) for i in commandLine]

                    if len(commandLine) == 2:
                        niveauSup = float(commandLine[1])
                    
                    if len(commandLine) == 12:
                        coucheID += 1
                        typeSol = 1
                        if 'sable' in recentCommentLine.lower():
                            typeSol = 2
                        elif 'craie' in recentCommentLine.lower():
                            typeSol = 3
                        elif 'marne' in recentCommentLine.lower():
                            typeSol = 4
                        elif 'roche' in recentCommentLine.lower():
                            typeSol = 5
                        
                        # EmTxt = re.findall(r'EmSol\d', txtCommand)
                        EmTxt = re.findall(r'EmS\d', txtCommand)
                        alphaTxt = re.findall(r'AlphaSol\d', txtCommand)

                        data['couches'].append({
                            'id': coucheID,
                            'nom': recentCommentLine,
                            'sup': niveauSup,
                            'inf': float(commandLine[1]),
                            'PVh': float(commandLine[2])*uniteVal,
                            'PVd': float(commandLine[3])*uniteVal,
                            'Ka': float(commandLine[4]),
                            'K0': float(commandLine[5]),
                            'Kp': float(commandLine[6]),
                            'C' : float(commandLine[7])*uniteVal,
                            'phi': float(commandLine[8]),
                            'Da': float(commandLine[9]),
                            'Dp': float(commandLine[10]),
                            'Re': float(commandLine[11]),
                            'Em': float(data['param'][EmTxt[0]]*uniteVal/1000.0),
                            'alpha': float(data['param'][alphaTxt[0]]),
                            'typeSols': typeSol,
                        })
                        niveauSup = float(commandLine[1])

                    # if len(commandLine) == 2:
                    #     niveauSup = float(commandLine[1])
                    
                    # if len(commandLine) == 12:
                    #     data['couches'].append({
                    #         'sup': niveauSup,
                    #         'inf': commandLine[1],
                    #         'PVh': commandLine[2],
                    #         'PVd': commandLine[3],
                    #         'Ka': commandLine[4],
                    #         'K0': commandLine[5],
                    #         'Kp': commandLine[6],
                    #         'C' : commandLine[7],
                    #         'phi': commandLine[8],
                    #         'Da': commandLine[9],
                    #         'Dp': commandLine[10],
                    #         'Re': commandLine[11],
                    #     })
                    #     niveauSup = float(commandLine[1])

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
                                typeAppui = 'butons'
                                if (command == 'tir'):
                                    typeAppui = 'tirants'
                                
                                cote = 'Droite'
                                if params[0] == 1:
                                    cote = 'Gauche'
                                
                                nLitButon += 1
                                # floatcommandLine = [float(i) for i in commandLine]
                                data[typeAppui].append({
                                    'lit': nLitButon,
                                    'type': typeAppui[:-1],  # "but" ou "tir"
                                    'cote': cote,
                                    'dalle': True,
                                    'niveau': float(commandLine[2]),
                                    'K': float(commandLine[6])*uniteVal,
                                    'pre': float(commandLine[5])*uniteVal,
                                    'angle': float(commandLine[4]),
                                    'Lu': 0.0,
                                    'Ls': 0.0,
                                    'FELS': 0.0, 
                                    'FELU': 0.0
                                    # 'niveau': float(commandLine[2]),
                                    # 'influence': float(commandLine[3]),
                                    # 'inclinaison': float(commandLine[4]),
                                    # 'precontrainte': float(commandLine[5])*uniteVal,
                                    # 'raideur': float(commandLine[6])*uniteVal,
                                })

                                if nLitButon in txt2List(paramCoupe['litButons']):
                                    data['butons'][-1]['dalle'] = False
                
                txtCommand = "" # End of command line

    
    return data
