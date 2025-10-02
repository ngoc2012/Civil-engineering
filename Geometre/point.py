# -*- coding: utf-8 -*-

from Core.getVal import getVal
from BA.bar import encombrBar

class point(object):
    def __init__(self, values=None):
        self.x = 0.0
        self.y = 0.0
        self.z = 0.0
        getVal(self, values)
        self.getEval1()

    def translate(self, p):
        self.x += p.x
        self.y += p.y
        self.z += p.z

    def getEval1(self):
        if isinstance(self.x, str):
            self.x = eval(self.x)
        if isinstance(self.y, str):
            self.y = eval(self.y)
        if isinstance(self.z, str):
            self.z = eval(self.z)