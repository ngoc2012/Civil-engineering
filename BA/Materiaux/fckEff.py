# -*- coding: utf-8 -*-

def getFckEff(param):
    # Calculer la contrainte effective de béton suivant l'article §6.4.1 de la NF P 94-262

    output = dict()
    # Il faut recalculer le value pour chaque élément (longueur différence)
    # et fcd pour chaque niveau (s'il n'est pas armé)
    from Core.importJson import importJson
    folder = "C:/Users/mnnguyen/Documents/Gcpm/codes/"
    k1Cmax = importJson(folder + 'Geotech/k1Cmax.json')
    typePieu = importJson(folder + 'Pieu/typePieu.json')
    Cmax = k1Cmax[typePieu[param['typeFondation']]['classe']-1]['Cmax']
    k1 = k1Cmax[typePieu[param['typeFondation']]['classe']-1]['k1']
        
    # print("self.fck = %.2f, Cmax = %.2f, k1 = %.2f" % (self.fck, Cmax, k1))
        
    k2 = getK2(param['B'], param['L'])
    output['fck'] = min(param['fck'], Cmax)/k1/k2

    # Le coefficient k1 présenté dans le tableau 6.4.1.1 peut être diminué de 0,1, uniquement pour les pieux forés et les
    # barrettes (classe 1), lorsque la nature des terrains traversés garantit la stabilité des parois du forage ou quand le pieu
    # est tubé et bétonné à sec.
    """
    Classe des pieux:
    1: Pieux forés et barettes,
    2: Pieux tarrière creuse avec enregistrement des paramètres,
    3: Pieux vissés moulés,
    4: pieux battus moulés,
    La valeur du coefficient k2 est égale à 1,0 hormis dans les cas décrits ci-dessous :
    	k2 =1,05 pour les pieux forés et les barrettes dont le rapport de la plus petite dimension B à la longueur est
    	inférieur à 1/20 ;
    	k2 =1,3−B/2 pour les pieux forés et les barrettes dont la plus petite dimension B est inférieure à 0,6 m ;
    	k2 =1,35−B/2 pour les pieux forés et les barrettes réunissant les deux conditions ci-dessus.		
    Les valeurs du paramètre Cmax et du coefficient k3 sont en général respectivement égaux à 35 MPa et 1,0. 
    La valeur du coefficient k3 peut être prise égale à 1,2 dans le cas d'un contrôle renforcé de la qualité et de la
    continuité du fût (Tableau 6.4.1.2 ).
    """
    # avec αcc un coefficient dont la valeur est égale à 1,0 sur la hauteur où le pieu est armé 
    # et 0,8 sur la hauteur où le pieu n'est pas armé.
    acc = 1.0
    if not param['arme']:
    	acc = 0.8
    k3 = 1.0
    if param['controleRenforce']:
    	k3 = 1.2
        
    output['contBetonCARAmaxLimite'] = min(0.6*k3*output['fck'], 0.6*param['fck'])
    output['contBetonCARAmoyLimite'] = 0.3*k3*output['fck']

    yc = importJson(folder + 'BA/Materiaux/yc.json')
    # print(k3, output['fck'], self.fck, Cmax)
    # print(yc)
    fcd = acc*min(k3*output['fck'], param['fck'], Cmax)
    output['fcd'] = { 
    	"QP": fcd/yc['QP'], 
    	"FREQ": fcd/yc['QP'], 
    	"CARA": fcd/yc['CARA'], 
    	"FOND": fcd/yc['FOND'], 
    	"ACC": fcd/yc['ACC']
    }

    # print(self.fcd)
    output['k1'] = k1
    output['k2'] = k2
    output['k3'] = k3

    return output

def getK2(B, L):
	# print('getK2', B, self.plateforme, self.inf)
	k2 = 1.0	#	voir 6.4.1.6 de NF P 94-262
	if (20*B < L) & (B < 0.6):
		k2 = 1.35 - B/2.0
	elif (20*B < L):
		k2 = 1.05
	elif B < 0.6:
		k2 = 1.3 - B/2.0
	return k2
