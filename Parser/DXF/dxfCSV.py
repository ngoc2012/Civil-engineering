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

def readDXF(filename,layers,elements,attrs):
    # elements = [i+"\n" for i in elements]
    print(layers)
    print(elements)
    print(attrs)
    print(elements)
    Id = 0
    with open(filename) as f:
        isLineCodeVal = False
        entList = []
        attr = ""
        layer = ""
        elementType = ""
        inEnt = False       # Not neccessery
        for line in f:

            #if line == " 44\n":
            #    inEnt = False

            if line == "  0\n":
                inEnt = False
            
            if line in ["MTEXT\n", "TEXT\n", "LINE\n", "LWPOLYLINE\n", "ARC\n", "CIRCLE\n"]:
                elementType = line[:-1]
                entList.append({"type": elementType})
                inEnt = True
            
            if inEnt & isLineCodeVal:
                if (attr in attrs + ["layer"]) & (len(entList) > 0):
                    entList[-1][attr] = line[:-1]
                isLineCodeVal = False
            
            isLineCodeVal = isLineCode(line)
            if isLineCodeVal:
                attr = lineCode[line]           

    # if entList[-1]["layer"] in layers:
    txt = ",".join(entList[0].keys()) + "\n"
    print(txt)
    for ent in entList:
        # if (ent["type"] in elements) & (["layer"] in layers):
        if ("layer" in ent.keys()):
            if (ent["layer"] in layers):
                print(ent)
                txt += ",".join([v for k,v in ent.items()]) + "\n"

    fTex = open(filename[:-3] + "csv", "w", encoding='utf-8')
    fTex.write(txt)
    return entList

if __name__ == "__main__":
	
	import os
	import sys

	if len(sys.argv) < 5:
		print("Paramètres insuffisantes")
		raise SystemExit(0)

	fileName = sys.argv[1]
	layers = sys.argv[2].split(",") # "layer1,layer2"
	elements = sys.argv[3].split(",") # "MTEXT,MTEXT,LINE,LWPOLYLINE,ARC"
	attrs = sys.argv[4].split(",") # "x,y,radius"

	readDXF(fileName,layers,elements,attrs)
