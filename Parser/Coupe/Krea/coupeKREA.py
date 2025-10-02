# -*- coding: utf-8 -*-

from Parser.Coupe.coupe import coupe

class appui():
    def __init__(self, values = None):
        from Core.getVal import getVal

        self.id = 0
        self.type = ""  # "but" ou "tir"
        self.niveau = 0.0
        self.influence = 0.0
        self.inclinaison = 0.0
        self.precontrainte = 0.0
        self.raideur = 0.0
        self.charge = [] # {'phase': 1, 'val': }

        # Get values
        getVal(self, values)

class coupeKREA(coupe):
    def __init__(self, values = None):
        
        from Core.getVal import getVal

        super(coupeKREA, self).__init__(values)

        self.param = None
        self.output = None
        self.synthese = ""
        self.appuiList = None
        self.Eppm = 0.42

        # Get values
        getVal(self, values)

        if self.filename != "":
            self.getParam()
        
        if self.folder != "":
            self.getOutput()

        if self.synthese != "":
            self.getSynthese()

    def getSynthese(self):
        from Parser.Coupe.Krea.kreaSYN import kreaSYN
        self.synthese = kreaSYN(self.synthese)

    def getParam(self):
        from Parser.Coupe.Krea.kreaK4P import kreaK4P
        self.param = kreaK4P(self.filename)
        
        # print(self.param)
    
    def getOutput(self):
        from Parser.Coupe.Krea.kreaResultats import kreaResultats
        self.output = kreaResultats(self.folder)

    def getEtatList(self):
        # from Core.Display.displayColumn import displayColumn
        from Core.Dict.getList import getList
        from Parser.Coupe.etat import etat
        # * =============================================================================
        # TODO: Enveloppe des moments des états
        phase = self.output['ELS_Wall'][self.output['ELS_Wall']['iPhase'] == 1]
        

        for etatName, etat0 in self.etatsLimite.items():
            newEtat = etat()
            newEtat.name = etatName
            newEtat.deplacement = dict()
            newEtat.deplacement['tete'] = dict()
            newEtat.deplacement['max'] = 0.0
            newEtat.deplacement['min'] = 0.0
            newEtat.deplacement['tete']['max'] = 0.0
            newEtat.deplacement['tete']['min'] = 0.0
            newEtat.buteeSol1max = 0.0
            newEtat.buteeSol2max = 0.0

            newEtat.niveau = [0.0 for k in range(len(phase))]
            newEtat.Mmax = [0.0 for k in range(len(phase))]
            newEtat.Mmin = [0.0 for k in range(len(phase))]
            newEtat.Vmax = [0.0 for k in range(len(phase))]

            phases = getList([etat0['phases']])

            
            if etatName in ['QP', 'CARA']:
                etatKREA = "ELS_Wall"
            else:
                etatKREA = "ELU_MISS_Wall"

            for k in range(len(self.output[etatKREA])):
                iPhase = int(self.output[etatKREA].iloc[k]['iPhase'])
                i = int(self.output[etatKREA].iloc[k]['i'])    # Tronçon
                j = int(self.output[etatKREA].iloc[k]['j'])    # Bout
                niveau = float(self.output[etatKREA].iloc[k]['Z'])    # Bout

                if etatKREA == "ELS_Wall":
                    M = float(self.output[etatKREA].iloc[k]['M'])
                elif etatKREA == "ELU_MISS_Wall":
                    M = float(self.output[etatKREA].iloc[k]['Md'])

                ind = 2*(i-1)+j-1
                
                Mmax = 0.0
                Mmin = 0.0
                Vmax = 0.0

                if iPhase in phases:
                    newEtat.niveau[ind] = float(self.output[etatKREA].iloc[k]['Z'])
                    newEtat.Mmax[ind] = max(newEtat.Mmax[ind], M)
                    newEtat.Mmin[ind] = min(newEtat.Mmin[ind], M)
                    if etatKREA == "ELS_Wall":
                        newEtat.Vmax[ind] = max(newEtat.Vmax[ind], abs(float(self.output[etatKREA].iloc[k]['V'])))
                    elif etatKREA == "ELU_MISS_Wall":
                        newEtat.Vmax[ind] = max(newEtat.Vmax[ind], abs(float(self.output[etatKREA].iloc[k]['Vd'])))

                    newEtat.buteeSol1max = 0.0
                    newEtat.buteeSol2max = 0.0

                # niveau1 += 1
            self.etatList[etatName] = newEtat
            # print(newEtat.deplacement)
            # print(self.niveau)
            # from Core.display import displayColumn
            # displayColumn([newEtat.niveau, newEtat.deplacement, newEtat.Mmax, newEtat.Mmin, newEtat.Vmax])

        # * =============================================================================
        # TODO: Décaler le diagramme de moments
        from BA.Diagramme.arret import decalerMaxMmin   
        # print("Décaler les moments...").decode('utf-8') 
        for etatName, etat0 in self.etatList.items():
            decalerMaxMmin(etat0, 0.8*self.Eppm)