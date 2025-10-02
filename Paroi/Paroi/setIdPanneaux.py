# -*- coding: utf-8 -*-

# edgeList = self.childrenList

def setIdPanneaux(edgeList, panneauList):
	i = 0
	for edge in edgeList:
		if edge.startChild.length > 0:
			i += 1
			edge.startChild.id = i
			panneauList.append(edge.startChild)
		for cd in edge.childrenList:
			i += 1
			cd.id = i
			panneauList.append(cd)
		if edge.endChild.length > 0:
			i += 1
			edge.endChild.id = i
			panneauList.append(edge.endChild)