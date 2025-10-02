# -*- coding: utf-8 -*-

class dispoSection():
    def __init__(self, values = None):
        
        self.Xb = []
        self.Yb = []
        self.sbi = []
        self.barList = []   # Liste des barres longitudinales
        self.barTList = []  # Liste des barres transversales (effort tranchant)
        self.SaX = 0.0      # Section d'armatures nécessaires
        self.SapX = 0.0     # Section d'armatures comprimées nécessaires
        self.SaY = 0.0      # Section d'armatures nécessaires
        self.SapY = 0.0     # Section d'armatures comprimées nécessaires
        self.Amin = 0.0     # cm²

        self.limite = {
        'Unite' : {
            'Xa' : 'm',      
            'Ya' : 'm', 
            'sai' : 'm2',  
            'Xb' : 'm',      
            'Yb' : 'm',
            'sbi' : 'm2',  
            'SaX' : 'cm2',
            'SapX': 'cm2',
            'SaY' : 'cm2',
            'SapY': 'cm2',
        },
        'Legend' : {
            'SaX' : "Section d'armatures nécessaires", 
            'SapX' : "Section d'armatures comprimées nécessaires",
            'SaY' : "Bars longitudinals (nappe inférieur)",
            'SapY' : "Bars longitudinals (nappe supérieur)",
        }}
