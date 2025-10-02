# -*- coding: utf-8 -*-

from Parser.Coupe.coupe import coupe

class coupeRIDO(coupe):
    def __init__(self, values = None):

        super(coupeRIDO, self).__init__(values)

        from Core.getVal import getVal

        self.disposition = []
        self.dispList = []

        self.action = ""
        # self.materiaux = None
        self.codesParam = []
        self.section = None
        self.coefPhase = None
        
        # Paramètres
        # self.param = None
        self.valid = False
        self.couches = []
        self.appuis = []       # Lits de butons et des dalles
        self.phases = []
        self.unite = ""

        # Les données
        self.Eppm = 0.0
        self.TN = 0.0
        self.PreTerr = 0.0
        self.FF = 0.0
        self.EC = 0.0
        self.EB = 0.0
        self.EH = 0.0
        self.EE = 0.0
        self.ASpm = 0.0
        self.AIpm = 0.0
        self.Portee = 0.0
        self.Epvoile = 0.0
        self.LgBut = 0.0
        self.Eba = 0.0
        self.Ebc = 0.0
        self.Ebl = 0.0

        # self.dispoParoi = dispoParoi()
        # Get values
        getVal(self, values)

        if self.filename != "":
            self.getParam()
            self.getEtatList()
    
    def getParam(self):
        from Parser.Rido.donneesRido import donneesRido
        # from Core.filename import path_leaf
        # coupeName = path_leaf(self.name)
        # print "================== " + self.name.upper() + " =================="
        # print "Prendre en charge le fichier listing " + self.filename
        donneesRido(self, self.filename, self.codesParam)
        for row in self.param.phases[0].table:
            if len(self.niveau) == 0:
                self.niveau.append(row.niveau)
            elif row.niveau != self.niveau[len(self.niveau)-1]:
                self.niveau.append(row.niveau)
            # txt = ""
            # for j in xrange(len(self.param.phases)):
            #     self.niveau.append(self.param.phases[0].table[i].niveau)
            #     txt += str(self.param.phases[j].table[i].niveau) + "|"
        # print self.niveau
        

    def getEtatList(self):
        # from Core.Display.displayColumn import displayColumn
        from Core.Dict.getList import getList
        from Parser.Coupe.etat import etat
        # * =============================================================================
        # TODO: Enveloppe des moments des états
        
        # self.param.displayPhase(0)
        # for phase in self.param.phases:
        #     print(phase.id)
        #     for row in phase.table:
        #         print(row.niveau, row.deplacement, row.rotation, row.M, row.V, row.N, row.chargeRepartie, row.sol1.etat, row.sol1.pression, row.sol1.surcharge, row.sol1.kh, row.sol2.etat, row.sol2.pression, row.sol2.surcharge, row.sol2.kh)
        # print phase.table

        for etat0 in self.etatsLimite:
            newEtat = etat()
            newEtat.name = etat0['name']
            newEtat.deplacement = dict()
            newEtat.deplacement['tete'] = dict()
            newEtat.deplacement['max'] = 0.0
            newEtat.deplacement['min'] = 0.0
            newEtat.deplacement['tete']['max'] = 0.0
            newEtat.deplacement['tete']['min'] = 0.0
            newEtat.buteeSol1max = 0.0
            newEtat.buteeSol2max = 0.0

            phases = getList([etat0['phases']])

            # print(newEtat.name)
            # displayColumn([self.niveau])
            # print phase.table
            niveau1 = 1
            for niveau in self.niveau:
                # Check if the niveau exist:
                niveauExistList = []
                for j, phase in enumerate(self.param.phases):
                    # if ((j+1) >= etat0['start']) & ((j+1) <= etat0['end']):
                    if (j+1) in phases:
                        niveauExist0 = False
                        for row in phase.table:
                            if abs(row.niveau-niveau) < 0.01:
                                niveauExist0 = True
                        niveauExistList.append(niveauExist0)
                
                niveauExist = True
                for nivE in niveauExistList:
                    if not nivE:
                        niveauExist = False
                
                if niveauExist:
                    # Valeurs extrêmes:
                    
                    Mmax = 0.0
                    Mmin = 0.0
                    Vmax = 0.0
                    niveauExist = False
                    for j, phase in enumerate(self.param.phases):
                        # if ((j+1) >= etat0['start']) & ((j+1) <= etat0['end']):
                        if (j+1) in phases:
                            # print("Phase ", phase.id)
                            for row in phase.table:
                                if abs(row.niveau-niveau) < 0.01:
                                    # print(newEtat.deplacement)
                                    # print(row.niveau, row.deplacement, row.rotation, row.M, row.V, row.N, row.chargeRepartie, row.sol1.etat, row.sol1.pression, row.sol1.surcharge, row.sol1.kh, row.sol2.etat, row.sol2.pression, row.sol2.surcharge, row.sol2.kh)
                                    Mmax = max(Mmax, etat0['coef']*row.M)
                                    Mmin = min(Mmin, etat0['coef']*row.M)
                                    Vmax = max(max(Vmax, etat0['coef']*row.V), -etat0['coef']*row.V)
                                    newEtat.deplacement['max'] = max(newEtat.deplacement['max'], row.deplacement)
                                    newEtat.deplacement['min'] = min(newEtat.deplacement['min'], row.deplacement)
                                    if niveau1 == 1:
                                        newEtat.deplacement['tete']['max'] = max(newEtat.deplacement['tete']['max'], row.deplacement)
                                        newEtat.deplacement['tete']['min'] = min(newEtat.deplacement['tete']['min'], row.deplacement)
                            
                            newEtat.buteeSol1max = max(newEtat.buteeSol1max, phase.buteeSol1)
                            newEtat.buteeSol2max = max(newEtat.buteeSol2max, phase.buteeSol2)

                    newEtat.niveau.append(niveau)
                    # newEtat.deplacement.append(deplacement)
                    newEtat.Mmax.append(Mmax)
                    newEtat.Mmin.append(Mmin)
                    newEtat.Vmax.append(Vmax)
                    niveau1 += 1
            self.etatList.append(newEtat)
            # print(newEtat.deplacement)
            # print(self.niveau)
            # from Core.display import displayColumn
            # displayColumn([newEtat.niveau, newEtat.deplacement, newEtat.Mmax, newEtat.Mmin, newEtat.Vmax])

        # * =============================================================================
        # TODO: Décaler le diagramme de moments
        from BA.Diagramme.arret import decalerMaxMmin   
        # print("Décaler les moments...").decode('utf-8') 
        for etat0 in self.etatList:
            decalerMaxMmin(etat0, 0.8*self.param.Eppm)