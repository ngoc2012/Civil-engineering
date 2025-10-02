# -*- coding: utf-8 -*-

# ===========================================================================
class param():
    def __init__(self, values = None):
        self.folder = ""
        self.filename = ""
        self.name = ""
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

        from Core.getVal import getVal
        # Get values
        getVal(self, values)
    
    def displayPhase(self, i):
        print("==========================================================================================")
        print("Phase : " + str(self.phases[i].id))
        for row in self.phases[i].table:
            print(row.niveau, row.deplacement, row.rotation, row.M, row.V, row.N, row.chargeRepartie, row.sol1.etat, row.sol1.pression, row.sol1.surcharge, row.sol1.kh, row.sol2.etat, row.sol2.pression, row.sol2.surcharge, row.sol2.kh)
        for appui in self.phases[i].appuis:
            print(appui.id, appui.charge)
        print("Butées et sommes des charges :")
        print(self.phases[i].buteeSol1, self.phases[i].buteeSol2, self.phases[i].sommeChargeSol1, self.phases[i].sommeChargeSol2)
        print("=======================================================================================")
        # for couche in d.couches:
        #     print(couche.sup,couche.inf,couche.PVh,couche.PVd,couche.Ka,couche.K0,couche.Kp,couche.C ,couche.phi,couche.Da,couche.Dp,couche.Re,)

        # print("=======================================================================================")
        # for appui in d.appuis:
        #     print(appui.id, appui.type, appui.niveau, appui.influence, appui.inclinaison, appui.precontrainte, appui.raideur)