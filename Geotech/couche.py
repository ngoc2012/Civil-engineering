# -*- coding: utf8 -*-


# Type de sols:
    # 1: 'argile-limons',
    # 2: 'sable-grave',
    # 3: 'craie',
    # 4: 'marnes-et-calcaire-marneux',
    # 5: 'roche-alteree-et-fragmentee',

class couche():
    def __init__(self, values = None):
        from Core.getVal import getVal
        # * ==================================================================================
        # TODO: Parametres générales
        self.nom = ""
        self.pl = 0.0           # Pression limite nette (MPa)
        self.pf = 0.0           # Pression frontale limite (MPa)
        self.Em = 0.0           # Module pressiométrique (MPa)
        self.alpha = 0.0
        self.sup = 0.0
        self.inf = 0.0
        self.typeSol = ""
        self.coherent = False
        self.craie = False
        self.ancrage = False    # Ancrage obligatoire dans une couche max(3*phi, 1.5m)
        self.gamma = 0.0        # (kN/m3)
        self.gammaS = 0.0        # (kN/m3)
        self.phi = 0.0
        self.c = 0.0
        self.gammaRd1= {'COMP': 1.0, 'TRAC': 1.0}

        # * ==================================================================================
        # TODO: Parametres DTU
        self.typeDTU = 1
        self.catDTU = 1

        # * ==================================================================================
        # TODO: Parametres tirant
        self.typeTA95 = None    # Argiles...
        self.qsTA95 = None    # Argiles...

        # * ==================================================================================
        # TODO: Parametres à calculer (en fonction de type de pieu)
        self.fsol = 0.0
        self.qs = 0.0           # Frottement (kPa)
        self.qsCoef = 1.0
        self.kpMax = 1.0
        self.alphaPieuSol = 1.0
        self.qsMax = 0.0
        
        # * ================================================
        # TODO: Réaction frontale
        self.palier = dict()    # kN/m
        self.kf = dict()        # kPa
        self.delta = dict()   # m

        self.limite = {
            'Min' : {
                'pl': 0.0,
                'qs': 0.0,      
            },
        }		
        # Get values
        if values != None:
            getVal(self, values)
        # self.donnes = values
        
    # * ==================================================================================
    # TODO: Recalculer les paramètres à partir des données d'entrées (en fonction de type de pieu)
    def getParam(self, pieu):
        import math
        from Core.importJson import importJson

        if pieu.norme == "EC":
            # * ==================================================================================
            # TODO: Frottement axial unitaire limite qs (§ F.5.2 (3))
            courbe = importJson("C:/Users/mnnguyen/Documents/Gcpm/codes/Geotech/" + 'courbe.json')
            a = courbe['a'][self.typeSol]
            b = courbe['b'][self.typeSol]
            c = courbe['c'][self.typeSol]
            self.fsol = round((a*self.pl + b)*(1-math.exp(-c*self.pl))*1000*10.0)/10.0    # (kPa)
            qsMax = importJson("C:/Users/mnnguyen/Documents/Gcpm/codes/Geotech/" + 'qsMax.json')
            alphaPieuSol = importJson("C:/Users/mnnguyen/Documents/Gcpm/codes/Geotech/" + 'alphaPieuSol.json')
            # typePieu = importJson('Pieu/typePieu.json')
            # categorie = typePieu[pieu.typeFondation]['categorie']
            # # Guide de SETRA
            # if categorie in [17, 18]:
            #     from Core.Table.table import rowInter
            #     if qsMax[categorie-1][self.typeSol] == "Q3":
            #         self.qs = rowInter(self.pl, 
            #         [0.2, 0.72, ], 
            #         [0.0, 60.0, ]) # (kPa)
            #         self.qs = max(self.qs, 0.0)
            # else:
            # if self.qsCoef == 0:
            #     print(self.qsCoef, self.qs, self.nom)
            self.alphaPieuSol = alphaPieuSol[pieu.categorie-1][self.typeSol]
            self.qsMax = qsMax[pieu.categorie-1][self.typeSol]
            self.qs = round(self.qsCoef*min(self.qsMax, self.alphaPieuSol*self.fsol)*10.0)/10.0  # (kPa)
            # print("couche.py", self.qsCoef, self.qsMax, self.alphaPieuSol, self.fsol, self.qs)

            # * ==================================================================================
            # TODO: Facteur de portance pressiométrique en tenant en compte des clauses de l'Article A.10 (§ F.4.2 (1))
            kpMax = importJson("C:/Users/mnnguyen/Documents/Gcpm/codes/Geotech/" + 'kpMax.json')
            # classe = typePieu[pieu.typeFondation]['classe']
            if pieu.classe == "1bis":
                self.kpMax = kpMax[8][self.typeSol]
            else:
                self.kpMax = kpMax[pieu.classe-1][self.typeSol]
        
        elif pieu.norme == "DTU":
            from Core.Table.table import rowInter
            courbeDTU = importJson("C:/Users/mnnguyen/Documents/Gcpm/codes/Geotech/" + 'courbeDTU.json')
            courbeName = courbeDTU[pieu.typeFondation][self.typeDTU-1]
            # print(self.nom, self.typeDTU, courbeName)
            qsDTU = importJson("C:/Users/mnnguyen/Documents/Gcpm/codes/Geotech/" + 'qsDTU.json')
            self.qs = rowInter(self.pl, qsDTU[courbeName]['pl'], qsDTU[courbeName]['qs'])

            if pieu.typeFondation in ["FTC"]:
                kpDTU = importJson("C:/Users/mnnguyen/Documents/Gcpm/codes/Geotech/" + 'kpDTU.json')
                # print(courbeName, self.nom, self.pl, self.qs)
                # print(self.catDTU)
                
                self.kpMax = rowInter(100.0, kpDTU[pieu.typeFondation][self.catDTU-1]['HeR'], kpDTU[pieu.typeFondation][self.catDTU-1]['kp'])
                # print(kpDTU[pieu.typeFondation][self.catDTU-1])

    # * ==================================================================================
    # TODO: Calculer la raideur frontale (en fonction de largeur de pieu) (§I.1.3)
    def getKf(self, pieu):
        # * ================================================
        # TODO: Raideur frontale de base
        if pieu.B >= 0.6:
            kf = 12.0*self.Em*1000.0/( 4.0/3.0 * 0.6/pieu.B * pow(2.65*pieu.B/0.6, self.alpha) + self.alpha)   # kPa
        else:
            kf = 12.0*self.Em*1000.0/( 4.0/3.0 * pow(2.65, self.alpha) + self.alpha)                           # kPa
        
        ks = 0.0
        if pieu.horz['Ls'] > 0.1:
            ks = kf     # § I.1.3 (5)
        
        # * ================================================
        # TODO: Les palier de pression
        # TODO: 1er palier
        r1 = self.pf*1000.0*pieu.B          # kN/m
        rs = self.qs*2.0*pieu.horz['Ls']    # kN/m
        r2 = self.pl*1000.0*pieu.B		    # kN/m

        # * ================================================
        # TODO: I.1.4 Lois d'interaction vis-à-vis des sollicitations de longue durée d'application 
        # TODO: 2 paliers - QP
        self.palier['QP'] = []
        self.kf['QP'] = []

        self.kf['QP'].append(0.5*(kf + ks))
        self.palier['QP'].append(2.0*min(r1, rs))

        self.kf['QP'].append(0.5*max(kf, ks))
        self.palier['QP'].append(r1 + rs)
              
        # * ================================================
        # TODO: I.1.3 Lois d'interaction vis-à-vis des sollicitations de courte durée d'application 
        # TODO: 2 palier - CARA, FOND
        self.palier['CARA'] = []
        self.kf['CARA'] = []
        
        self.kf['CARA'].append(kf + ks)
        self.palier['CARA'].append(2.0*min(r1, rs))

        self.kf['CARA'].append(max(kf, ks))
        self.palier['CARA'].append(r1 + rs)

        self.palier['FOND'] = self.palier['CARA']
        self.kf['FOND'] = self.kf['CARA']

        # * ================================================
        # TODO: I.1.3 Lois d'interaction vis-à-vis des sollicitations de courte durée d'application 
        # TODO: 3 paliers - ACC   
        self.palier['ACC'] = []
        self.kf['ACC'] = [] 
        
        # * ================================================
        # TODO: 2 paliers
        if 2.0*min(r2, rs) == r1:
            self.kf['ACC'].append(kf + ks)
            self.palier['ACC'].append(r1)

            self.kf['ACC'].append(0.5*max(kf, ks))
            self.palier['ACC'].append(r2 + rs)
        # * ================================================
        # TODO: 3 paliers
        elif 2.0*min(r2, rs) < r1:
            self.kf['ACC'].append(kf + ks)
            self.palier['ACC'].append(2.0*min(r1, rs))

            self.kf['ACC'].append(max(kf, ks))
            self.palier['ACC'].append(r1)

            self.kf['ACC'].append(0.5*max(kf, ks))
            self.palier['ACC'].append(r2 + rs)
        else:
            self.kf['ACC'].append(kf + ks)
            self.palier['ACC'].append(r1)

            self.kf['ACC'].append(0.5*(kf + ks))
            self.palier['ACC'].append(2.0*min(r1, rs))

            self.kf['ACC'].append(0.5*max(kf, ks))
            self.palier['ACC'].append(r2 + rs)
        
        for etat in ['QP', 'CARA', 'FOND', 'ACC']:
            self.delta[etat] = []
            for p, k in zip(self.palier[etat], self.kf[etat]):
                if k == 0.0:
                    self.delta[etat].append(0.0) 
                else:
                    self.delta[etat].append(p/k) 

# * ======================================================
# TODO: get niveaux inférieurs des couches
def getInfCouche(coucheList):
	for i, couche in enumerate(coucheList):
		if i < (len(coucheList)-1):
			couche.inf = coucheList[i+1].sup
		else:
			couche.inf = -1000.0
