# -*- coding: utf-8 -*-


class section(object):
    def __init__(self, values = None):
        from Geometre.point import point
        from Charges.charge import charge

        from BA.Section.dispoSection import dispoSection
        from BA.Section.deformation import deformation

        self.name = ""

        self.dispo = dispoSection()
        self.fa = []
        self.materiaux = None
        self.CDGbeton = point()
        self.CDGsolli = point()
        self.charge = None
        self.fileDXF = ""
        self.edges = []

        # Largeur d'influence de la coupe, 
        # les sollicitations seront multipliés avec ce coefficient
        self.influence = 1.0    

        self.maille = None
        self.fissure = 0.0

        # Sollicitations recalculées avec déformations
        self.resultante = charge()
        self.deformation = deformation()

        self.errExit = False
        self.boucle = 100   # Nombre de boucle pour calculer

        self.limite = {
        'Min' : {
            'influence' : 0.0,       
        },
        'Legend' : {
            'influence' : "Largeur d'influence de la section",
        }}

        # Get values
        from Core.getVal import getVal
        getVal(self, values)
        # self.donnes = values
    
    def getRecouvrement(self, table):
        # recouvrement = [[12.0,	14.0,	16.0,	20.0,	25.0,	32.0,	40.0], 
		# 			[34.0,	34.0,	34.0,	34.0,	34.0,	39.0,	46.0]]
        for bar in self.dispo.barList:
            bar.getRecouvrement(table)

    
    def rassemblerSections(self, sectionsList):
        for section in sectionsList:
            self.dispo.barList.extend(section.dispo.barList)
            self.dispo.Xb.extend(section.dispo.Xb)
            self.dispo.Yb.extend(section.dispo.Yb)
            self.dispo.sbi.extend(section.dispo.sbi)
            if len(self.edges) == 0:
                self.edges = section.edges
            else:
                self.edges[0].extend(section.edges[0])
                self.edges[1].extend(section.edges[1])

    def setSectionBar(self, listBar):
        for bars in listBar:
            for i in range(bars['start']-1,bars['end']):
                self.dispo.barList[i].section = bars['section']/1000000