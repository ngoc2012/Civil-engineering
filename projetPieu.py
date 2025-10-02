# -*- coding: utf-8 -*-

def projetPieu(pieuParam):
    donnees = dict()

    from readCsv import readCsvList, readCsvJson
    solli = readCsvList(pieuParam['folder'] + "/" + pieuParam['solli'], startLine=3)
    dispo = readCsvJson(pieuParam['folder'] + "/" + pieuParam['dispo'], startLine=2, keyLine=1, colkey=3, delimiter=",")

    donnees['pieuPerso'] = []
        
    import csv
    filename = pieuParam['folder'] + "/" + pieuParam['solliPieux']
    with open(filename, 'w', newline='') as csvfile:
        spamwriter = csv.writer(csvfile, delimiter=',', quotechar='|', quoting=csv.QUOTE_MINIMAL)
        spamwriter.writerow(['Id', 'Appui', 'Cas', 'Etat', 'Approche', 'Mx', 'My', 'Mz', 'Fx', 'Fy', 'N'])
        spamwriter.writerow([' ',   ' ',     ' ',    ' ',    ' ', "kNm", "kNm","kNm","kN", "kN", "kN"])

        for appui, appuiParam in dispo.items():
            ouvrage = appuiParam['Ouvrage']
            nAppuis = appuiParam['nAppuis']
            nPieuX = appuiParam['nPieuX']
            nPieuY = appuiParam['nPieuY']
            angleNpieux = appuiParam['angleNpieux']
            nElements = appuiParam['nElements']
            idDxf = appuiParam['idDxf']
            rotation = appuiParam['rotation']
            distanceX = appuiParam['distanceX']
            distanceY = appuiParam['distanceY']
            translateX = appuiParam['translateX']
            translateY = appuiParam['translateY']
            casCharges =  [s for s in solli if s['Appui'] == appui]
            chargesListe = []
            if (angleNpieux >= 60):
                nPieux = nPieuX*nPieuY + (nPieuX - 1)*(nPieuY - 1)
            else:
                nPieux = nPieuX*nPieuY
            
            for cas in casCharges:
                if 'z' in cas.keys():
                    z = cas['z']
                else:
                    z = 0.0

                cas['Mx'] = pow(cas['Mx']*cas['Mx'] + cas['My']*cas['My'], 0.5)
                cas['My'] = 0.0

                cas['Fx'] = pow(cas['Fx']*cas['Fx'] + cas['Fy']*cas['Fy'], 0.5)
                cas['Fy'] = 0.0

                chargesListe.append({ 
                    "Mx": cas['Mx']/nPieux,
                    "My": 0.0,
                    "Mz": 0.0,
                    "Fx": cas['Fx']/nPieux,
                    "Fy": 0.0,
                    "N": cas['N']/nPieux, 
                    "etat": 'FOND' if (cas['Etat'] in ['FOND-MAX', 'FOND-MIN']) else cas['Etat'],
                    "approche": cas['Approche'], 
                    "pos": {"z": z}
                })

                charge0 = chargesListe[len(chargesListe)-1]
                spamwriter.writerow([str(appuiParam['Id']), appui, cas['Cas'], charge0['etat'], charge0['approche'], charge0['Mx'], charge0['My'], charge0['Mz'], charge0['Fx'], charge0['Fy'], charge0['N']])
                
            coorX = 0.0
            coorY = 0.0
            if ("x" in appuiParam.keys()) & ("y" in appuiParam.keys()):
                coorX = appuiParam['x']
                coorY = appuiParam['y']
            
            appuiParam['Nom'] = appui
            if "Nom" in appuiParam.keys():
                if appuiParam['Nom'] != "":
                    nom = appuiParam['Nom']

            
            d = {
                **{
                    "id": str(appuiParam['Id']),
                    "nom": appuiParam['Nom'],
                    "ouvrage": ouvrage,
                    "nPieuX": nPieuX,               # Pour récap
                    "nPieuY": nPieuY,               # Pour récap
                    "nPieux": nPieux,               # Pour récap
                    "angleNpieux": angleNpieux,
                    "nAppuis": nAppuis,             # Pour récap
                    "nElements": nElements,         # Pour récap
                    "charges": chargesListe,
                    "rotation": rotation,
                    "distanceX": distanceX,
                    "distanceY": distanceY,
                    "translateX": translateX,
                    "translateY": translateY,
                    "x": coorX,
                    "y": coorY,
                },
                **pieuParam['pieuType'][appuiParam['Type']]
            }

            # idDxf: plan d'implantation
            for param in ['diametre', 'plateforme', 'sup', 'supEff', 'inf', 'idDxf', 'DtubeMax', 'epaisseur', 'largeur', 'tauxMax', 'nappe', 'sondagesList', 'nBars', 'HA', 'nivAncrageMini', 'nivFrotAbsoluArra']:
                if param in appuiParam.keys():
                    d = {**d, **{
                        param: appuiParam[param]
                    }}
            

            if ("x" in appuiParam.keys()) & ("y" in appuiParam.keys()):
                d = {**d, **{
                    "paramCe": {
                        "n": appuiParam['n'],
                        "m": appuiParam['m'],
                        "d": appuiParam['d']
                    }
                }}
            elif ('n' in appuiParam.keys()) & ('m' in appuiParam.keys()) & ('d' in appuiParam.keys()):
                d = {**d, **{
                    "paramCe": {
                        "n": appuiParam['n'],
                        "m": appuiParam['m'],
                        "d": appuiParam['d']
                    }
                }}
            
            #for param in ['arma', 'Rta']:
            for param in ['semelle']:
                if param in appuiParam.keys():
                    if appuiParam[param] == 0:
                        d[param] = ''
                    else:
                        d[param] = appuiParam[param]

            for param in ['arma']:
                if param in appuiParam.keys():
                    if appuiParam[param] == 0:
                        d[param] = False
                    else:
                        d[param] = True
            #print(appuiParam['arma'])
            #print(d['arma'])
            # if arrachement:
            #     # print("arrachement: ", str(appuiListe[nOuv]))
            #     d = {**d, **{
            #         "Rta": {"calcul": True}
            #     }}
            # print("projetPieu appuiParam[nappe]", appuiParam["nappe"])
            # print("projetPieu d[nappe]", d["nappe"])
            donnees['pieuPerso'].append(d)

    print("projetPieu:Ficher de la liste des cas de charges individuel créé: %s" % filename)

    from Pieu.projet import projetPieu as projetPieu0
    pieuList = projetPieu0(donnees, pieuParam, dispo, [p['Id'] for k,p in dispo.items() if p['nElements'] > 0])

    # Harmoniser les pieux
    semelles = {}
    for p in pieuList:
        if p.semelle != '':
            if p.semelle not in semelles.keys():
                semelles[p.semelle] = {'diametre': 0.0, 'inf': 1000000.0}
            semelles[p.semelle]['diametre'] = max(semelles[p.semelle]['diametre'], p.diametre) 
            semelles[p.semelle]['inf'] = min(semelles[p.semelle]['inf'], p.inf) 
    #print(semelles)
    for i, p in enumerate(pieuList):
        if p.semelle != '':
            donnees['pieuPerso'][i]['diametre'] = semelles[p.semelle]['diametre']
            donnees['pieuPerso'][i]['nivAncrageMini'] = semelles[p.semelle]['inf']

    pieuList = projetPieu0(donnees, pieuParam, dispo, [p['Id'] for k,p in dispo.items() if p['nElements'] > 0])
    for p in pieuList:
        if 'ratio' in dispo[p.nom].keys():
            p.ratio = dispo[p.nom]['ratio']

    return outputPieuList(pieuList, pieuParam)

