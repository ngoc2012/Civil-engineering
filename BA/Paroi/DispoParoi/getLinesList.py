# -*- coding: utf-8 -*-

from Geometre.line import line

def getLinesList(x, z):
	# Transformer une liste des coordonnées en objet "line"
	x1 = x[0]
	z1 = z[0]
	linesList = []
	for i, x2 in enumerate(x):
		z2 = z[i]
		if i > 0:
			line1 = line({
				'start': {'x': x1, 'z': z1},
				'end': {'x': x2, 'z': z2},
			})
			linesList.append(line1)
		x1 = x2
		z1 = z2
	return(linesList)