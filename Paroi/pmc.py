# -*- coding: utf-8 -*-
def sectionExt(Lpan, ep, angle, R1):
    import math
    R2 = pow(Lpan*Lpan/4.0 + R1*R1, 0.5)
    L1 = Lpan/2.0 - R1*math.tan(angle/2.0)
    S1 = L1*L1*math.tan(angle)/2.0
    beta = 2*math.asin(L1/R2*math.cos(angle/2))

    S2 = R2*R2*beta/2.0 - R2*R2/2.0*math.sin(beta)
    
    S3 = L1*L1/2.0*math.sin(angle)

    # print(L1, S1, S2, S3, (2*S1 + S2 + S3), beta*180.0/math.pi, R2)
    return (2*S1 + S2 + S3)

def sectionPanneaux(Lpan, ep, angle, R1):
    import math
    L1 = Lpan/2.0 - R1*math.tan(angle/2.0)
    L2 = Lpan/2.0 - (R1 - ep)*math.tan(angle/2.0)
    S1 = L1*L1*math.tan(angle)/2.0
    return 2.0*(ep*(L1/2.0+L2/2.0) - S1)

def paroimoulecirculaire(projetParam, paroiName):
    
    data = dict()
    paroiParam = projetParam['panneautage'][paroiName]

    # =====================================================
    # Paramètres et résultats dans le fichier LST RIDO 
    from Parser.Coupe.Rido.donneesRidoJson import donneesRidoJson
    # print(paroiParam['filename'])
    data = donneesRidoJson(paroiParam['folderRIDO'] + '/' + paroiParam['filename'])

    # ep = float(data['param']['Eppm'])
    # ASpm = float(data['param']['ASpm'])
    # AIpm = float(data['param']['AIpm'])
    # data['param']['radier'] = paroiParam['radier']

    TN = float(paroiParam['TN'])
    ep = float(paroiParam['epaisseur'])
    ASpm = TN + 0.0
    AIpm = float(paroiParam['AIpm'])
    FF = float(paroiParam['FFRIDO'])

    print(data['couches'])
    
    """
    from Geotech.couche import couche
    rapport = dict()
    rapport['SP1'] = couche(data['couches'])
    
    from Pieu.pieuCirc import pieuCirc

    newPieu = pieuCirc({
        "typeFondation" : "FB",
        "norme": "EC",
        "pointe": False,
        "diametre": ep,
        "plateforme": float(paroiParam['TN']),
        "sup": FF,
        "supEff": paroiParam['AIpmRIDO'],
        "defautImpl" : 0.0,     
        "defautIncl" : 0.0,
        "controleRenforce" : False,
        "nivAncrageMini": paroiParam['AIpmRIDO'],
        "sondages": ["SP1"],
        "arma": False,
        "portance": False,
        "diaMini": False
    })

    newPieu.inf = newPieu.nivAncrageMini

    newPieu.section = 0.52
    newPieu.perimetre = 2.0
    newPieu.getPortance()
    """

    data['paroiName'] = paroiName
    print(data['paroiName'])
    data['type'] = 'PMC'
    
    data['param'] = {**data['param'], **paroiParam}

    Lbenne = projetParam['benneList'][0]['LP']
    LMmoy = projetParam['benneList'][0]['LMmoy']

    R1 = paroiParam['diametre']/2.0 + paroiParam['defautImplantation'] + paroiParam['defautInclinaison']*(ASpm - paroiParam['radier']) + ep
    R2 = pow(Lbenne*Lbenne/4.0 + R1*R1, 0.5)

    import math
    phi1 = 2.0*math.atan( Lbenne/2.0 / R1 )
    phi2 = 2.0*math.asin( LMmoy/2.0 / R2 )
    nPan = math.ceil(2.0*math.pi/(phi1*2.0 + phi2))
    phi2 = 2.0*math.pi/nPan - 2*phi1

    # print(R1, R2, ep, nPan, paroiParam['diametre'], ASpm, paroiParam['radier'], projetParam['benneList'][0]['LP'], phi1*180/math.pi, phi2*180/math.pi)

    # ===================== Matériaux ======================
    from BA.Materiaux.beton import beton
    from BA.Materiaux.arma import arma
    beton = beton(projetParam['materiaux']['beton'])
    arma = arma(projetParam['materiaux']['arma'])

    data['materiaux'] = dict()
    data['materiaux']['beton'] = dict()
    
    data['materiaux']['beton']['fck'] = beton.fck
    data['materiaux']['beton']['classeResistance'] = beton.classeResistance
    data['materiaux']['beton']['classeBeton'] = beton.classe

    from BA.Materiaux.fckEff import getFckEff
    data['materiaux']['beton']['effectif'] = getFckEff({
        'fck': beton.fck,
        'typeFondation': 'FB',
        'B': ep,
        'L': ASpm-AIpm,
        'arme': True,
        'controleRenforce': False
    })

    # print(data['materiaux']['beton']['effectif'])
    # ====================== Vérification de la stabilité globale ===================
    data['stabilite'] = dict()

    # Soulèvement
    data['stabilite']['soulevement'] = dict()

    S1 = sectionPanneaux(Lbenne, ep, phi1/2.0 + phi2/2.0, R1)
    S2 = sectionPanneaux(Lbenne, ep, phi1, R1)

    # Poids paroi BA
    data['stabilite']['soulevement']['sectionParoi'] = nPan*(3.0*ep*Lbenne - 2.0*S1 - S2)
    data['stabilite']['soulevement']['poidsParoi'] = data['stabilite']['soulevement']['sectionParoi']*(ASpm - AIpm) * 24.0

    # Section extérieure de la fouille (approximative)
    L1 = Lbenne/2.0 - R1*math.tan(phi1/4.0 + phi2/4.0)
    data['stabilite']['soulevement']['sectionExt'] = math.pi*R2*R2 - nPan*3*(R2*R2*phi1/2.0 - R2*R2/2.0*math.sin(phi1)) + nPan*2*sectionExt(Lbenne, ep, phi1/2.0 + phi2/2.0, R1)
    data['stabilite']['soulevement']['volumeExt'] = data['stabilite']['soulevement']['sectionExt']*(ASpm - AIpm)
    data['stabilite']['soulevement']['sousPression'] = max((paroiParam['nappe'] - float(FF))* data['stabilite']['soulevement']['sectionExt'] * 10.0, 0.0)

    # Poids radier BA
    data['stabilite']['soulevement']['surfaceRadier'] = data['stabilite']['soulevement']['sectionExt'] - data['stabilite']['soulevement']['sectionParoi']
    data['stabilite']['soulevement']['poidsRadier'] = data['stabilite']['soulevement']['surfaceRadier']*(paroiParam['radier'] - float(FF))*24.0

    # NF P 94-282 Tableau A.3.1
    data['stabilite']['soulevement']['gammaGstb'] = 0.9 # 0.9 durable, 0.95 transitoire (§13.2 (2) NOTE 2)
    data['stabilite']['soulevement']['gammaQdst'] = 1.5
    data['stabilite']['soulevement']['taux'] = data['stabilite']['soulevement']['gammaQdst']*data['stabilite']['soulevement']['sousPression']/data['stabilite']['soulevement']['gammaGstb']/(data['stabilite']['soulevement']['poidsParoi'] + data['stabilite']['soulevement']['poidsRadier'])

    data['stabilite']['soulevement']['situation'] = 'durable'

    # print(data['stabilite']['sectionExt'], math.pi*R2*R2)
    # from Core.importJson import importJson
    # davidenkoff = importJson("C:/Users/mnnguyen/Documents/Luclak/Geotech/davidenkoff.json")
    # print(davidenkoff)

    # from Geotech.davidenkoff import davidenkoff
    # (phi1, phi2) = davidenkoff(0.5, 5.0)

    # ====================== Vérification de Renard ===================
    # Conformément à l'article §15.3 de la NF P 94-282
    from Geotech.renard import perteCharge, renard
    u = perteCharge({
        'd': ASpm - FF,
        't': FF - AIpm,
        'D': FF - AIpm + paroiParam['Dprenard']
    })
    
    data['Renard'] = dict()
    data['Renard'] = u
    data['Renard'] = renard(data['couches'], {
        'zh': FF,
        'zf': AIpm,
        'zw1': paroiParam['nappe'],
        'zw2': FF - 1.0,
        'i1': 1.0 - u['exacte'],
        'i2': u['exacte'],
        'gammaE': 10.0,
    })

    # print(data['Renard'])
    
    # print(u)
    # print(data['couches'])
    # print(data['stabilite'])

    # =============== Rigidité cylindrique =================
    resultats = dict()
    # data['phases'] = dict()
    data['recap'] = dict()
    # print(data['phases'][0]['table'])

    # print("Unité: ", data['param']['unite'])
    unite = 1.0 # kN (par défaut)
    if paroiParam['unite'] == "t":
        unite = 0.1

    # print(paroiParam['FOND'], paroiParam['CARA'], paroiParam['ACC'])
    
    from Core.Dict.getList import txt2List
    # paroiParam['FOND'] = txt2List(paroiParam['FOND'])
    # paroiParam['CARA'] = txt2List(paroiParam['CARA'])
    # paroiParam['ACC'] = txt2List(paroiParam['ACC'])

    etats = {
        'FOND': txt2List(paroiParam['FOND']),
        'CARA': txt2List(paroiParam['CARA']),
        'ACC': txt2List(paroiParam['ACC'])
    }

    for etat in etats.keys():
        data['recap'][etat] = {
            'contrainteBetonMax': 0.0,
            'buteeMax': 0.0,
            'deplacementMax': 0.0,
        }

    # print(paroiParam['FOND'], paroiParam['CARA'], paroiParam['ACC'])
    # print(etats)
    # for key, value in d.items():

    for phase in data['phases']:
        # print(phase['description'])
        etat0 = [etatName for etatName, etatList in etats.items() if phase['id'] in etatList]

        data['recap'][etat]['buteeMax'] = max(data['recap'][etat]['buteeMax'], phase['butee']['sol1'], phase['butee']['sol2'])

        # print(etat0)
        for key, item in phase['table'].items():
            if key not in resultats.keys():
                resultats[key] = dict()
                resultats[key]['niveau'] = key
                for etat in etats.keys():
                    resultats[key][etat] = dict()
                    resultats[key][etat]['deplacement'] = {
                        'max': 0.0,
                        'min': 0.0
                    }
                    resultats[key][etat]['butee'] = {
                        'max': 0.0,
                        'min': 0.0
                    }

            # Déplacement (RIDO: mm)
            for etat in etat0:
                resultats[key][etat]['deplacement']['max'] = max(resultats[key][etat]['deplacement']['max'], item['deplacement'])
                resultats[key][etat]['deplacement']['min'] = min(resultats[key][etat]['deplacement']['min'], item['deplacement'])
                resultats[key][etat]['deplacement']['max'] = max(resultats[key][etat]['deplacement']['max'], item['deplacement'])
                resultats[key][etat]['deplacement']['min'] = min(resultats[key][etat]['deplacement']['min'], item['deplacement'])
                
                data['recap'][etat]['deplacementMax'] = max(data['recap'][etat]['deplacementMax'], item['deplacement'], -item['deplacement'])


    for key, item in resultats.items():
        # print(ASpm, key)
        item['epaisseurEffectif'] = ep - 2.0*(paroiParam['defautImplantation'] + paroiParam['defautInclinaison']*(ASpm - key))
        # Rigidité cylindrique (MN/m par défaut)
        Rmoyen = R1 - ep/2

        item['ACC']['rigiditeCylindrique'] = 30.0*item['epaisseurEffectif']*1000.0/Rmoyen/Rmoyen
        item['FOND']['rigiditeCylindrique'] = 20.0*item['epaisseurEffectif']*1000.0/Rmoyen/Rmoyen
        item['CARA']['rigiditeCylindrique'] = 10.0*item['epaisseurEffectif']*1000.0/Rmoyen/Rmoyen

        # Contrainte béton (MPa)
        for etat in etats.keys():
            item[etat]['contrainteBeton'] = item[etat]['rigiditeCylindrique']*Rmoyen*item[etat]['deplacement']['max']/1000.0/ep

        
        # item['rigiditeCylindrique'] = {
        #     "ACC": 30.0*item['epaisseurEffectif']*1000000.0*unite,
        #     "FOND": 20.0*item['epaisseurEffectif']*1000000.0*unite,
        #     "CARA": 10.0*item['epaisseurEffectif']*1000000.0*unite
        # }

    data['resultats'] = resultats

    # =============== PANNEAUTAGE =================
    panneauList = []
    from Geometre.core import angleRotation
    from Geometre.point import point
    from Paroi.Panneau.panneau import panneau
    for i in range(nPan):
        
        phip = []
        # Angle principale
        phip.append(i*2.0*math.pi/nPan - phi1/2 - phi2/2)
        phip.append(i*2.0*math.pi/nPan)
        phip.append(i*2.0*math.pi/nPan + phi1/2 + phi2/2)

        for j, p in enumerate(phip):
            panneauList.append(panneau({
                'id': 3*i + j + 1,
                'label': str(i+1),
                'x': (R1-ep/2.0)*math.cos(p),
                'y': (R1-ep/2.0)*math.sin(p),
                'epaisseur': ep,
                'length': Lbenne,
                'ASpm': ASpm,
                'AIpm': AIpm,
                'rotZ': p*180.0/math.pi + 90.0,
            }))
            # print(panneauList[-1].rotZ)
            panneauList[-1].getStartEnd()

    # print("Lbenne =", Lbenne)
    # print("nPan =", nPan)
    # phi = 2.0*math.asin( paroiParam['pieu']['distance']/2.0 / R )
    # phi = 2.0*math.pi/nPieux

    
    data['panneaux'] = []
    Xmin = panneauList[0].start.x
    Ymin = panneauList[0].start.y
    Xmax = panneauList[0].start.x
    Ymax = panneauList[0].start.y
        
    for pan in panneauList:
    	data['panneaux'].append({
    		'id': pan.id,
    		'label': pan.label,
    		'x': pan.x,
    		'y': pan.y,
    		'typePan': pan.typePan, # cons, prim, ferm
    		'poly': pan.getPolyline(),
            'coupe': "Coupe1",
            "tirants": []
    	})
    	# print(data['panneaux'][-1]['poly'])
    	for i in range(4):
    		Xmin = min(data['panneaux'][-1]['poly'][2*i], Xmin)
    		Xmax = max(data['panneaux'][-1]['poly'][2*i], Xmax)
    		Ymin = min(data['panneaux'][-1]['poly'][2*i+1], Ymin)
    		Ymax = max(data['panneaux'][-1]['poly'][2*i+1], Ymax)

    data['coffrage'] = [] 
    data['edges'] = [] 
    data['cages'] = []
    data['butons'] = dict()
    # for pan in paroi0.cageList:
    # 	data['cages'].append({
    # 		'id': pan.id,
    # 		'label': pan.label,
    # 		'x': pan.x,
    # 		'y': pan.y,
    # 		'poly': pan.getPolyline()
    # 	})
        
    data['canvas'] = {
    	'x': {
    		'max': Xmax,
    		'min': Xmin
    	},
    	'y': {
    		'max': Ymax,
    		'min': Ymin
    	}
    }

    # print(data['panneaux'])
    # data['type'] = 'PS'
    # data['paroi'] = {'D': paroiParam['diametre']}
    # data['pieux'] = [{'pos': {'x': R*math.sin(phi*i), 'y': R*math.cos(phi*i)}, 'D': paroiParam['pieu']['diametre'] } for i in range(nPieux)]
    # data['canvas'] = {
    # 	'x': {
    # 		'max': R + paroiParam['pieu']['diametre']/2.0,
    # 		'min': -R - paroiParam['pieu']['diametre']/2.0
    # 	},
    # 	'y': {
    # 		'max': R + paroiParam['pieu']['diametre']/2.0,
    # 		'min': -R - paroiParam['pieu']['diametre']/2.0
    # 	}
    # }
    # from Paroi.dxfPS import dxfPS
    # filedxf = paroiParam['folder'] + '/' + paroiName + '_pan.dxf'
    # # dxfPS(data, filedxf)
    
    from Paroi.dxfPM import dxfPM
    filedxf = paroiParam['folder'] + '/' + paroiName + '_pan.dxf'
    dxfPM(data, filedxf)
    
    return data