def outputPieuList(pieuList, pieuParam):
    txt = ""
    txt += "\n".join([",".join([str(p.id), p.nom, str(p.x), str(p.y)]) for p in pieuList])
    f = open(pieuParam['folder'] + "/coor.csv", "w")
    print("projetPieu:Ficher des coordonnées des appuis créé: %s" % (pieuParam['folder'] + "/coor.csv"))
    f.write(txt)
    f.close()
    
    def transAttr(attr):
        trans = {
            "sectionP.barLong.nBars": "nBars",
            "sectionP.barLong.diametre": "HA",
        }
        if attr in trans.keys():
            return trans[attr]
        else:
            return attr

    def getValue(p, attr):
        if attr == "nPieu":
            if (p.angleNpieux >= 60):
                return p.nPieuX*p.nPieuY + (p.nPieuX - 1)*(p.nPieuY - 1)
            return p.nPieuX*p.nPieuY
        else:
            return getChildAttr(p, attr)

    from Core.attr import getChildAttr
    output = [{transAttr(attr): getValue(p, attr) for attr in ["nom", "ouvrage", "typeFondation", "nPieu", "nAppuis", "nElements", "diametre", "sectionP.barLong.nBars", "sectionP.barLong.diametre", "plateforme", "sup", "supEff", "inf", "Lcage", "Lf", "ratio", "Ce", "tauxTravail", "tauxTraction"]} for p in pieuList if p.typeFondation != "barrette"]

    output += [{transAttr(attr): getValue(p, attr) for attr in ["nom", "ouvrage", "typeFondation", "nPieu", "nAppuis", "nElements", "epaisseur", "largeur", "plateforme", "sup", "supEff", "inf", "Lf", "ratio", "Ce", "tauxTravail", "tauxTraction"]} for p in pieuList if p.typeFondation == "barrette"]

    for p in output:
        for key, value in p.items():
            if type(value) is float:
                p[key] = round(value*100.0)/100.0

    for i, p in enumerate(output):
        for c in pieuList[i].chargeList:
            key = 'N_' + c.etat
            if (key + '_max') not in p.keys():
                p[key + '_max'] = round(c.N*p['nPieu'])
                p[key + '_min'] = round(c.N*p['nPieu'])
            else:
                p[key + '_max'] = max(p[key + '_max'], round(c.N*p['nPieu']))
                p[key + '_min'] = min(p[key + '_min'], round(c.N*p['nPieu']))

        if 'N_CARA_max' in p.keys():
            if p['typeFondation'] == "barrette":
                p['sbMoy(MPa)'] = round(p['N_CARA_max']/p['nPieu']/p['epaisseur']/p['largeur']/10.0)/100.0
            else:
                p['sbMoy(MPa)'] = round(p['N_CARA_max']/p['nPieu']/(3.14159*pow(p['diametre'],2)/4.0)/10.0)/100.0
        
        p['fckEff'] = round(pieuList[i].fck_eff*100.0)/100.0
        p['0.3fckEff'] = round(0.3*pieuList[i].fck_eff*100.0)/100.0

    txt = ','.join(list(output[0].keys())) + '\n'
    for p in output:
        txt += ','.join([str(p[key]) for key in p.keys()]) + '\n'
    
    # print(txt)
    with open(pieuParam['folder'] + "/results.csv", "w", encoding='utf-8') as f:
    	f.write(txt)

    import pyexcel as p
    p.save_as(array=[list(output[0].keys())] + [[str(p[key]) for key in p.keys()] for p in output], dest_file_name=pieuParam['folder'] + "/results.xls")
    
    tables = getTables(pieuParam, pieuList)

    import json
    with open(pieuParam['folder'] + '/paramJson.json', 'w', encoding='utf-8') as f:
        json.dump({
            "typeJson": "projetPieuxJson",
            'data': pieuParam,
            'output': output,
            'tables': tables
        }, f, ensure_ascii=False, indent=4)

    dxfFile(pieuParam, pieuList)

    recap = {
        "dMax": max([p.diametre for p in pieuList]),
        "dMin": min([p.diametre for p in pieuList]),
        "infMin": min([p.inf for p in pieuList]),
    }

    return {
        'recap': recap,
        'data': pieuParam,
        "output": output,
        "tables": tables,
        "pieuList": pieuList
    }

