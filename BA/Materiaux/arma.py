# -*- coding: utf-8 -*-

from Core.getVal import getVal

class arma:
    def __init__(self, values = None):
        
        self.fyk = 500.0
        self.Ea = 200.0
        self.ea = 0.0
        self.palier = ""
        self.classe = "B"
        self.setClasse()

        self.eud = 0.9*self.euk

        # 12.2.1 (8) NF P 94-262
        self.ys = {
            'ACC': 1.0,
            'FOND': 1.15,
            'QP': 5.0/3.0,      # saELS = 300 MPa
            'FREQ': 5.0/3.0,    # saELS = 300 MPa
            'CARA': 5.0/3.0,    # saELS = 300 MPa
        }
        self.fyd = {
            'ACC': 500.0/self.ys['ACC'],
            'FOND': 500.0/self.ys['FOND'],
            'QP': 500.0/self.ys['QP'],      # saELS = 300 MPa
            'FREQ': 500.0/self.ys['FREQ'],  # saELS = 300 MPa
            'CARA': 500.0/self.ys['CARA'],  # saELS = 300 MPa
        }

        from Core.importJson import importJson
        import os, inspect
        currentdir = os.path.dirname(os.path.abspath(inspect.getfile(inspect.currentframe())))
        self.limite = importJson(currentdir + "//limiteArma.json")

        # Get values
        if values != None:
            getVal(self, values)

    def getFyd(self):
        for key in self.ys.keys():
            self.fyd[key] = self.fyk/self.ys[key]

    def setClasse(self):
        # NF EN 1992-1-1 - Tableau C.1
        try:
            kValue = {'A': 1.05, 'B': 1.08, 'C': 1.15}
            self.k = kValue[self.classe]
            eukValue = {'A': 25.0, 'B': 50.0, 'C': 75.0}
            self.euk = eukValue[self.classe]
        except KeyError:
            txt = "Il n'y pas de classe: " + self.classe
            print(txt.decode('utf-8'))