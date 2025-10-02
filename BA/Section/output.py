# -*- coding: utf-8 -*-

from Charges.charge import charge
from Core.getVal import getVal

class output(charge):
    def __init__(self, values = None):
        super(output, self).__init__()

        self.eaMin = 0.0	# %o
        self.ebMax = 0.0	# %o
        self.faMin = 0.0	# MPa
        self.faMax = 0.0	# MPa
        self.fbMax = 0.0	# MPa 
        self.fbMoy = 0.0    # MPa
        self.fiss = 0.0
        self.Xa = []
        self.Ya = []
        self.Sa = []
        self.fa = []
        
        self.Xb = []
        self.Yb = []
        self.Sb = []
        self.fb = []

        # Get values
        getVal(self, values)

        import os, inspect
        currentdir = os.path.dirname(os.path.abspath(inspect.getfile(inspect.currentframe())))

        from Core.importJson import importJson
        self.limite = importJson(currentdir + "//outputLimite.json")
        # self.limite = importJson("outputLimite.json")