def getTables(pieuParam, pieuList = None):

    # from Core.Display.getTable import getTable
    from Note.Tex.texTermes import getObj, getTable

    
    import latex2mathml.converter

    from importJson import importJson
    display = importJson(pieuParam['display'])

    def include(test, l):
        for i in l:
            if i in test:
                return True
        return False

    def getTables1(obj, table):
        
        output = {}
        output['usecols'] = []
        output['unite'] = []

        mathSigns = ['{', '}', '_', '^', '\\']
        
        # print("projetPieu/getTables", len(table['']))
        for param in ['usecols', 'unite']:
            # print(table[param])
            for col in table[param]:
                if include(col, mathSigns):
                    # print(col)
                    output[param].append({"type": "math", "value": latex2mathml.converter.convert(col)})
                else:
                    output[param].append({"type": "text", "value": col})

            # print(table[param], output[param])
            # table[param] = output[param]

        for param in ['caption']:
            output[param] = table[param]

        # table['table'] = getTable(obj, table)[1:]
        output['table'] = getTable(obj, table)[1:]
        return output

    tables = {}
    from getList import txt2List
    # print(display)
    for tablename, table in display.items():
        if "type" in table.keys():
            if (table["type"] == "table"):
                if ("show" in table["spec"]):
                    print("projetPieu/getTables", tablename)
                    if "object" in table.keys():
                        if type(table['object']['id']) is str:
                            idList = txt2List(table['object']['id'])
                            for i, obj in enumerate(getObj(pieuList, table['object'])):
                                # print(obj)
                                tables[tablename + str(i)] = getTables1(obj, table)
                                # tables[tablename + str(i)]['caption'] += str(i)
                                tables[tablename + str(i)]['caption'] += pieuList[idList[i]].nom
                        else:
                            # obj = getObj(pieuList, table['object'])
                            tables[tablename] = getTables1(getObj(pieuList, table['object']), table)
                    else:
                        # obj = pieuList
                        tables[tablename] = getTables1({"pieuList": pieuList}, table)

                    # for i in range(len(tables[tablename]['table'])):
                    #     for j in range(len(tables[tablename]['table'][i])):
                    #         if col:
                    #             col = "o"
                    #         else:
                    #             col = "x"
    
    # print(tables)

    return tables

def dxfFile(pieuParam, pieuList = None):
    from readCsv import readCsvJson
    dispo = readCsvJson(pieuParam['folder'] + "/" + pieuParam['dispo'], startLine=2, keyLine=1, colkey=3, delimiter=",")

    # if appuiListe0:
    data = {}
    data['appuis'] = [{
        'id': p['Appui'],
        'x': p['x'],
        'y': p['y']
    } for k, p in dispo.items()]

    # print(data)typeFondation
    if pieuList != None:
        data['pieux'] = [{
            "nom": pieu.nom,
            "type": pieu.typeFondation,
            "diametre": pieu.diametre,
            "epaisseur": pieu.epaisseur,
            "largeur": pieu.largeur,
            "nPieuX": pieu.nPieuX,
            "nPieuY": pieu.nPieuY,
            "DtubeMax": pieu.DtubeMax,
            "angleNpieux": pieu.angleNpieux,
            "x": pieu.x,
            "y": pieu.y,
            "rotation": pieu.rotation,
            "distanceX": pieu.distanceX,
            "distanceY": pieu.distanceY,
            "translateX": pieu.translateX,
            "translateY": pieu.translateY,
            "Lf": round((pieu.plateforme - pieu.inf)*10.0)/10.0,
        } for pieu in pieuList if pieu.typeFondation == 'barrette']
        data['pieux'] += [{
            "nom": pieu.nom,
            "type": pieu.typeFondation,
            "diametre": pieu.diametre,
            "nPieuX": pieu.nPieuX,
            "nPieuY": pieu.nPieuY,
            "DtubeMax": pieu.DtubeMax,
            "angleNpieux": pieu.angleNpieux,
            "x": pieu.x,
            "y": pieu.y,
            "rotation": pieu.rotation,
            "distanceX": pieu.distanceX,
            "distanceY": pieu.distanceY,
            "translateX": pieu.translateX,
            "translateY": pieu.translateY,
            "Lf": round((pieu.plateforme - pieu.inf)*10.0)/10.0,
        } for pieu in pieuList if pieu.typeFondation != 'barrette']
    else:
        data['pieux'] = [{
            'nom': p['Appui'],
            "diametre": p['diametre'],
            "nPieuX": p['nPieuX'],
            "nPieuY": p['nPieuY'],
            "DtubeMax": p['DtubeMax'],
            "angleNpieux": p['angleNpieux'],
            "rotation": p['rotation'],
            "distanceX": p['distanceX'],
            "distanceY": p['distanceY'],
            "translateX": p['translateX'],
            "translateY": p['translateY'],
            "Lf": 0.0,
            'x': p['x'],
            'y': p['y']
        } for k, p in dispo.items()]
    
    from Pieu.dxfPieu import dxfPieu
    filedxf = pieuParam['folder'] + '/' + pieuParam['dxfFilename']
    dxfPieu(data, filedxf, {'dxfLayOff': pieuParam['dxfLayOff'].split('.')})

