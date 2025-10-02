# -*- coding: utf-8 -*-

def setCoupePanneaux(panneauList, coupeCalculList):
		for listing in coupeCalculList:
			startPan = max(min(listing['startId'],len(panneauList)),1)
			endPan = max(min(listing['endId'],len(panneauList)),1)
			for pan in panneauList[(startPan-1):endPan]:
				pan.coupe = listing['coupe']