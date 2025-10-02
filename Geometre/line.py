# -*- coding: utf-8 -*-

from Geometre.core import distancePoint

class line(object):
    def __init__(self, values=None):
        
        from Geometre.point import point

        self.start = point()
        self.end = point()
        self.length = 0.0       # m
        self.epaisseur = 0.0    # m

        self.limite = {
        'Min' : {
            'length':       0.0,       
            'epaisseur':    0.0,
        },
        'Unite' : {
            'length':       'm',
            'epaisseur':    'm',
        },
        'Legend' : {
            'length':       'Longueur élément (m)',
            'epaisseur':    'Epaisseur élément (m)',
        }}

        from Core.getVal import getVal
        if values != None:
            getVal(self, values)
    
    def getLength(self):
        self.length = distancePoint([self.start, self.end])
        return self.length