def distanceMini(pieuParam, pieuList = None):
    from readCsv import readCsvJson
    dispo = readCsvJson(pieuParam['folder'] + "/" + pieuParam['dispo'], startLine=2, keyLine=1, colkey=3, delimiter=",")
    results = readCsvJson(pieuParam['folder'] + "/" + "results.csv", startLine=2, keyLine=1, colkey=1, delimiter=",")

    from Pieu.pieuDispo import pieuDispo

    dispo1 = []
    for nom, pieu in dispo.items():
        if pieu['nElements'] > 0:
            if nom in results.keys():
                pieu['diametre'] = results[nom]['diametre']

            if (pieu['nPieuX']*pieu['nPieuY']) > 1:
                coors, semelles = pieuDispo(pieu)
                for c in coors:
                    c['Appui'] = pieu['Appui']
                dispo1 += coors
            else:
                dispo1.append(pieu)

    def distance(p, p0):
        return pow(pow(p['x'] - p0['x'],2) + pow(p['y'] - p0['y'],2), 0.5)

    distance1 = {}
    for i, p in enumerate(dispo1):
        dmin = min([distance(p, p0) for j, p0 in enumerate(dispo1) if i !=j])
        if p['Appui'] in distance1.keys():
            distance1[p['Appui']] = min(dmin, distance1[p['Appui']])
        else:
            distance1[p['Appui']] = dmin
    
    txt = ''
    for nom, dmin in distance1.items():
        txt += nom + ',' + str(dmin) + '\n'
    
    with open(pieuParam['folder'] + "/distance.csv", "w", encoding='utf-8') as f:
    	f.write(txt)
    print("File ", pieuParam['folder'] + "/distance.csv" , " created")

    #for appui, d in distance1.items():
    #    dispo[appui]['DtubeMax'] = d
    #    dispo[appui]['d'] = d

    #txt = ','.join(dispo[list(dispo.keys())[0]].keys()) + '\n'
    #for k, p in dispo.items():
    #    # print(p)
    #    txt += ','.join([str(value) for k, value in p.items()]) + '\n'

    #with open(pieuParam['folder'] + "/" + pieuParam['dispo'], "w", encoding='utf-8') as f:
    #	f.write(txt)
    #
    #print("File ", pieuParam['dispo'], " modified")

