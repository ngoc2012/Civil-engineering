# -*- coding: utf-8 -*-

def setIdCages(panneauList, cageList):
	i = 0
	for pan in panneauList:
		if pan.startChild.length > 0:
			i += 1
			pan.startChild.id = i
			cageList.append(pan.startChild)
		for cage in pan.childrenList:
			i += 1
			cage.id = i
			cageList.append(cage)
		if pan.endChild.length > 0:
			i += 1
			pan.endChild.id = i
			cageList.append(pan.endChild)