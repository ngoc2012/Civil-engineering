# -*- coding: utf-8 -*-

from dxf import readDXF

from Core.getVal import getVal
from Geometre.core import distancePoint
from Geometre.point import point
import re

"""
Test:
from Parser.dxfReperes import getReperes
# getReperes("C://Users//mnnguyen//Desktop//Ligne 16//Coordonnees2.dxf")
# getReperes("C://Users//mnnguyen//Desktop//ISLE ADAM//Coordonnees//coordonees_new1.dxf")
getReperes("C://Users//mnnguyen//Desktop//Projets//ISLE ADAM//Coordonnees//coordonees_new2.dxf")
"""

class repere():
    def __init__(self, values=None):
        self.p = point()
        self.txt = ""
        # Get values
        getVal(self, values)

def inPointList(p, pointRepereList, tol):
    for pnt in pointRepereList:
        if (distancePoint([p, pnt]) < tol):
            return True
    return False

def getReperes(filename, show = False):
    entList = readDXF(filename)

    tol = 0.01            
    lineRepereList = []
    for ent in entList:
        if ent.type == "LWPOLYLINE":
            if len(ent.p)>1:
                if abs(distancePoint(ent.p) - 2 ) < tol:
                    lineRepereList.append(ent)

    pointRepereList = []
    for ent in lineRepereList:
        for p in ent.p[0:2]:
            if not inPointList(p, pointRepereList, tol):
                pointRepereList.append(p)

    """
    for p in pointRepereList:
        print str(p.x) + " : " + str(p.y) + " : " + str(p.z)
    
    for ent in entList:
        if ent.type == "TEXT":
            print str(ent.txt)
            print str(ent.p[0].x) + " : " + str(ent.p[0].y) + " : " + str(ent.p[0].z)
    """

    repereList = []
    tol = 1.1
    for p in pointRepereList:
        dist = 10000
        # Cherche le texte le plus proche
        for ent in entList:
            if (ent.type == "TEXT") & (len(ent.p) > 0):
                if distancePoint([p, ent.p[0]]) < dist:
                    dist = distancePoint([p, ent.p[0]])
                    txt = ent.txt
                    # print str(ent.txt) + " : " + str(ent.p[0].x) + " : " + str(ent.p[0].y) + " : " + str(ent.p[0].z) + " : " + str(p.x) + " : " + str(p.y) + " : " + str(p.z)
        r = repere()
        r.p = p
        #r.txt = re.sub('[\']', '', txt)
        r.txt = txt
        repereList.append(r)
    
    # https://stackoverflow.com/questions/403421/how-to-sort-a-list-of-objects-based-on-an-attribute-of-the-objects
    # To sort the list in place...
    repereList.sort(key=lambda x: x.txt, reverse=False)

    if show:
        nDigit = 4
        separator = " "
        for r in repereList:
            print str(r.txt) + separator + str(round(r.p.x,nDigit)) + separator + str(round(r.p.y,nDigit)) + separator + str(round(r.p.z,nDigit))

    return repereList

def getReperes2P(repereList, pointList, show = False):
    pointListTxt = []
    for p in pointList:
        pointListTxt.append(p.txt)

    pointListIni = []
    for p in pointList:
        for r in repereList:
            if r.txt == p.txt:
                pointListIni.append(r)

    # print (pointList[0].p.x, pointList[0].p.y)
    # print (pointList[1].p.x, pointList[1].p.y)
    p1 = pointListIni[0].p
    p2 = pointListIni[1].p
    p1p = pointList[0].p
    p2p = pointList[1].p

    trans = point()
    trans.x = p1p.x - p1.x
    trans.y = p1p.y - p1.y

    from Geometre.core import angleRotation2  
    from Geometre.rotate import rotate  

    p2pp = point({
        'x': p2.x + trans.x,
        'y': p2.y + trans.y,
    })

    v1 = point({
        'x': p2p.x - p1p.x,
        'y': p2p.y - p1p.y,
    })

    v2 = point({
        'x': p2pp.x - p1p.x,
        'y': p2pp.y - p1p.y,
    })
    
    print (trans.x, trans.y)
    angle = angleRotation2(v1, v2)
    print angle

    for r in repereList:
        # print str(r.txt) + separator + str(round(r.p.x,nDigit)) + separator + str(round(r.p.y,nDigit)) + separator + str(round(r.p.z,nDigit))
        if r.txt not in pointListTxt:
            # Translate points
            r.p.x += trans.x
            r.p.y += trans.y
            # Ramener à l'origin
            x = r.p.x - p1p.x
            y = r.p.y - p1p.y
            # Rotate points
            x, y = rotate(x, y, angle)
            r.p.x = x + p1p.x
            r.p.y = y + p1p.y
        for p in pointList:
            if r.txt == p.txt:
                r.p = p.p
    
    if show:
        nDigit = 4
        separator = " "
        for r in repereList:
            print str(r.txt) + separator + str(round(r.p.x,nDigit)) + separator + str(round(r.p.y,nDigit)) + separator + str(round(r.p.z,nDigit))

    # for p in pointList:
    #     print str(p.txt) + separator + str(round(p.p.x,nDigit)) + separator + str(round(p.p.y,nDigit)) + separator + str(round(p.p.z,nDigit))