def repartition(pieuParam):
    from readCsv import readCsvJson, readCsvList
    dispo = readCsvJson(pieuParam['folder'] + "/" + pieuParam['repartition']['dispo'], startLine=2, keyLine=1, colkey=3, delimiter=",")
    solli = readCsvList(pieuParam['folder'] + "/" + pieuParam['repartition']['inputCharges'], startLine=3)

    def distance(p, p0):
        return pow(pow(p['x'] - p0['x'],2) + pow(p['y'] - p0['y'],2), 0.5)

    from Pieu.pieuDispo import pieuDispo
    dispo0 = {}
    for nom, pieu in dispo.items():
        if (pieu['nPieuX']*pieu['nPieuY']) > 1:

            coors, semelles = pieuDispo(pieu)

            cdg = {
                'x': sum([c['x'] for c in coors])/len(coors),
                'y': sum([c['y'] for c in coors])/len(coors),
            }

            sumX2 = sum([pow(c['x'] - cdg['x'],2) for c in coors])
            sumY2 = sum([pow(c['y'] - cdg['y'],2) for c in coors])
            sumR2 = sum([pow(c['x'] - cdg['x'],2) + pow(c['y'] - cdg['y'],2) for c in coors])

            # print(pieu['Appui'], coors, sumR2)
            
            if ("Nom" in pieu.keys()):
                if pieu['Nom'] != "":
                    nom = pieu['Nom']

            for i, c in enumerate(coors):
                # print(nom)
                key = nom + "-" + str(i+1)

                dispo0[key] = {}
                for k0, v in pieu.items():
                    dispo0[key][k0] = v

                dispo0[key]['nPieuX'] = 1
                dispo0[key]['nPieuY'] = 1
                dispo0[key]['Appui'] = key
                dispo0[key]['Merge'] = key
                dispo0[key]['angleNpieux'] = 0
                dispo0[key]['rotation'] = 0
                dispo0[key]['translateX'] = 0
                dispo0[key]['translateY'] = 0
                dispo0[key]['x'] = c['x']
                dispo0[key]['y'] = c['y']
                
                Ri = pow(pow(c['x'] - cdg['x'],2) + pow(c['y'] - cdg['y'],2), 0.5)
                for s in [s0 for s0 in solli if s0['Appui'] == pieu['Appui']]:

                    newCharge = {}
                    for k0, v in s.items():
                        if k0 in ['Fx', 'Fy', 'N', 'Mx', 'My', 'Mz']:
                            newCharge[k0] = 0
                        else:
                            newCharge[k0] = v
                            
                    newCharge['Appui'] = key
                    for k0 in ['Fx', 'Fy', 'N']:
                        newCharge[k0] = s[k0]/len(coors)
                    
                    newCharge['Fx'] += (cdg['y'] - c['y'])*s['Mz']/sumR2
                    newCharge['Fy'] += (c['x'] - cdg['x'])*s['Mz']/sumR2

                    if len(coors) == 2:
                        c1 = coors[0]
                        d1 = distance(coors[0], cdg)
                        d2 = -distance(coors[1], cdg)
                        if coors[1]['x'] > coors[0]['x']:
                            c1 = coors[1]
                            d1 = -distance(coors[0], cdg)
                            d2 = distance(coors[1], cdg)

                        L = distance(c1, cdg)
                        dx = c1['x'] - cdg['x']
                        dy = c1['y'] - cdg['y']
                        Mxp = s['Mx']*dx/L + s['My']*dy/L
                        Myp = -s['Mx']*dy/L + s['My']*dx/L
                        
                        # print(Mxp, Myp)

                        newCharge['Mx'] = Mxp*dx/L
                        newCharge['My'] = Mxp*dy/L

                        sumd2 = d1*d1 + d2*d2
                        if i == 0:
                            newCharge['N'] += Myp*d1/sumd2
                        else:
                            newCharge['N'] += Myp*d2/sumd2

                    elif len(coors) > 2:
                        if abs(sumX2) < 0.1:
                            newCharge['Mx'] = s['Mx']/len(coors)
                        else:
                            newCharge['N'] += s['My']*(c['x'] - cdg['x'])/sumX2
                        if abs(sumY2) < 0.1:
                            newCharge['My'] = s['My']/len(coors)
                        else:
                            newCharge['N'] += -s['Mx']*(c['y'] - cdg['y'])/sumY2

                    # if not ((newCharge['Fx'] == 0) & (newCharge['Fy'] == 0) & (newCharge['N'] == 0) & (newCharge['Mx'] == 0) & (newCharge['My'] == 0) & (newCharge['Mz'] == 0)):
                    #     solli.append(newCharge)

                    # Chaque pieu reprend toutes les charges
                    if pieuParam['repartition']['uni']:
                        for ii in range(len(coors)):
                            
                            key0 = nom + "-" + str(ii+1)
                            newCharge0 = {}
                            for k0, v in newCharge.items():
                                newCharge0[k0] = v
                            newCharge0['Appui'] = key0
                            solli.append(newCharge0)
                    else:
                        solli.append(newCharge)

        else:
            dispo0[nom] = {}
            for k0, v in pieu.items():
                dispo0[nom][k0] = v
    
    writeDispo(pieuParam['folder'] + "/" + pieuParam['repartition']['outputDispo'], dispo0, [])
    writeCharges(pieuParam['folder'] + "/" + pieuParam['repartition']['outputCharges'], solli)

def writeDispo(filename, dispo, gTotal):
    dispo0 = {}
    i = 0
    for p, v in dispo.items():
        if (p not in gTotal) & (v['nElements'] > 0):
            i += 1
            dispo0[p] = v
            dispo0[p]['Id'] = i
    
    for p, v in dispo.items():
        if p in gTotal:
            i += 1
            dispo0[p] = v
            dispo0[p]['Id'] = i
            dispo0[p]['nElements'] = 0
    
    for p, v in dispo.items():
        if (p not in gTotal) & (v['nElements'] == 0):
            i += 1
            dispo0[p] = v
            dispo0[p]['Id'] = i
    
    txt = ','.join(dispo0[list(dispo0.keys())[0]]) + '\n'
    for k, p in dispo0.items():
        txt += ','.join([str(value) for k, value in p.items()]) + '\n'

    with open(filename, "w", encoding='utf-8') as f:
    	f.write(txt)
    
    print("File ", filename, " created")

def writeCharges(filename, donnees):
    txt = ','.join(donnees[0]) + '\n'
    txt += ',,,,kNm,kNm,kNm,kN,kN,kN,,,,\n'
    for p in donnees:
        txt += ','.join([str(value) for k, value in p.items()]) + '\n'

    with open(filename, "w", encoding='utf-8') as f:
    	f.write(txt)
    
    print("File ", filename, " created")

def writeCharges0(filename, donnees):
    txt = "Appui,Cas,Mx,My,Mz,Fx,Fy,N,z\n"
    txt += ',,kNm,kNm,kNm,kN,kN,kN,\n'
    for p in donnees:
        txt += ','.join([str(value) for k, value in p.items()]) + '\n'

    with open(filename, "w", encoding='utf-8') as f:
    	f.write(txt)
    
    print("File ", filename, " created")

