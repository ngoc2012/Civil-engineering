# -*- coding: utf-8 -*-

from Geometre.line import line

def phiExt(L, R, e):
    import math
    return math.degrees(math.atan(L/(2*pow(R*R-L*L/4, 0.5)+e)))

def phiMid(L, R):
    import math
    return math.degrees(math.asin(L/2/R))

def phiInt(L, R, e):
    import math
    return math.degrees(math.atan(L/(2*pow(R*R-L*L/4, 0.5)-e)))
    

class angle():
    def __init__(self):
        self.angle = {
            'ext': 0.0,
            }
        self.type = ""      # ext, mid, int

class arc(line):
    def __init__(self, values = None):
        from Core.getVal import getVal
        from Geometre.point import point

        self.center = point()
        self.startAngle = {
            'ext': 0.0, # degrées
            'mid': 0.0, # degrées
            'int': 0.0, # degrées
        }
        self.endAngle = {
            'ext': 0.0, # degrées
            'mid': 0.0, # degrées
            'int': 0.0, # degrées
        }

        self.R = 0.0    # m
        
        line.__init__(self, values)

        if values != None:
            getVal(self, values)

    def panneauEdge(self, angle, position):
        next
        # position: 'start' 'end'
        # self.startMidAngle = startAngleEdge
        # self.startAngle['mid'] = startAngleEdge
        # self.endAngle['mid'] = startAngleEdge + phiMid(self.length, self.R)
        # self.getExtInt()

    def panneauCurrentNext(self, prevPan, position):
        # position : 'ext', 'mid', 'int'
        self.startAngle[position] = prevPan.endAngle[position] 
        if position == 'ext':
            self.startAngle['mid'] = prevPan.endAngle['ext'] + (phiExt(self.length, self.R, self.epaisseur) - phiMid(self.length, self.R))
        elif position == 'int':
            self.startAngle['mid'] = prevPan.endAngle['int'] + (phiInt(self.length, self.R, self.epaisseur) - phiMid(self.length, self.R))
        self.endAngle['mid'] = self.startAngle['mid'] + phiMid(self.length, self.R)
        self.getExtInt()

    
    def panneauCurrentPrev(self, prevAnglePanNext):
        self.startMidAngle = prevAnglePanNext - phiMid(self.length, self.R) - phiInt(self.length, self.R, self.epaisseur)
        self.endMidAngle = prevAnglePanNext + (phiMid(self.length, self.R) - phiInt(self.length, self.R, self.epaisseur))
        self.prevAngle = self.startMidAngle + (phiMid(self.length, self.R) - phiInt(self.length, self.R, self.epaisseur))
        self.nextAngle = prevAnglePanNext

    def getLength(self):
        import math
        self.length = 2*self.R*math.sin(math.radians(abs(self.endAngle['mid'] - self.startAngle['mid'])))

    def getExtInt(self):
        self.startAngle['ext'] = self.startAngle['mid'] + (phiMid(self.length, self.R) - phiExt(self.length, self.R, self.epaisseur))
        self.startAngle['int'] = self.startAngle['mid'] + (phiMid(self.length, self.R) - phiInt(self.length, self.R, self.epaisseur))
        self.endAngle['ext'] = self.endAngle['mid'] + (phiMid(self.length, self.R) - phiExt(self.length, self.R, self.epaisseur))
        self.endAngle['int'] = self.endAngle['mid'] + (phiMid(self.length, self.R) - phiInt(self.length, self.R, self.epaisseur))

    def getCurrent(self, prevPan, nextPan, position):
        self.startAngle[position] = prevPan.endAngle[position]
        self.endAngle[position] = nextPan.endAngle[position]
        if position == 'ext':
            pass
        elif position == 'mid':
            pass
        elif position == 'int':
            pass
        # angle = nextAnglePanPrev - prevAnglePanNext # en degrées
        # self.length = 2*max(equation2(1 + 1/pow(math.tan(math.radians(angle)), 2),  -2*self.epaisseur/math.tan(math.radians(angle)), pow(self.epaisseur, 2)-4*self.R*self.R ))
        # self.startMidAngle = nextAnglePanPrev - (phiMid(self.length, self.R) - phiInt(self.length, self.R, self.epaisseur))
        # self.endMidAngle = prevAnglePanNext + (phiMid(self.length, self.R) - phiInt(self.length, self.R, self.epaisseur))
