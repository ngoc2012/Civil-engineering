# -*- coding: utf-8 -*-

from BA.Section.dispoSection import dispoSection

def inertieBeton(section = dispoSection()):
    Ix = 0.0
    Iy = 0.0
    for sbi, Xb, Yb in zip(section.sbi, section.Xb, section.Yb):
        Ix += sbi*Yb*Yb
        Iy += sbi*Xb*Xb
    
    return Ix, Iy

def sectionBeton(section = dispoSection()):
    sTotal = 0.0
    for sbi in section.sbi:
        sTotal += sbi
    return sTotal

from BA.Section.output import output

def effortSection(out = output()):
    N = 0.0
    Mx = 0.0
    My = 0.0
    for fa, Sa, Xa, Ya in zip(out.fa, out.Sa, out.Xa, out.Ya):
        N += fa*1000*Sa
        Mx += fa*1000*Sa*Ya
        My += fa*1000*Sa*Xa
    
    for fb, Sb, Xb, Yb in zip(out.fb, out.Sb, out.Xb, out.Yb):
        N += fb*1000*Sb
        Mx += fb*1000*Sb*Yb
        My += fb*1000*Sb*Xb
    
    return (N, Mx, My)

def contBetonMoy(out = output()):
    fbTotale = 0.0
    SbTotale = 0.0
    
    for fb, Sb in zip(out.fb, out.Sb):
        if fb > 0.0:
            fbTotale += fb*Sb
            SbTotale += Sb
    if SbTotale < 0.00001:
        return 0.0
    else:
        return fbTotale/SbTotale

def distBarMini(section= dispoSection()):
    from Geometre.core import distance2D
    d = 0.0
    for i in xrange(len(section.barList)):
        if i < (len(section.barList)-1):
            if i == 0:
                d = distance2D(section.barList[i].start, section.barList[i+1].start)
            else:
                d = min(d, distance2D(section.barList[i].start, section.barList[i+1].start))
    return d