def merge(pieuParam):
    from readCsv import readCsvList, readCsvJson, readCsvJsonKeyList
    donnees = readCsvList(pieuParam['folder'] + "/" + pieuParam['merge']['inputCharges'], startLine=3)
    dispo = readCsvJson(pieuParam['folder'] + "/" + pieuParam['merge']['dispo'], startLine=2, keyLine=1, colkey=3, delimiter=",")

    from functools import reduce

    groupes = []
    for (key, value) in dispo.items():
        if value['Merge'] != key:
            gTotal = []
            if len(groupes) > 0:
                gTotal = reduce(lambda x, y: x+y, groupes)
            if value['Merge'] not in gTotal:
                groupes.append([value['Merge']])
            for g in groupes:
                if (value['Merge'] in g) & (key not in g):
                    g.append(key)

    # Get the coordiantes
    for d in donnees:
        d['x'] =dispo[d['Appui']]['x']
        d['y'] =dispo[d['Appui']]['y']

    groupes0 = {}
    for g in groupes:
        key = '-'.join(g)
        if dispo[g[0]]['Merge-Nom'] != "":
            key = dispo[g[0]]['Merge-Nom']
        dispo[key] = {}
        for k0, v in dispo[g[0]].items():
            dispo[key][k0] = v
        dispo[key]['Appui'] = key
        dispo[key]['Merge'] = key
        dispo[key]['x'] = 0.0
        dispo[key]['y'] = 0.0
        dispo[key]['Id'] = max([p['Id'] for k0, p in dispo.items()]) + 1
        if 'appuiPosition' in pieuParam['merge']:
            total = 0.0
            for p in g:
                t = sum([d[pieuParam['merge']['appuiPosition']['merge']] for d in donnees if (d[pieuParam['merge']['appuiPosition']['colonne']] == pieuParam['merge']['appuiPosition']['value']) & (d['Appui'] == p)])
                dispo[key]['x'] += dispo[p]['x']*t
                dispo[key]['y'] += dispo[p]['y']*t
                total += t

            dispo[key]['x'] /= total
            dispo[key]['y'] /= total
        else:
            dispo[key]['x'] = sum([dispo[k]['x'] for k in g])/len(g)
            dispo[key]['y'] = sum([dispo[k]['y'] for k in g])/len(g)

        dispo[key]['x'] = round(dispo[key]['x']*1000.0)/1000.0
        dispo[key]['y'] = round(dispo[key]['y']*1000.0)/1000.0

        keyUnique = list(set([s[pieuParam['merge']['keyUnique']] for s in donnees if (s['Appui'] in g)]))
        for k in keyUnique:
            chargesList = [s for s in donnees if (s['Appui'] in g) & (s[pieuParam['merge']['keyUnique']] == k)]
            
            newCharge = {}
            for k0, v in chargesList[0].items():
                newCharge[k0] = v
            newCharge['Appui'] = key
            for k0 in [ 'Fx', 'Fy', 'N', 'Mx', 'My', 'Mz']:
                newCharge[k0] = sum([c[k0] for c in chargesList])

            newCharge['Mx'] += sum([c['N']*(c['y'] - dispo[key]['y']) for c in chargesList])
            newCharge['My'] += sum([c['N']*(c['x'] - dispo[key]['x']) for c in chargesList])
            newCharge['Mz'] += sum([c['Fy']*(c['x'] - dispo[key]['x']) for c in chargesList]) - sum([c['Fx']*(c['y'] - dispo[key]['y']) for c in chargesList])
            
            donnees.append(newCharge)
    
    writeDispo(pieuParam['folder'] + "/" + pieuParam['merge']['outputDispo'], dispo, reduce(lambda x, y: x+y, groupes))
    writeCharges(pieuParam['folder'] + "/" + pieuParam['merge']['outputCharges'], donnees)

def getCharges(pieuParam):
    # * =========================================================
    # TODO: Cas de charges
    # * =========================================================
    def writeSolli(casDeCharges, filename):
        val = ['Appui', 'Cas', 'Etat', 'Approche', 'Mx', 'My', 'Mz', 'Fx', 'Fy', 'N', 'z']
        unite = [' ',   ' ',    ' ',        ' ',   "kNm", "kNm","kNm","kN", "kN", "kN", '']

        txt = ','.join(val) + '\n'
        txt += ','.join(unite) + '\n'
        for c in casDeCharges:
            txt += ','.join([str(c[key]) for key in val]) + '\n'
            
        with open(filename, "w") as f:
            f.write(txt)
        print("File ", filename, " created")

    casDeCharges = []
    for combi in pieuParam['combinaison']:
        combi['folder'] = pieuParam['folder']
        if combi['listCombi']:
            from Charges.getCombi import getCombi
            from threading import Thread
            thread = Thread(target=getCombi(combi))
            thread.start()

        if combi['listCasCharges']:
            from Charges.getCasCharges import getCasCharges
            casDeCharges += getCasCharges(combi)

    if len(casDeCharges) > 0:
        from threading import Thread
        thread = Thread(target=writeSolli(casDeCharges, pieuParam['folder'] + "/" + pieuParam['solli']))
        thread.start()

