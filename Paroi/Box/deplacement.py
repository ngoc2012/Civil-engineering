# -*- coding: utf-8 -*-

# * =============================================================================================
# TODO: Déplacement de la box
# * =============================================================================================
def deplacement(box, d):
	from Geometre.point import point
	from Geometre.core import angleRotation
	import math

	dep = {
		'start': {'x': 0.0, 'y': 0.0},
		'end': {'x': 0.0, 'y': 0.0}
	}

	for key in d.keys():
		if key != "idList":
			dep[key]['x'] = -d[key]*math.sin(math.radians(box.rotZ))
			dep[key]['y'] = d[key]*math.cos(math.radians(box.rotZ))
	
	for key in d.keys():
		if key != "idList":
			point = getattr(box, key)
			setattr(point, 'x', point.x + dep[key]['x'])
			setattr(point, 'y', point.y + dep[key]['y'])
	# print(box.id, d, dep['start']['x'], dep['start']['y'], dep['end']['x'], dep['end']['y'])		
	# for key in ['start', 'end']:
	# 	# print("1",box.start.x, box.start.y, box.end.x, box.end.y, box.rotZ)
	# 	# rotZ = angleRotation(box.start, box.end)
	# 	# rotZ = math.atan((box.end.y - box.start.y)/(box.end.x - box.start.x))*180.0/math.pi
	# 	if key in d.keys():
	# 		# Déplacement perpendiculaire
	# 		# if 'PP' in d[key].keys():
				
	# 			# x = -(box.end.y - box.start.y)*d[key]['PP']/box.getLength()
	# 			# y = (box.end.x - box.start.x)*d[key]['PP']/box.getLength()

			
	# * ======================================
	# TODO: Mettre à jour les paramètres de la box
	box.vector.x = box.end.x - box.start.x
	box.vector.y = box.end.y - box.start.y
	box.x = box.end.x/2 + box.start.x/2
	box.y = box.end.y/2 + box.start.y/2
	box.rotZ = angleRotation(box.start, box.end)
	
	# * ======================================
	# TODO: Mettre à jour les child
	for child in box.childrenList:
		deplacement(child, d)
	# print("2",box.start.x, box.start.y, box.end.x, box.end.y, box.rotZ)
