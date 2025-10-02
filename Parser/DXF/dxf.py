# -*- coding: utf-8 -*-

import sys

from Geometre.point import point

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
            
            if inSection & (line in ["TEXT\n", "LINE\n", "LWPOLYLINE\n", "ARC\n"]):
                inEnt = True
                entList.append(entity())
                ent = entList[-1]
                Id += 1
                ent.id = Id
                ent.type = line[0:(len(line)-1)]
                ent.isBlock = isBlock
            
            if inEnt & (line in [" 10\n", " 11\n"]):
                entList[-1].p.append(point())
                pnt = entList[-1].p[-1]
                # print(ent.p[-1].x, ent.p[-1].y)
            
            if line == "  0\n":
                inEnt = False

            if inEnt & isLineCodeVal:
                if attr in ["x", "y", "z"]:
                    setattr(entList[-1].p[-1], attr, float(line))
                    # setattr(pnt, attr, float(line))
                    # print(entList[-1].id, float(line))
                if attr in ["radius", "startAngle", "endAngle"]:
                    setattr(ent, attr, float(line) )
                else:
                    setattr(ent, attr, line[0:(len(line)-1)] )
                isLineCodeVal = False
            
            isLineCodeVal = isLineCode(line)
            if isLineCodeVal:
                attr = lineCode[line]           

    return entList
# def readDXFDict(filename):
#     with open(filename) as f:
#         isLineCodeVal = False
#         entList = []
#         attr = ""
#         inSection = False
#         inEnt = False       # Not neccessery
#         isBlock = False
#         for line in f:

#             if line == "SECTION\n":
#                 inSection = True

#             if line == "BLOCKS\n":
#                 isBlock = True

#             if line == "ENDSEC\n":
#                 inSection = False
#                 inEnt = False
#                 isBlock = False          
            
#             if inSection & (line in ["TEXT\n", "LINE\n", "LWPOLYLINE\n", "ARC\n"]):
#                 inEnt = True
#                 entList.append(entity())
#                 ent = entList[len(entList)-1]
#                 ent.type = line[0:(len(line)-1)]
#                 ent.isBlock = isBlock
            
#             if inEnt & (line in [" 10\n", " 11\n"]):
#                 ent.p.append(point())
#                 pnt = ent.p[len(ent.p)-1]
#                 # print(ent.p[-1].x, ent.p[-1].y)
            
#             if inEnt & isLineCodeVal:
#                 if attr in ["x", "y", "z"]:
#                     setattr(pnt, attr, float(line))
#                 else:
#                     setattr(ent, attr, line[0:(len(line)-1)] )
#                 isLineCodeVal = False
            
#             isLineCodeVal = isLineCode(line)
#             if isLineCodeVal:
#                 attr = lineCode[line]           

#     return entList

#   0
# CIRCLE
#   5
# 434
# 330
# 432
# 100
# AcDbEntity
#   8
# S-GRID-IDEN
# 100
# AcDbCircle
#  10
# 0.0
#  20
# -0.000000000000001
#  30
# 0.0
#  40
# 0.2000000000000019
#   0
# ENDBLK
#   5
# 435
# 330
# 432
# 100
# AcDbEntity
#   8
# 0
# 100
# AcDbBlockEnd
#   0
# ENDSEC
#   0