def getChargesCsv(pieuParam):
    from readCsv import readCsvJson, readCsvList
    csvCharges = readCsvList(pieuParam['folder'] + "/" + pieuParam['csvCharges']['input'], startLine=2)
    dispo = readCsvJson(pieuParam['folder'] + "/" + pieuParam['dispo'], startLine=2, keyLine=1, colkey=3, delimiter=",")

    charges = {}
    groupe = []
    for key, value in csvCharges[0].items():
        unite = 1.0
        if csvCharges[2][key] == "t":
            unite = 10.0
        charges[key] = {
            "unique": value,
            "element": csvCharges[1][key],
            "unite": unite
        }

        ingroupe = False
        for g in groupe:
            if value in g:
                g.append(key)
                ingroupe = True
        if (not ingroupe) & (key != "Appui"):
            groupe.append([key])
    

    output = []
    for c in csvCharges[3:]:
        for g in groupe:
            c0 = {"Appui": c['Appui'], "Cas": charges[g[0]]['unique'], "Mx": 0.0, "My": 0.0, "Mz": 0.0, "Fx": 0.0, "Fy": 0.0, "N": 0.0, "z": dispo[c['Appui']]['sup']}
            for c1 in g:
                c0[charges[c1]['element']] += c[c1]*charges[c1]['unite']
            output.append(c0)

    writeCharges0(pieuParam['folder'] + "/" + pieuParam['csvCharges']['output'], output)

def numeroter(pieuParam):
    from readCsv import readCsvList
    # dispo = readCsvJson(pieuParam['folder'] + "/" + pieuParam['repartition']['dispo'], startLine=2, keyLine=1, colkey=3, delimiter=",")
    solli = readCsvList(pieuParam['folder'] + "/" + pieuParam['numeroter']['input'], startLine=3)
    key = pieuParam['numeroter']['colOutput']

    appui = None
    i = 0
    for s in solli:
        if key not in s.keys():
            s[key] = 0
        if appui == s[pieuParam['numeroter']['colonne']]:
            i += 1
            s[pieuParam['numeroter']['colOutput']] = i
        else:
            i = 0
        appui = s[pieuParam['numeroter']['colonne']]
    
    writeCharges(pieuParam['folder'] + "/" + pieuParam['numeroter']['output'], solli)
    
