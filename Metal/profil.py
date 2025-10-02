# -*- coding: utf-8 -*-

from Core.getVal import getVal

class profil(object):
    def __init__(self, values=None):
        self.fy = 235   # 
        self.classe = 1 # 
        self.section = 0.0  # cm²
        self.Ix = 0.0       # cm4
        self.nom = ""
        getVal(self, values)

        self.limite = {
        'Min' : {
            'fy' : 0.0,
            'section': 0.0,   
        },
        'Unite' : {
            'fy' : "MPa",
            'section': "cm2",

        },
        'Legend' : {
            'classe' : "Classe de la section au sens NF EN 1993-1-1 Tab 5.2", 
        }}