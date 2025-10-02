# -*- coding: utf-8 -*-


class beton:
    def __init__(self, values = None):
        
        from Core.getVal import getVal
        from Core.importJson import importJson
        
        self.fck = 25.0
        # self.fck_eff = 18.0
        self.fctm = 0.0
        self.fcd = { 
            'QP': 25.0/1.5,
            'FREQ': 25.0/1.5,
            'CARA': 25.0/1.5,
            'FOND': 25.0/1.5,
            'ACC': 25.0/1.2
            }
        self.sbc = 0.6*self.fck # Contrainte limite du béton à ELS (MPa) (BAEL et NF P 94-262 §6.4.1)
        
        # NF P 94-282 §6.4.1 (7) et (8)
        self.Eb = { 'QP': 10.0, 'FREQ': 10.0, 'CARA': 20.0, 'FOND': 20.0, 'ACC': 30.0}
        import os, inspect
        currentdir = os.path.dirname(os.path.abspath(inspect.getfile(inspect.currentframe())))
        self.yc = importJson(currentdir + '//yc.json')
        # self.ebmax = 0
        # self.sbmax = 0  
        self.diagramme = "parabole-rectangle" # parabole-rectangle / bilineaire / rectangle / analyse-structurale
        self.enrobage = 7.5   # cm
        self.classeResistance = "C30/37"    # XA1, XA2 , XC2 ...
        self.classe = "XA1"    # XA1, XA2 , XC2 ...
        
        self.aggresive = False
        self.sbmoy = 0.3*self.fck   #NF P 94-262 §6.4.1

        self.limite = importJson(currentdir + "//limiteBeton.json")

        # Get values
        getVal(self, values)

        # CONTRAINTE LIMITE DU BETON
        self.setFck()

        self.classeResistance = setClasseResistance(self.fck)
    
    def setFck(self):
        import math
        self.fcm = self.fck + 8.0
        self.vmin_p = 0.035*pow(0.15,1.5)*pow(self.fck, 0.5)
        self.vmin = 0.23*pow(self.fck, 0.5)
        if self.fck < 50.0:
            self.fctm = 0.3*pow(self.fck, 2.0/3.0)
            self.ecu1 = 3.5
            self.ec2 = 2.0
            self.ecu2 = 3.5
            self.n = 2.0
        else:
            self.fctm = 2.12*math.log(1+self.fcm/10.0)
            self.ecu1 = 2.8 + 27.0*pow(0.98-self.fcm/100.0, 4)
            self.ec2 = 2.0 + 0.085*pow(self.fck - 50.0, 0.53)
            self.ecu2 = 2.6 + 35.0*pow(0.9-self.fck/100.0, 4.0)
            self.n = 1.4 + 23.4*pow(0.9-self.fck/100.0, 4.0)
        self.fctk005 = 0.7*self.fctm
        self.Ecm = 22.0*pow(self.fcm/10.0, 0.3)
        self.ec1 = min(0.7*pow(self.fcm, 0.31), 2.8)
        self.k = 1.05*self.Ecm*abs(self.ec1)/self.fcm
        self.fctdpl = 0.8*self.fctk005/self.yc['FOND']
        self.fcdpl = 0.8*self.fck/self.yc['FOND']
        self.sclim = self.fcdpl - 2*pow(self.fctdpl*(self.fctdpl + self.fcdpl), 0.5)
        # self.fcd = 1.0*self.fck/self.yc['FOND']
        for key in self.yc.keys():
            self.fcd[key] = 1.0*self.fck/self.yc[key]
        self.Crdc = 0.18/self.yc['FOND']

def setClasseResistance(fck):
    fckList = [12, 16, 20, 25, 30, 35, 40, 45, 50, 55, 60, 70, 80, 90]
    fckCube = [15, 20, 25, 30, 37, 45, 50, 55, 60, 67, 75, 85, 95, 105]
    return('C' + str("%g" % fck) + '/' + str(fckCube[fckList.index(fck)]))

def setFck(fck):
    output = dict()
    import math
    fcm = fck + 8.0
    vmin_p = 0.035*pow(0.15,1.5)*pow(fck, 0.5)
    if fck < 50.0:
        fctm = 0.3*pow(fck, 2.0/3.0)
        output['ecu1'] = 3.5
        output['ec2'] = 2.0
        output['ecu2'] = 3.5
        output['n'] = 2.0
    else:
        fctm = 2.12*math.log(1+fcm/10.0)
        output['ecu1'] = 2.8 + 27.0*pow(0.98-fcm/100.0, 4)
        output['ec2'] = 2.0 + 0.085*pow(fck - 50.0, 0.53)
        output['ecu2'] = 2.6 + 35.0*pow(0.9-fck/100.0, 4.0)
        output['n'] = 1.4 + 23.4*pow(0.9-fck/100.0, 4.0)
    fctk005 = 0.7*fctm
    Ecm = 22.0*pow(fcm/10.0, 0.3)
    ec1 = min(0.7*pow(fcm, 0.31), 2.8)
    output['k'] = 1.05*Ecm*abs(ec1)/fcm
    fctdpl = 0.8*fctk005/1.5
    fcdpl = 0.8*fck/1.5
    sclim = fcdpl - 2*pow(fctdpl*(fctdpl + fcdpl), 0.5)
    # fcd = 1.0*fck/yc['FOND']
    # for key in yc.keys():
    #     fcd[key] = 1.0*fck/yc[key]
    Crdc = 0.18/1.5
    # output['fck'] = fck
    # output['fcd'] = { 
    #     'QP': fck/1.5,
    #     'FREQ': fck/1.5,
    #     'CARA': fck/1.5,
    #     'FOND': fck/1.5,
    #     'ACC': fck/1.2
    #     }

    output['fcm'] = fcm
    output['ec1'] = ec1
    return output