if __name__ == "__main__":
    import sys

    if len(sys.argv) < 4:
    	print("Paramètres insuffisantes")
    	raise SystemExit(0)

    projetName = sys.argv[1]
    version = sys.argv[2] + '/'

    folder = "C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/"

    projetDir = folder + projetName
    projetVerDir = projetDir + '/' + version

    import os
    if not os.path.isdir(projetDir):
    	print ("Error : dossier %s n'existe pas" % projetDir )
    	raise SystemExit(0)
    if not os.path.isdir(projetVerDir):
    	print ("Error : dossier %s n'existe pas" % projetVerDir )
    	raise SystemExit(0)
    
    from importJson import importJson
    param = importJson(projetVerDir + 'param.json')
        
    import sys

    from threading import Thread
    from readCsv import readCsvJsonStr

    for i in range(3,len(sys.argv),1):
        if sys.argv[i] == "main":
            output = projetPieu(param)
            # * ======================= TEX - PDF =========================
            # TODO: Notes de calculs
            # * ===========================================================
            print("projetPieu notes")
            if "notes" in param.keys():
                from Note.Tex.note import note
                from readCsv import readCsvList
                for note1 in param['notes']:
                    noteClasse = note(note1)
                    if 'dir' not in note1.keys():
                        noteClasse.dir = param['folder'] + '/notes//' + note1['nom']
                    else:
                        noteClasse.dir = note1['dir']
                    noteClasse.termes = importJson(noteClasse.dir + '//' + note1['termes'])

                    # figures0 = readCsvList(noteClasse.dir + '/' + note1['figures'], startLine=2, keyLine=1, delimiter=",")
                    # figures = {}
                    # for f in figures0:
                    #     if f['Terme'] in figures.keys():
                    #         if 'sub' not in figures[f['Terme']]:
                    #             figures[f['Terme']]['sub'] = []
                    #         figures[f['Terme']]['sub'].append(f)
                    #     else:
                    #         figures[f['Terme']] = f
                    # # print(figures['charge1'])
                    # # readCsvJson(noteClasse.dir + '/' + note1['figures'], startLine=2, keyLine=1, colkey=1, delimiter=",")


                    # noteClasse.termes = {
                    #     **noteClasse.termes,
                    #     **figures
                    # }

                    # # print(noteClasse.chapitres[0])
                    noteClasse.preTermes = {}
                    # # print(noteClasse.preTermes)

                    with open(noteClasse.dir + '/' + note1['figures'],encoding='utf-8') as f:
                    	txt = f.read()

                    txt = noteClasse.getPreTermes(txt)

                    figures = readCsvJsonStr(txt, startLine=2, keyLine=1, colkey=1, delimiter=",")

                    for f in figures.keys():
                    	# print()
                    	if figures[f]['Page'] == "all":
                    		if os.path.isfile("C:" + figures[f]['Folder'] + figures[f]['File']+ ".pdf"):
                    			# print("C:" + figures[f]['Folder'] + figures[f]['File']+ ".pdf")
                    			# print(figures[f]['Page'])
                    			from PyPDF2 import PdfFileReader
                    			# "C:\Users\mnnguyen\Documents\Gcpm\users\ngoc2012\Gentilly\RIDO"
                    			pdf = PdfFileReader(open("C:" + figures[f]['Folder'] + figures[f]['File']+ ".pdf",'rb'))
                    			nPages = pdf.getNumPages()
                    			if nPages == 1:
                    				figures[f]['Page'] = "1"
                    			else:
                    				figures[f]['Page'] = "1-" + str(nPages)
                    			# print(figures[f]['Page'])
                    		else:
                    			next
                    			# print("File C:" + figures[f]['Folder'] + figures[f]['File']+ ".pdf does not exist")
                    # print(readCsvJson(noteClasse.dir + '/' + note1['figures'], startLine=2, keyLine=1, colkey=1, delimiter=","))
                    noteClasse.termes = {
                    	**importJson(noteClasse.dir + '/' + note1['termes']),
                    	**figures
                    }

                    # noteClasse.delimiters = note1['delimiters']
                    noteClasse.param = note1
                    noteClasse.projet = output

                    if note1['tex']:
                        # thread = Thread(target=self.getTex)
                        # thread.start()
                        noteClasse.getTex()
                    #noteClasse.getPdf()

        if (sys.argv[i] == "note") | (sys.argv[i] == "main"):
            # * ======================= TEX - PDF =========================
            # TODO: Notes de calculs
            # * ===========================================================
            if "notes" in param.keys():
                from Note.Tex.note import note
                from readCsv import readCsvList
                for note1 in param['notes']:
                    noteClasse = note(note1)
                    if 'dir' not in note1.keys():
                        noteClasse.dir = param['folder'] + '/notes//' + note1['nom']
                    else:
                        noteClasse.dir = note1['dir']

                    with open(noteClasse.dir + '/' + note1['figures'],encoding='utf-8') as f:
                    	txt = f.read()

                    txt = noteClasse.getPreTermes(txt)

                    figures = readCsvJsonStr(txt, startLine=2, keyLine=1, colkey=1, delimiter=",")

                    for f in figures.keys():
                    	# print()
                    	if figures[f]['Page'] == "all":
                    		if os.path.isfile("C:" + figures[f]['Folder'] + figures[f]['File']+ ".pdf"):
                    			# print("C:" + figures[f]['Folder'] + figures[f]['File']+ ".pdf")
                    			# print(figures[f]['Page'])
                    			from PyPDF2 import PdfFileReader
                    			# "C:\Users\mnnguyen\Documents\Gcpm\users\ngoc2012\Gentilly\RIDO"
                    			pdf = PdfFileReader(open("C:" + figures[f]['Folder'] + figures[f]['File']+ ".pdf",'rb'))
                    			nPages = pdf.getNumPages()
                    			if nPages == 1:
                    				figures[f]['Page'] = "1"
                    			else:
                    				figures[f]['Page'] = "1-" + str(nPages)
                    			# print(figures[f]['Page'])
                    		else:
                    			next
                    			# print("File C:" + figures[f]['Folder'] + figures[f]['File']+ ".pdf does not exist")
                    # print(readCsvJson(noteClasse.dir + '/' + note1['figures'], startLine=2, keyLine=1, colkey=1, delimiter=","))
                    noteClasse.termes = figures

                    # noteClasse.delimiters = note1['delimiters']
                    noteClasse.param = note1
                    #noteClasse.projet = output
                    if note1['tex']:
                        # thread = Thread(target=self.getTex)
                        # thread.start()
                        noteClasse.getTexFigure()
                    noteClasse.getPdf()

        if sys.argv[i] == "charges":
            thread = Thread(target=getChargesCsv(param))
            thread.start()
        if sys.argv[i] == "merge":
            thread = Thread(target=merge(param))
            thread.start()
        if sys.argv[i] == "solli":
            thread = Thread(target=getCharges(param))
            thread.start()
        if sys.argv[i] == "repartition":
            thread = Thread(target=repartition(param))
            thread.start()
        
        def distance(p, p0):
            return pow(pow(p['x'] - p0['x'],2) + pow(p['y'] - p0['y'],2), 0.5)
        # Dessiner le plan d'implantation à partir de dispo
        if sys.argv[i] == "sondages":
            #sondagesList0 = []
            #if 'coucheListFolder' in param.keys():
            #    from os import listdir
            #    from os.path import isfile, join
            #    onlyfiles = [f for f in listdir(param['coucheListFolder']) if isfile(join(param['coucheListFolder'], f))]
            #    for f in onlyfiles:
            #        #print(f)
            #        f0 = f.split('.')
            #        sondagesList0.append(f0[0])
            print(param['implantationSondages'])
            from readCsv import readCsvList, readCsvJson
            solli = readCsvList(param['folder'] + "/" + param['solli'], startLine=3)
            dispo = readCsvJson(param['folder'] + "/" + param['dispo'], startLine=2, keyLine=1, colkey=3, delimiter=",")
            impl = readCsvList(param['implantationSondages'], startLine=3)
            txt = ''
            for p in dispo.keys():
                #print(dispo[p]['Appui'])
                dis = []
                sondagesList = ""
                for s in impl:
                    dis.append(distance(dispo[p],s))
                for j,s in enumerate(impl):
                    if abs(dis[j] - min(dis)) < min(dis):
                        if sondagesList == "":
                            sondagesList += s['sondage']
                        else:
                            sondagesList += "-" + s['sondage']
                #print(sondagesList)
                txt += p + ',' + sondagesList + '\n'

            filename = param['folder'] + "/implaS.csv"
            with open(filename, "w", encoding='utf-8') as f:
                f.write(txt)
            
            print("File ", filename, " created")

        if sys.argv[i] == "dxf":
            dxfFile(param)

        if sys.argv[i] == "distance":
            distanceMini(param)

        # Déterminer les coordonnées des appuis à partir du plan dxf  
        if sys.argv[i] == "getImplDXF":
            from getImplDXF import getImplDXF
            param['getImplDXF']['folder'] = param['folder']
            getImplDXF(param['getImplDXF'])
            
        if sys.argv[i] == "numeroter":
            numeroter(param)
