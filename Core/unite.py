# -*- coding: utf-8 -*-

conversion =  {
    'mm': 1.0, 'cm': 10.0, 'dm': 100.0, 'm': 1000.0, 'N': 1.0, 'kN': 1000.0, 't': 10000.0, 'MN': 1000000.0, 'Nm': 1.0, 'kNm': 1000.0, 'tm': 10000.0, 'MNm': 1000000.0, 'mm2': 1.0, 'cm2': 100.0, 'dm2': 10000.0, 'm2': 1000000.0, 'N/m2': 1.0, 'kPa': 1000.0, 'MPa': 1000000.0, 'GPa': 1000000000.0
}

def getUnite(varName, limite):
    try:
        return limite['Unite'][varName]
    except KeyError:
        return ""

def setUnite(obj, attr, typeUnite):
    objUnite = getUnite(attr, obj.limite)
    if (typeUnite in conversion) & (objUnite in conversion):
        return conversion[objUnite]/conversion[typeUnite]*getattr(obj, attr)
    else:
        print(attr, " n'a pas unité")
        return getattr(obj, attr)

def hasUnite(unite):
    return(unite in conversion)
