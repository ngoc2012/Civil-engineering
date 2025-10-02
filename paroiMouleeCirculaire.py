# -*- coding: utf-8 -*-

from getEtats import getEtats
from paroiMoulee import getNiveauTranchantNul, getRapport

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

def paroiMouleeCirculaire(param, paroiName, coupeName):
        
    import os
    import math

    from tableJson import tableJson
    projetParam = tableJson(param)
    # paroiParam = param['panneautage'][paroiName]

    from Core.Dict.getList import txt2List
    # ====================================================================================
    # +++++++++++++++++++++++++++++++ RECAPITULATIF ++++++++++++++++++++++++++++++++++++++
    coupeDict = dict()
    paramRenard = {}
    coupeTxt = ""
    import os
    from time import gmtime, strftime

    paramCoupe = param['panneautage'][paroiName]['coupes'][coupeName]
    paramCoupe['nom'] = coupeName
    paroiParam = param['panneautage'][paroiName]['coupes'][coupeName]

    from RIDOLSTdonnees import RIDOLSTdonnees
    from RIDOLSTtables import RIDOLSTtables

    paramLST = RIDOLSTdonnees(paramCoupe['folder'] + '/' + coupeName + '.LST')
    phases = RIDOLSTtables(paramCoupe['folder'] + '/' + coupeName + '.LST', paramLST)

    Eppm = paramLST['param']['Eppm']
    ASpm = paramLST['param']['ASpm']
    AIpm = paramLST['param']['AIpm']
    AppRad = paramLST['param']['AppRad']
    FF = paramLST['param']['FF']

    # etats = {
    # 	etat: {
    # 		'phasesTxt': paramCoupe[etat],
    # 		'phases': txt2List(paramCoupe[etat])
    # } for etat in ['CARA', 'FOND', 'ACC']}

    # for e, etat in etats.items():
    # 	for p in ['Mmax', 'Mmin', 'Vmax', 'buteeSol1', 'buteeSol2', 'dMax', 'dTeteMax', 'p1Vmax', 'kranz']:
    # 		# print(etat['phases'])
    # 		if etat['phases'] == [0]:
    # 			etat[p] = 0.0
    # 		else:
    # 			if p in ['Mmin', 'kranz']:
    # 				etat[p] = min([phase[p] for phase in phases if (phase['id'] in etat['phases']) & (p in phase.keys())])
    # 			else:
    # 				etat[p] = max([phase[p] for phase in phases if (phase['id'] in etat['phases']) & (p in phase.keys())])
    # print(etats)

    etats, phasage = getEtats(paroiParam, phases)
    niveauTranchantNul = getNiveauTranchantNul(paramLST['param']['ASpm'], etats, phases)

    from BA.Materiaux.fckEff import getFckEff
    fckEff = getFckEff({
    	'fck': projetParam['materiaux']['beton']['fck'],
    	'typeFondation': 'FB',
    	'B': paramLST['param']['Eppm'],
    	'L': paramLST['param']['plateforme']-paramLST['param']['AIpm'],
    	'arme': True,
    	'controleRenforce': False
    })
    
    Eb = {}
    Eb['ACC'] = float(paramLST['param']['Eba'])
    Eb['FOND'] = float(paramLST['param']['Ebc'])
    Eb['CARA'] = float(paramLST['param']['Ebl'])
    Eb['EB'] = float(paramLST['param']['Ebl'])
    Eb['EH'] = float(paramLST['param']['Ebl'])
    Eb['EE'] = float(paramLST['param']['Eba'])
    # print(fckEff)
    errors = []
    for e, etat in etats.items():
        # R = paramLST['param']['diametre']/2.0 + paroiParam['defautImplantation'] + paroiParam['defautInclinaison']*(ASpm - AppRad) + Eppm/2.0
        R = paramLST['param']['diametre']/2.0 + paroiParam['defautImplantation'] + paroiParam['defautInclinaison']*(ASpm - AppRad) + Eppm/2.0
        etat['contrainteBeton'] = round(etat['dMax']/1000.0*Eb[e]/R/100.0*10.0)/10.0
        if e in ['EB', 'EH', 'CARA']:
            etat['contrainteBetonAdmissible'] = round( 0.3*fckEff['fck'] *10.0)/10.0
        elif e in ['EE', 'ACC']:
            etat['contrainteBetonAdmissible'] = round( fckEff['fcd']['ACC'] *10.0)/10.0
        elif e == 'FOND':
            etat['contrainteBetonAdmissible'] = round( fckEff['fcd']['FOND'] *10.0)/10.0
        if etat['contrainteBeton'] > etat['contrainteBetonAdmissible']:
            errors.append("Contrainte béton moyenne " + str(etat['contrainteBeton']) + " dépasse la limite " + str(etat['contrainteBetonAdmissible']))
        
    # Lbenne = paramCoupe['benneList'][0]['LP']
    # LMmoy = paramCoupe['benneList'][0]['LMmoy']

    Lbenne = param['panneautage'][paroiName]['pelleList'][0]['LP']
    LMmoy = param['panneautage'][paroiName]['pelleList'][0]['LMmoy']
        

    # print(diametre)
    # Rayon extérieur milieu panneau, côté extérieur
    R1 =paramLST['param']['diametre']/2.0 + paroiParam['defautImplantation'] + paroiParam['defautInclinaison']*(ASpm - AppRad) + Eppm
    # Rayon extérieur cornière
    R2 = pow(Lbenne*Lbenne/4.0 + R1*R1, 0.5)

    # print("R1", R1, "R2", R2)

    import math
    phi1 = 2.0*math.atan( Lbenne/2.0 / R1 )
    phi2 = 2.0*math.asin( LMmoy/2.0 / R2 )
    # print((2.0*math.pi%(phi1*2.0 + phi2)), ((2.0*math.pi - phi1)%(phi1*2.0 + phi2)))
    # if (2.0*math.pi%(phi1*2.0 + phi2)) < ((2.0*math.pi - phi1)%(phi1*2.0 + phi2)):
    #     nPan = math.ceil(2.0*math.pi/(phi1*2.0 + phi2))
    # else:
    #     nPan = math.ceil((2.0*math.pi - phi1)/(phi1*2.0 + phi2))
    phi3 = 2.0*math.atan( Lbenne/2.0 / R1 )
    # startPhi = 2.0*math.atan( paroiParam['nLP']*Lbenne/2.0 / R1 )
    startPhi = paroiParam['nLP']*phi3

    nPan = math.ceil((2.0*math.pi-startPhi)/(phi1*2.0 + phi2))
    phi2 = (2.0*math.pi-startPhi)/nPan - 2*phi1

    # print(R1, R2, Eppm, nPan, paroiParam['diametre'], ASpm, paroiParam['radier'], projetParam['benneList'][0]['LP'], phi1*180/math.pi, phi2*180/math.pi)

    # ===================== Matériaux ======================
    from BA.Materiaux.beton import beton
    from BA.Materiaux.arma import arma
    beton = beton(projetParam['materiaux']['beton'])
    arma = arma(projetParam['materiaux']['arma'])

    data = dict()
    data['paroiName'] = paroiName
    # data['materiaux'] = dict()
    # data['materiaux']['beton'] = dict()
        
    # data['materiaux']['beton']['fck'] = beton.fck
    # data['materiaux']['beton']['classeResistance'] = beton.classeResistance
    # data['materiaux']['beton']['classeBeton'] = beton.classe

    # from BA.Materiaux.fckEff import getFckEff
    # data['materiaux']['beton']['effectif'] = getFckEff({
    #     'fck': beton.fck,
    #     'typeFondation': 'FB',
    #     'B': Eppm,
    #     'L': ASpm-AIpm,
    #     'arme': True,
    #     'controleRenforce': False
    # })

    # print(data['materiaux']['beton']['effectif'])
    # ====================== Vérification de la stabilité globale ===================
    data['stabilite'] = dict()

    # Soulèvement
    data['stabilite']['soulevement'] = dict()

    # Section commune entre 2 panneaux à l'intérieur du panneau
    S1 = sectionPanneaux(Lbenne, Eppm, phi1/2.0 + phi2/2.0, R1)
    # Section commune entre 2 panneaux adjacent
    S2 = sectionPanneaux(Lbenne, Eppm, phi1, R1)
    S3 = sectionPanneaux(Lbenne, Eppm, phi3, R1)

    # Poids paroi BA
    data['stabilite']['soulevement']['sectionParoi'] = nPan*(3.0*Eppm*Lbenne - 2.0*S1 - S2) + paroiParam['nLP']*(Eppm*Lbenne - S3)
    # data['stabilite']['soulevement']['poidsParoi'] = data['stabilite']['soulevement']['sectionParoi']*(ASpm - AIpm) * 24.0

    # # Section extérieure de la fouille (approximative)
    # L1 = Lbenne/2.0 - R1*math.tan(phi1/4.0 + phi2/4.0)
    # data['stabilite']['soulevement']['sectionExt'] = math.pi*R2*R2 - nPan*3*(R2*R2*phi1/2.0 - R2*R2/2.0*math.sin(phi1)) + nPan*2*sectionExt(Lbenne, Eppm, phi1/2.0 + phi2/2.0, R1)
    # data['stabilite']['soulevement']['volumeExt'] = data['stabilite']['soulevement']['sectionExt']*(ASpm - AIpm)
    # data['stabilite']['soulevement']['sousPression'] = max((paramLST['param']['EH'] - float(FF))* data['stabilite']['soulevement']['sectionExt'] * 10.0, 0.0)

    # # Poids radier BA
    # data['stabilite']['soulevement']['surfaceRadier'] = data['stabilite']['soulevement']['sectionExt'] - data['stabilite']['soulevement']['sectionParoi']
    # data['stabilite']['soulevement']['poidsRadier'] = data['stabilite']['soulevement']['surfaceRadier']*(AppRad - float(FF))*24.0

    # # NF P 94-282 Tableau A.3.1
    # data['stabilite']['soulevement']['gammaGstb'] = 0.9 # 0.9 durable, 0.95 transitoire (§13.2 (2) NOTE 2)
    # data['stabilite']['soulevement']['gammaQdst'] = 1.5
    # data['stabilite']['soulevement']['taux'] = data['stabilite']['soulevement']['gammaQdst']*data['stabilite']['soulevement']['sousPression']/data['stabilite']['soulevement']['gammaGstb']/(data['stabilite']['soulevement']['poidsParoi'] + data['stabilite']['soulevement']['poidsRadier'])

    # data['stabilite']['soulevement']['situation'] = 'durable'

    # # print(data['stabilite']['sectionExt'], math.pi*R2*R2)
    # # from Core.importJson import importJson
    # # davidenkoff = importJson("C:/Users/mnnguyen/Documents/Luclak/Geotech/davidenkoff.json")
    # # print(davidenkoff)

    # # from Geotech.davidenkoff import davidenkoff
    # # (phi1, phi2) = davidenkoff(0.5, 5.0)

    # ====================== Vérification de Renard ===================
    # Conformément à l'article §15.3 de la NF P 94-282
    from Geotech.renard import perteCharge, renard
    from Geotech.boulance import boulance

    u = perteCharge({
    	'd': paramLST['param']['TN'] - paramLST['param']['FF'],
    	't': paramLST['param']['FF'] - paramLST['param']['AIpm'],
    	'D': paramLST['param']['FF'] - paramLST['param']['AIpm'] + paroiParam['stabilite']['Dprenard']
    })
        
    # print(paramLST['couches'])
    surcharges = [charge['F'] for charge in paramLST['charges'] if charge['type']=='Caquot']
    if len(surcharges) > 0 :
        surcharge = surcharges[0]
    else:
        surcharge = 0.0
    paramRenard = {}
    paramBoulance = {}
    for approche in ['approche1', 'approche2', 'exacte', 'finie']:
        paramRenard[approche] = renard(paramLST['couches'], {
            'zh': paramLST['param']['FF'],
            'zf': paramLST['param']['AIpm'],
            'zw1': paramLST['param']['EC'],
            'zw2': paramLST['param']['FF'] - 1.0,
            'i1': 1.0 - u[approche],
            'i2': u[approche],
            'u': u[approche],
            'gammaE': 1.0,
            'surcharge': surcharge,
        })
        paramBoulance[approche] = boulance(paramLST['couches'], {
            'zh': paramLST['param']['FF'],
            'zf': paramLST['param']['AIpm'],
            'zw1': paramLST['param']['EC'],
            'zw2': paramLST['param']['FF'] - 1.0,
            'i1': 1.0 - u[approche],
            'i2': u[approche],
            'u': u[approche],
            'gammaE': 1.0,
            'surcharge': surcharge,
        })
        
    from Geotech.davidenkoff import davidenkoff
    d1 = paramLST['param']['TN'] - paramLST['param']['AIpm']
    d2 = paramLST['param']['FF'] - paramLST['param']['AIpm']
    T1 = d1 + paramCoupe['stabilite']['Dprenard']
    T2 = d2 + paramCoupe['stabilite']['Dprenard']
    b = paramCoupe['stabilite']['debit']['B']/2
        

    # phi1 = davidenkoff(T2b)
    # paramRenard['tauxRenard'] = paramRenard['taux1']
    # print("tauxRenard: ", paramRenard['tauxRenard'])
        
    # =============== Rigidité cylindrique =================
    resultats = dict()
    # data['phases'] = dict()
    data['recap'] = dict()
    # print(data['phases'][0]['table'])
        
    # print("Unité: ", data['param']['unite'])
    unite = 1.0 # kN (par défaut)
    if paramLST['param']['unite'] == "t":
        unite = 0.1
        
    # print(paroiParam['FOND'], paroiParam['CARA'], paroiParam['ACC'])
        
    from Core.Dict.getList import txt2List


    for etat in etats.keys():
        data['recap'][etat] = {
            'contrainteBetonMax': 0.0,
            'buteeMax': 0.0,
            'deplacementMax': 0.0,
        }

    data['resultats'] = resultats

    # =============== PANNEAUTAGE =================
    panneauList = []
    from Geometre.core import angleRotation
    from Geometre.point import point
    from Paroi.Panneau.panneau import panneau
    for i in range(paroiParam['nLP']):
        p = (i+0.5)*phi3
        panneauList.append(panneau({
            'id': i + 1,
            'label': str(i+1),
            'x': (R1-Eppm/2.0)*math.cos(p),
            'y': (R1-Eppm/2.0)*math.sin(p),
            'epaisseur': Eppm,
            'length': Lbenne,
            'ASpm': ASpm,
            'AIpm': AIpm,
            'rotZ': p*180.0/math.pi + 90.0,
        }))
        # print(panneauList[-1].rotZ)
        panneauList[-1].getStartEnd()

    for i in range(nPan):
        
        phip = []
        # Angle principale
        # phip.append(i*(2.0*math.pi - startPhi)/nPan - phi1/2 - phi2/2 + startPhi)
        # phip.append(i*(2.0*math.pi - startPhi)/nPan + startPhi)
        # phip.append(i*(2.0*math.pi - startPhi)/nPan + phi1/2 + phi2/2 + startPhi)

        phip.append(i*(2.0*math.pi - startPhi)/nPan + startPhi + phi1/2.0)
        phip.append(i*(2.0*math.pi - startPhi)/nPan + startPhi + phi1 + phi2/2.0)
        phip.append(i*(2.0*math.pi - startPhi)/nPan + startPhi + phi1 + phi2 + phi1/2.0)

        for j, p in enumerate(phip):
            panneauList.append(panneau({
                'id': paroiParam['nLP'] + 3*i + j + 1,
                'label': str(paroiParam['nLP'] + i + 1),
                'x': (R1-Eppm/2.0)*math.cos(p),
                'y': (R1-Eppm/2.0)*math.sin(p),
                'epaisseur': Eppm,
                'length': Lbenne,
                'ASpm': ASpm,
                'AIpm': AIpm,
                'rotZ': p*180.0/math.pi + 90.0,
            }))
            # print(panneauList[-1].rotZ)
            panneauList[-1].getStartEnd()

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
            'coupe': coupeName,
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

    output = {
		**paramLST,
		**coupeDict,
		# **paramRenard,
		**etats
	}
        
    output['errors'] = errors
    output['avertissments'] = []

    from Paroi.dxfPM import dxfPM
    filedxf = paroiParam['folder'] + '/' + paroiName + '_pan.dxf'
    # print(data['panneaux'])
    dxfPM(data, filedxf, paramCoupe)
        
    # return data
    volume = data['stabilite']['soulevement']['sectionParoi']*(paramLST['param']['plateforme'] - paramLST['param']['AIpm'])

    print("volume", volume)
    # coupeDict = {
    # 	'nom': coupeName,
    # 	'type': "PMC",
    # 	'LongueurTotale(m)': nPan*(Lbenne + 2*LMmoy),
    # 	'surcharge': surcharge,
    #     "diametre": paramLST['param']['diametre'],
    # 	'epaisseur': paramLST['param']['Eppm'],
    # 	'TN': paramLST['param']['TN'],
    # 	'ASpm': paramLST['param']['ASpm'],
    # 	'AIpm': paramLST['param']['AIpm'],
    # 	'FF': paramLST['param']['FF'],
    #     'Volume(m3)': math.ceil(volume),
    #     'Ratio(kg/m3)': math.ceil(paramCoupe['ratio']),
    #     'Acier(t)': math.ceil(volume*paramCoupe['ratio']/1000.0),
    #     'Soulevement': round(data['stabilite']['soulevement']['taux']*100.0)/100.0,
    #     'u': str(round(u['approche1']*100.0)/100.0)+'-'+str(round(u['approche2']*100.0)/100.0)+'-'+str(round(u['exacte']*100.0)/100.0)+'-'+str(round(u['finie']*100.0)/100.0),
    #     'Renard': str(round(paramRenard['approche1']['taux1']*100.0)/100.0)+'-'+str(round(paramRenard['approche2']['taux1']*100.0)/100.0)+'-'+str(round(paramRenard['exacte']['taux1']*100.0)/100.0)+'-'+str(round(paramRenard['finie']['taux1']*100.0)/100.0),
    #     'Boulance': str(round(paramBoulance['approche1']['taux']*100.0)/100.0)+'-'+str(round(paramBoulance['approche2']['taux']*100.0)/100.0)+'-'+str(round(paramBoulance['exacte']['taux']*100.0)/100.0)+'-'+str(round(paramBoulance['finie']['taux']*100.0)/100.0)
    # }
    # # print(coupeDict)
    # # return {
    # # 	**paramLST,
    # # 	**coupeDict,
    # # 	**paramRenard,
    # # 	**etats
    # # }

    coupeDict =  {
    	'GENERAL': {
    		'nom': coupeName,
    		# 'Lcoupe(m)': round(Ltotal),
    		# 'Surcharge(t/m2)': surcharge[0],
            'Surcharge(t/m2)': surcharge,
    		'Epaisseur(m)': paramLST['param']['Eppm'],
    		'Plateforme': paramLST['param']['plateforme'],
    		'TN': paramLST['param']['TN'],
    		'ASpm': paramLST['param']['ASpm'],
    		'AIpm': paramLST['param']['AIpm'],
    		'AIpmH': paramLST['param']['AIpmH'],
    		'FF': paramLST['param']['FF'],
    		'EB': paramLST['param']['EB'],
    		'EC': paramLST['param']['EC'],
    		'EH': paramLST['param']['EH'],
    		'EE': paramLST['param']['EE'],
    		'Hparoi(m)': round((paramLST['param']['ASpm'] - paramLST['param']['AIpmH'])*100.0)/100.0,
    		'Profondeur de fouille (m)': round((paramLST['param']['plateforme'] - paramLST['param']['FF'])*100.0)/100.0,
    		# 'nPanneaux': len(paroi0.panneauList),
    		# 'LpanMax(m)': max([pan.length for pan in paroi0.panneauList]),
    		# 'VpanMax(m3)': round(max([pan.length for pan in paroi0.panneauList])*paramLST['param']['Eppm']*(paramLST['param']['plateforme'] - min(paramLST['param']['AIpm'], paramLST['param']['AIpmH']))*10.0)/10.0,
    		# 'LpanTotal(m)': round(sum([pan.length for pan in paroi0.panneauList])*10.0)/10.0,
            
    		# 'Surface(m2)': surface,
    		# 'Volume(m3)': forage,
    		# 'VolumeBeton(m3)': Vbeton,
    		'Ratio(kg/m3)': paroiParam['ratio'],
    		# 'Acier(t)': acier,
            'LpanTotal(m)': nPan*(Lbenne + 2*LMmoy),
            'Surface(m2)': math.ceil(volume/paramLST['param']['Eppm']),
    		'Volume(m3)': math.ceil(volume),
    		'VolumeBeton(m3)': math.ceil(volume*(paramLST['param']['ASpm'] - paramLST['param']['AIpm'])/(paramLST['param']['plateforme'] - paramLST['param']['AIpm'])),
    		# 'x': sum([pan.length*pan.x for pan in paroi0.panneauList])/Ltotal,
    		# 'y': sum([pan.length*pan.y for pan in paroi0.panneauList])/Ltotal,
            'Volume(m3)': math.ceil(volume),
            'Ratio(kg/m3)': math.ceil(paramCoupe['ratio']),
            'Acier(t)': math.ceil(volume*paramCoupe['ratio']/1000.0),
    	},
    	'GRADIENT HYDRAULIQUE': {
    		'u_infinie': round(u['exacte']*1000.0)/1000.0,
    		'u_finie(*)': round(u['finie']*1000.0)/1000.0,
    	}	
    }

    # forage = math.ceil(sum([pan.length*(paramLST['param']['plateforme'] - float(paramLST['param']['AIpm']))*paramLST['param']['Eppm'] for pan in paroi0.panneauList]))
    # acier = math.ceil(sum([pan.length*(paramLST['param']['ASpm'] - float(paramLST['param']['AIpm']))*paramLST['param']['Eppm']*paroiParam['ratio'] for pan in paroi0.panneauList])/1000.0)

    if paramCoupe['Renard']:
    	coupeDict['RENARD'] = {
    		'i1': round((1 - u['exacte'])*1000.0)/1000.0,
    		'i2': round(u['exacte']*1000.0)/1000.0,
    		'EC': paramLST['param']['EC'],
    		'qdst_surcharge': round(paramRenard['qdst']['surcharge']*100.0)/100.0,
    		'qdst_eau': round(paramRenard['qdst']['eau']*100.0)/100.0,
    		'qdst_sol': round(paramRenard['qdst']['sol']*100.0)/100.0,
    		'qdst_total': round(paramRenard['qdst']['total']*100.0)/100.0,
    		'sv2k': round(paramRenard['sv2k']*100.0)/100.0,
    		'phi': paramRenard['coucheBas']['phi'],
    		'C': paramRenard['coucheBas']['C'],
    		'Nq': round(paramRenard['Nq']*100.0)/100.0,
    		'NqC': round(paramRenard['NqC']*100.0)/100.0,
    		'qstb1': round(paramRenard['qstb1']*10.0)/10.0,
    		'taux': round(paramRenard['taux1']*1000.0)/1000.0,
    	}

    if paramCoupe['Boulance']:
    	coupeDict['BOULANCE'] = {
    		'u': round(u['exacte']*1000.0)/1000.0,
    		'zw1': round(paramBoulance['zw1']*100.0)/100.0,
    		'zw2': round(paramBoulance['zw2']*100.0)/100.0,
    		'qdst': round(paramBoulance['qdst']*100.0)/100.0,
    		'sv2k': round(paramBoulance['sv2k']*100.0)/100.0,
    		'taux': round(paramBoulance['taux']*1000.0)/1000.0,
    	}

    # if "debit" in paroiParam['stabilite'].keys():
    # 	coupeDict['DEBIT'] = paramDavidenkoff
        
    # coupeDict['CAPACITE PORTANTE'] = {
    # 	'typeFondation': "FB",
    # 	'Ce': newPieu.Ce,
    # 	'sup': newPieu.sup,
    # 	'niveauTranchantNul': niveauTranchantNul,
    # 	'supEff': round(newPieu.supEff*100.0)/100.0,
    # 	'sondages': '|'.join(paroiParam['coucheList']),
    # 	'capaPieu(t/m)CARA': round(newPieu.val['CARA']['COMP']/10.0*10.0)/10.0,
    # 	'capaPieu(t/m)FOND': round(newPieu.val['FOND']['COMP']/10.0*10.0)/10.0,
    # }

    # if len(tirants) > 0:
    # 	# print(nTirants)
    # 	coupeDict['TIRANTS'] = {
    # 		'nTirants': '/'.join([str(n) for n in nTirants]),
    # 		'typeTirant': typeTirant,
    # 		'espTirant(m)': espTirant,
    # 		'nLitsTirant': len(tirants),
    # 		'niveauxTirants': niveauxTirants,
    # 		'Ll-Ls': LlLs,
    # 		'nivSupTirants': nivSupTirants,
    # 		'nivInfTirants': nivInfTirants,
    # 		'phi-nToront': ntorontPhi,
    # 		'precontrainteTirants(t)': precontrainteTirants,
    # 		'LscellementTotal(m)': LscellementTotal,
    # 		'LtirantTotal(m)': LtirantTotal,
    # 		'effortTirants': effortTirants,
    # 		'capaTirantsProv': capaTirantsProv,
    # 		'capaTirantsDef': capaTirantsDef,
    # 		'sondages': '|'.join(paroiParam['coucheList']),
    # 		'capaTirantsSols': capaTirantsSols,
    # 	}

    	# coupeDict['VERIFICATION LIERNE'] = {
    	# 	'lierneProfils': ','.join(['2x' + l for l in lierneProfils]),
    	# 	'sAcier': ','.join(["{:.2f}".format(l) for l in sAcierLiernes]),
    	# 	'derversement': ','.join(["{:.2f}".format(l) for l in deversLiernes]),
    	# 	# 'nuance': 'S' + str(getNuance(max(sAcierLiernes)*max(deversLiernes))),
    	# 	'nuance': 'S' + str(paramCoupe['lierne']),
    	# 	'Ltotal': round(LtotalLiernes*100.0)/100.0,
    	# 	'poidsTotal(t)': round(poidsLiernes*100.0)/100.0
    	# }
    
    
        
    # print(data['butons'])
    output['panneautage'] = data
    output['type'] = "PMP"
    output['nPhases'] = len(phases)
    output['recap'] = coupeDict
    if paramCoupe['Renard']:
    	output['renard'] = paramRenard['couches']
    if paramCoupe['Boulance']:
    	output['boulance'] = paramBoulance['couches']
    # output['graph'] = paroiParam['graph']
    from importJson import importJson
    output['graphStyle'] = importJson(paramCoupe['graphStyle'])
    output['etats'] = etats
    output['phases'] = phases
    output['model'] = paramLST
        
    output['materiaux'] = projetParam['materiaux']
    from BA.Materiaux.beton import setClasseResistance
    output['materiaux']['beton']['classeResistance'] = setClasseResistance(projetParam['materiaux']['beton']['fck'])
    output['phasage'] = phasage
    # output['phasageText'] = phasageText
    # output['portance'] = [newPieu]
        
    # for appui in paramLST['appuis']:
    # 	if appui['type'] == 'dalle':
    # 		appui['Kc'] = 2.0*appui['K']

    # # output['appuis'] = paramLST['appuis']		
    # output['dalles'] = [appui for appui in paramLST['appuis'] if appui['type']=='dalle']
    # output['butons'] = [appui for appui in paramLST['appuis'] if appui['type']=='buton']
    # # print(output['butons'])
    # output['tirants'] = tirants
    output['tirants'] = []
    # output['appuisText'] = ""
    # if len(output['tirants']) > 0: 
    # 	output['appuisText'] = str(len(output['tirants'])) + " lits de tirants"
    # if len(output['butons']) > 0:
    # 	if len(output['tirants']) > 0:
    # 		output['appuisText'] = " et "
    # 	output['appuisText'] = str(len(output['tirants'])) + " lits de butons métalliques provisoires"

    # appuisNiveaux = [appui['niveau'] for appui in paramLST['appuis'] if (appui['type']=='buton') | (appui['type']=='tirant')]
    # output['appuisNiveaux'] = ', '.join([str(n) for n in appuisNiveaux])

    # output['recapTxt'] = ""
    # output['recapTxt'] += "Déplacement maximal en tête de la paroi: " + str(etats['FOND']['dTeteMax']) + "mm \\\\ \n"
    # output['recapTxt'] += "Déplacement maximal au ventre de la paroi: " + str(etats['FOND']['dMax']) + "mm \\\\ \n"
    # output['recapTxt'] += "Butée de sols en phase provisoire: " + str(etats['FOND']['buteeSol2']) + "\\\\ \n"

    # output['conclusion'] = {}
    # if "CARA" in etats:
    # 	if 'dTeteMax' in etats['CARA']:
    # 		output['recapTxt'] += "Déplacement maximal en tête de la paroi en phase de service: " + str(etats['CARA']['dTeteMax']) + "mm \\\\ \n"
    # 		output['recapTxt'] += "Déplacement maximal au ventre de la paroi: " + str(etats['CARA']['dMax']) + "mm  \\\\ \n"
    # 		output['recapTxt'] += "Butée de sols en phase de service: " + str(etats['CARA']['buteeSol2']) + "\\\\ \n"

    # 		output['conclusion']['dTeteMaxCARA'] = round(etats['CARA']['dTeteMax']*10.0)/10.0
    # 		output['conclusion']['dMaxCARA'] = round(etats['CARA']['dMax']*10.0)/10.0
    # 		output['conclusion']['buteeCARA'] = etats['CARA']['buteeSol2']
        
        
    # output['conclusion']['dTeteMaxFOND'] = round(etats['FOND']['dTeteMax']*10.0)/10.0
    # output['conclusion']['dMaxFOND'] = round(etats['FOND']['dMax']*10.0)/10.0
    # output['conclusion']['buteeFOND'] = etats['FOND']['buteeSol2']

    # print(etats)
        
    return output