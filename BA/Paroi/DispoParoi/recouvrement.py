# -*- coding: utf-8 -*-

def getRecouvrement(dispo):
	# Lister les recouvrements existant
	liste = []
	for i in xrange(len(dispo.barList)):
		for j in xrange(i+1, len(dispo.barList)):
			bar1 = dispo.barList[i]
			bar2 = dispo.barList[j]
			if (bar1.type == 'principal') & (bar2.type == 'principal'):
				if (bar1.end.z > bar2.end.z) & (bar1.end.z < bar2.start.z):
					liste.append([bar2.start.z, bar1.end.z])
				if (bar1.start.z > bar2.end.z) & (bar1.start.z < bar2.start.z):
					liste.append([bar1.start.z, bar2.end.z])
	return liste
	
def rangeRecouvrement(dispoTerre, dispoFouille):
	liste = getRecouvrement(dispoFouille)
	dispoTerre.dividePrincipal(liste)
	# for r in getRecouvrement(dispoTerre):
	# 	next
	# for r in getRecouvrement(dispoFouille):
	# 	dispoTerre.dividePrincipal(recouvrementList)
	# 	next