# -*- coding: utf-8 -*-

import sys

# from Geometre.point import point

class text(object):
    def __init__(self):
        self.txt = ""
        

class arc(object):
    def __init__(self):
        self.radius = 0.0
        self.startAngle = 0.0
        self.endAngle = 0.0
        

class entity(text, arc):
    def __init__(self):
        self.id = 0
        self.p = []             # List points of LINE and POLYLINE, p[0] center of a ARC entity
        self.layer = ""
        self.type = ""
        self.isBlock = False
        text.__init__(self)
        arc.__init__(self)

lineCode = {
    " 10\n":    "x",
    " 20\n":    "y",
    " 30\n":    "z",
    " 11\n":    "x",
    " 21\n":    "y",
    " 31\n":    "z",
    "  8\n":    "layer",
    "  1\n":    "txt",
    " 40\n":    "radius",
    " 50\n":    "startAngle",
    " 51\n":    "endAngle",
}

def isLineCode(line):
    for keyCode in lineCode:
        if line == keyCode:
            return True
    return False

def readDXF(filename):
    Id = 0
    with open(filename) as f:
        isLineCodeVal = False
        entList = []
        attr = ""
        inSection = False
        inEnt = False       # Not neccessery
        isBlock = False
        for line in f:

            if line == "SECTION\n":
                inSection = True

            if line == "BLOCKS\n":
                isBlock = True

            # if line in ["ENDSEC\n", "  0\n"]:
            if line == "ENDSEC\n":
                inSection = False
                inEnt = False
                isBlock = False          
            
            if inSection & (line in ["TEXT\n", "MTEXT\n", "LINE\n", "LWPOLYLINE\n", "ARC\n", "CIRCLE\n"]):
                inEnt = True
                entList.append(entity())
                ent = entList[-1]
                Id += 1
                ent.id = Id
                ent.type = line[0:(len(line)-1)]
                ent.isBlock = isBlock
            
            if inEnt & (line in [" 10\n", " 11\n"]):
                entList[-1].p.append({'x': 0.0, 'y': 0.0, 'z': 0.0})
                pnt = entList[-1].p[-1]
            
            if line == "  0\n":
                inEnt = False

            if inEnt & isLineCodeVal:
                if attr in ["x", "y", "z"]:
                    entList[-1].p[-1][attr] = float(line)
                elif attr in ["radius", "startAngle", "endAngle"]:
                    setattr(ent, attr, float(line) )
                else:
                    setattr(ent, attr, line[0:(len(line)-1)] )
                isLineCodeVal = False
            
            isLineCodeVal = isLineCode(line)
            if isLineCodeVal:
                attr = lineCode[line]           

    return entList
