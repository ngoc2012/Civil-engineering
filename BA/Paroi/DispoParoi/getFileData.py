# -*- coding: utf-8 -*-

def getFileData(filename):
    import re   
    niveau = []
    Afouille = []
    Aterre = []
    with open(filename) as f:
    	for lineTxt in f:
    		txt = re.split(r'\s', lineTxt)
    		niveau.append(float(txt[0]))
    		Afouille.append(float(txt[1]))
    		Aterre.append(float(txt[2]))
    
    return niveau, Afouille, Aterre