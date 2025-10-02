# -*- coding: utf-8 -*-

import re

# * ===========================================================================
# TODO: Données à partir de fichier LST de RIDO
def RIDOLSTdonnees(filename):

    # filename = paramCoupe['folder'] + '/' + paramCoupe['nom'] + '.LST'

    uniteVal = 1.0

    data = dict()

    # from resultsTableJson import resultsTableJson
    # data['phases'] = resultsTableJson(filename)
    
    data['type'] = "PM"
    data['param'] = dict()
    data['couches'] = []
    data['appuis'] = []
    # data['tirants'] = []
    data['nTirants'] = 0
    data['charges'] = []
    data['excavation'] = []
    data['efforts'] = []

    coucheID = 0
    idAppui = 0
    txtCommand = ""

    nLitAppui = 0
    nLitTirant = 0

    with open(filename, encoding='latin-1') as f:
        # with open(filename, encoding='utf-8') as f:
        # d = param()

        # * ===========================================================================
        # TODO: Première partie avec les codes RIDO
        paraParoiEnd = 0
        couchesSolsEnd = 0
        appuiID = 0
        fileLineNumber = 0
        recentCommentLine = ""
        currentPhase = 1
        realCurrentPhase = 1
        memPhase = 0
        for line in f:
            fileLineNumber += 1
            # if fileLineNumber == 1:
            #     regex = re.compile(r'(?P<coupeName>.+?)\*(?P<paramCoupe>.+?)\*')
            #     parts = regex.match(line)
            #     parts = parts.groupdict()
            #     print(parts)
            #     data['param']['nom'] = parts['coupeName']
            if fileLineNumber == 1:
                if "TUBE CIRCULAIRE" in line:
                    data['type'] = "TC"
                if "PAROI MOULEE CIRCULAIRE" in line:
                    data['type'] = "PMC"
                if "PIEUX SECANTS CIRCULAIRE" in line:
                    data['type'] = "PSC"
                if "PMC" in line:
                    data['type'] = "PMC"
                if "PSC" in line:
                    data['type'] = "PSC"
                    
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
                    if (type(txt[1]) is str) & (txt[0] not in (['Profil'] + ['Lierne' + str(i+1) for i in range(10)])) :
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
            if re.match(r"\s*\d+ ... cal", line):
                currentPhase += 1
                if memPhase == 0: 
                    realCurrentPhase += 1
                # print("1", memPhase, currentPhase, realCurrentPhase)

            if re.match(r"\s*\d+ ... mem", line):
                memPhase = currentPhase-1
                
                # print("2", memPhase, currentPhase, realCurrentPhase)
            
            if re.match(r"\s*\d+ ... rep", line):
                realCurrentPhase = memPhase + 1
                # print("3", memPhase, currentPhase, realCurrentPhase)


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
                        
                        # if "EmSol" in txtCommand:
                        #     EmTxt = re.findall(r'EmSol\d+', txtCommand)
                        # else:
                        #     EmTxt = re.findall(r'EmS\d+', txtCommand)
                        # alphaTxt = re.findall(r'AlphaSol\d+', txtCommand)

                        # print(EmTxt)
                        # if EmTxt == []:
                        if "EmSol" in data['param'].keys():
                            EmTxt = "EmSol" + str(coucheID)
                        else:
                            EmTxt = "EmS" + str(coucheID)

                        plTxt = "ple" + str(coucheID)
                        # alphaTxt = []

                        # print(data['param'].keys())

                        data['couches'].append({
                            'id': coucheID,
                            'nom': recentCommentLine,
                            'sup': niveauSup,
                            'inf': float(commandLine[1]),
                            'PVh': float(commandLine[2]),
                            'PVd': float(commandLine[3]),
                            'Ka': round(float(commandLine[4])*1000.0)/1000.0,
                            'K0': round(float(commandLine[5])*1000.0)/1000.0,
                            'Kp': round(float(commandLine[6])*1000.0)/1000.0,
                            'C' : float(commandLine[7]),
                            'phi': float(commandLine[8]),
                            'Da': round(float(commandLine[9])*1000.0)/1000.0,
                            'Dp': round(float(commandLine[10])*1000.0)/1000.0,
                            'Re': round(float(commandLine[11])*10.0)/10.0,
                            'Em': float(data['param'][EmTxt]),
                            'ple': 0.0,
                            'alpha': float(data['param']["AlphaSol" + str(coucheID)]),
                            'typeSols': typeSol,
                        })
                        
                        if plTxt in data['param']:
                            data['couches'][-1]['ple'] = float(data['param'][plTxt])

                        # print({
                        #     'id': coucheID,
                        #     'nom': recentCommentLine,
                        #     'sup': niveauSup,
                        #     'PVh': float(commandLine[2]),
                        #     'PVd': float(commandLine[3]),
                        #     'Ka': round(float(commandLine[4])*1000.0)/1000.0,
                        #     'K0': round(float(commandLine[5])*1000.0)/1000.0,
                        #     'Kp': round(float(commandLine[6])*1000.0)/1000.0,
                        #     'C' : float(commandLine[7]),
                        #     'phi': float(commandLine[8]),
                        #     'Da': round(float(commandLine[9])*1000.0)/1000.0,
                        #     'Dp': round(float(commandLine[10])*1000.0)/1000.0,

                        # })
                        # pp = {
                        #     # "i": data['param']['inclinaison'],
                        #     "i": 0.0,
                        #     "phi": float(commandLine[8]),
                        #     "beta": 90.0,
                        #     "deltaA": -round(float(commandLine[9])*1000.0)/1000.0*float(commandLine[8]),
                        #     "deltaP": -round(float(commandLine[10])*1000.0)/1000.0*float(commandLine[8])
                        #     # "deltaA": 0.0,
                        #     # "deltaP": 0.0
                        # }
                        # print(pp)
                        # from Geotech.pousseButee import Jaky1, Jaky2, Jaky3, Rankine1, Rankine2, Rankine3, Coulomb1, Coulomb2, Coulomb3
                        # print({
                        #     # "Jaky1": Jaky1(pp),
                        #     # "Jaky2": Jaky2(pp),
                        #     # "Jaky3": Jaky3(pp),
                        #     "Rankine1": Rankine1(pp),
                        #     "Rankine2": Rankine2(pp),
                        #     "Rankine3": Rankine3(pp),
                        #     "Coulomb1": Coulomb1(pp),
                        #     "Coulomb2": Coulomb2(pp),
                        #     "Coulomb3": Coulomb3(pp),
                        # })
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
                    # print("commandLine[1]", commandLine[1])
                    # print("command", command)
                    if command != "":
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
                                        nLitTirant += 1
                                    
                                    # cote = 'Droite'
                                    # if params[0] == 1:
                                    #     cote = 'Gauche'
                                    
                                    nLitAppui += 1
                                    idAppui += 1
                                    # floatcommandLine = [float(i) for i in commandLine]
                                    if (command == 'tir'):
                                        data['appuis'].append({
                                            'id': idAppui,
                                            'lit': nLitAppui,
                                            'type': 'tirant',  # "but" ou "tir"
                                            'cote': 'Droite',
                                            'niveau': float(commandLine[2]),
                                            'espacement': float(commandLine[3]),
                                            'angle': float(commandLine[4]),
                                            'pre': float(commandLine[5]),
                                            'Lu': float(commandLine[7]),
                                            'Ll': float(commandLine[7]) - float(commandLine[8])/2,
                                            'Ls': float(commandLine[8]),
                                            'FELU': 0.0,
                                            'nToront': data['param']["NtorS" + str(nLitTirant)],
                                            'K': float(commandLine[6]),
                                            'montage': 100,
                                            'demontage': 0,
                                            'provisoire': True,
                                        })
                                    else:
                                        data['appuis'].append({
                                            'id': idAppui,
                                            'lit': nLitAppui,
                                            'type': 'dalle',  # "but" ou "tir"
                                            'cote': 'Gauche',
                                            'niveau': float(commandLine[2]),
                                            'espacement': float(commandLine[3]),
                                            'angle': float(commandLine[4]),
                                            'pre': float(commandLine[5]),
                                            'Lu': 0.0,
                                            'Ll': 0.0,
                                            'Ls': 0.0,
                                            'FELU': 0.0,
                                            'nToront': 0,
                                            'K': float(commandLine[6]),
                                            'montage': 100,
                                            'demontage': 0,
                                            'provisoire': False
                                        })

                                if params[0]  == 0:
                                    # print(line)
                                    data['appuis'][int(params[1])-1]['provisoire'] = True
                                    if data['appuis'][int(params[1])-1]['type'] != 'tirant':
                                        data['appuis'][int(params[1])-1]['type'] = 'buton'
                                    

                                    # if nLitButon in txt2List(paramCoupe['litButons']):
                                    #     data['butons'][-1]['dalle'] = False
                            if (command == "rig"):
                                # * Si ce n'est pas une commande d'annulation des appuis
                                #print(float(commandLine[2]))
                                #print(params)
                                data['appuis'][int(params[0])-1]['K1'] = float(commandLine[2])
                                #if params[0] > 0:

                                #    cote = 'Droite'
                                #    if params[0] == 1:
                                #        cote = 'Gauche'
                            if (command == "suc"):
                                # * Si ce n'est pas une commande d'annulation des appuis
                                if params[0] > 0:

                                    cote = 'Droite'
                                    if params[0] == 1:
                                        cote = 'Gauche'
                                    
                                    data['charges'].append({
                                        'type': 'Caquot',  # "but" ou "tir"
                                        'cote': cote,
                                        'niveau': data['param']['TN'],
                                        'F': float(commandLine[2]),
                                    })
                            if (command == "sub"):
                                # * Si ce n'est pas une commande d'annulation des appuis
                                if params[0] > 0:

                                    cote = 'Droite'
                                    if params[0] == 1:
                                        cote = 'Gauche'
                                    
                                    # print(commandLine)

                                    if (len(commandLine) > 2):
                                        data['charges'].append({
                                            'type': 'Boussinesq',  # "but" ou "tir"
                                            'cote': cote,
                                            'niveau': float(commandLine[2]),
                                            'd': float(commandLine[3]),
                                            'L': float(commandLine[4]),
                                            'F': float(commandLine[5]),
                                        })
                            if (command == "sug"):
                                # * Si ce n'est pas une commande d'annulation des appuis
                                if params[0] > 0:

                                    cote = 'Droite'
                                    if params[0] == 1:
                                        cote = 'Gauche'
                                    
                                    data['charges'].append({
                                        'type': 'Graux',  # "but" ou "tir"
                                        'cote': cote,
                                        'niveau': float(commandLine[2]),
                                        'distance': float(commandLine[3]),
                                        'F': float(commandLine[6]),
                                    })
                            
                            if (command == "fmc"):
                                data['efforts'].append({
                                    'niveau': float(commandLine[2]),
                                    'F': float(commandLine[3]),
                                    'prePhase': realCurrentPhase - 1,
                                    'phase': currentPhase,
                                    'preCharge': 0.0,
                                    'dep': [0.0, 0.0],
                                    'K': 0.0
                                })
                                    
                                    

                            if (command in ["exc", "ber"]):
                                # * Si ce n'est pas une commande d'annulation des appuis
                                if params[0] > 0:

                                    cote = 'Droite'
                                    if params[0] == 1:
                                        cote = 'Gauche'
                                    
                                    excA = 0.0
                                    excB = 0.0
                                    excZ2 = 0.0

                                    if len(commandLine) > 3:
                                        # print(commandLine)
                                        excZ2 = float(commandLine[3])
                                        excA = float(commandLine[4])
                                        excB = float(commandLine[5])

                                    data['excavation'].append({
                                        'cote': cote,
                                        'niveau': float(commandLine[2]),
                                        'Z2': excZ2,
                                        'A': excA,
                                        'B': excB,
                                    })
                                
                
                txtCommand = "" # End of command line

    
    return data
