# -*- coding: utf-8 -*-

from BA.bar import bar

def getLrMaximal(niveau, barList):
	# Longueur recouvrement maximal des barres au niveau (m)
	LrMax = 0.0
	for bar in barList:
		if (bar.start.z >= niveau) & (bar.end.z <= niveau):
			LrMax = max(LrMax, bar.diametre*bar.recouvrement/1000)
	return LrMax

def rassemblable(bar1, LrBar1Sup, LrBar1Inf, bar2):
	# print(bar1.start.z, bar1.end.z, LrBar1Sup, LrBar1Inf, bar2.start.z, bar2.end.z)
	newBar = bar()
	if (bar2.start.z > (bar1.end.z - LrBar1Inf)) & (bar2.end.z < (bar1.start.z + LrBar1Sup)):
		newBar.diametre = bar1.diametre
		newBar.start.z = max(bar1.start.z, bar2.start.z)
		newBar.end.z = min(bar1.end.z, bar2.end.z)
		# print("newBar", newBar.start.z, newBar.end.z)
		return newBar
	else:
		return False

def raccordBars(renfortBarList, principBarList):
	newBarList = []
	LrBar1Inf = 0.0
	for i in xrange(len(renfortBarList)-1):
		for j in range(i+1, len(renfortBarList)):
			bar1 = renfortBarList[i]
			bar2 = renfortBarList[j]
			LrBar1Sup = getLrMaximal(bar1.start.z, principBarList)
			LrBar1Inf = getLrMaximal(bar1.end.z, principBarList)
			newBar = rassemblable(bar1, LrBar1Sup, LrBar1Inf, bar2)
			if newBar != False:
				newBarList.append(newBar)
				for bar in renfortBarList:
					if (bar is not bar1) & (bar is not bar2):
						newBarList.append(bar)
				return raccordBars(newBarList, principBarList)
	return renfortBarList