# -*- coding: utf-8 -*-


def setCoordinate(but, paroi):
	import math
	
	from Geometre.point import point

	# Get coordinate of panneau
	# Start Point
	pan1 = paroi.panneauList[but.start['pan']-1]
	pan2 = paroi.panneauList[but.end['pan']-1]

	# print(pan1.x, pan1.y, but.start, but.end)

	but.startPoint.x = pan1.x - but.start['dis']*math.cos(math.radians(pan1.rotZ))
	but.startPoint.y = pan1.y - but.start['dis']*math.sin(math.radians(pan1.rotZ))
	but.startPoint.x -= but.start['face']*math.sin(math.radians(pan1.rotZ))
	but.startPoint.y += but.start['face']*math.cos(math.radians(pan1.rotZ))
	# but.startPoint.x -= paroi.epaisseur/2*math.cos(math.radians(pan1.rotZ-90-but.start['face']*180))
	# but.startPoint.y -= paroi.epaisseur/2*math.sin(math.radians(pan1.rotZ-90-but.start['face']*180))
	# if 'niv' in but.start.keys():
	# 	but.startPoint.z = but.start['niv']
	# else:
	# 	but.startPoint.z = coupeList[pan1.coupe[0]].param.appuis[pan1.litAppuiButons[but.startBout.lit-1]-1].niveau

	# print(but.startPoint.x, but.startPoint.y, but.start, but.end)

	# End Point
	but.endPoint.x = pan2.x - but.end['dis']*math.cos(math.radians(pan2.rotZ))
	but.endPoint.y = pan2.y - but.end['dis']*math.sin(math.radians(pan2.rotZ))
	but.endPoint.x -= but.end['face']*math.sin(math.radians(pan2.rotZ))
	but.endPoint.y += but.end['face']*math.cos(math.radians(pan2.rotZ))
	# but.endPoint.x -= paroi.epaisseur/2*math.cos(math.radians(pan2.rotZ-90-but.end['face']*180))
	# but.endPoint.y -= paroi.epaisseur/2*math.sin(math.radians(pan2.rotZ-90-but.end['face']*180))
	# if 'niv' in but.end.keys():
	# 	but.endPoint.z = but.end['niv']
	# else:
	# 	but.endPoint.z = coupeList[pan2.coupe[0]].param.appuis[pan2.litAppuiButons[but.endBout.lit-1]-1].niveau
	
	but.midPoint.x, but.midPoint.y, but.midPoint.z = (but.endPoint.x/2+but.startPoint.x/2, but.endPoint.y/2+but.startPoint.y/2, but.endPoint.z/2+but.startPoint.z/2)
	but.vector = point({ 'x': but.endPoint.x-but.startPoint.x, 'y': but.endPoint.y-but.startPoint.y, 'z': but.endPoint.z-but.startPoint.z})
	
	but.startBout.platine.position = but.startPoint
	but.endBout.platine.position = but.endPoint

	# Listing les butons dans la paroi
	# pan1.listButton.append([but.Id, paroi.panneauList[but.start['dis']], paroi.panneauList[but.start['niv']]])
	# pan2.listButton.append([but.Id, paroi.panneauList[but.end['dis']], paroi.panneauList[but.end['niv']]])