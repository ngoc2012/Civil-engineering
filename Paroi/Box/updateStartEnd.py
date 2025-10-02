# -*- coding: utf-8 -*-

# * =========================================================================
# TODO: After the user update startChild and endChild parameters => update the start and end
# * =========================================================================
# ? param: 'startChild': { 'length': benne.LP+benne.LMmoy, 'offsetValue': -eps/2},	'endChild': {'length': benne.LP-eps, 'offsetValue': -eps/2}

def updateStartEnd(parent, param):
	from Core.getVal import getVal
	# print(param)
	getVal(parent, param)
	
	# print(parent.end.x, parent.end.y, parent.start.x, parent.start.y, parent.length, parent.getLength())

	parent.startChild.length = round(parent.startChild.length,4)
	parent.endChild.length = round(parent.endChild.length,4)
	
	# print(parent.id, parent.startChild.length, parent.endChild.length, param)
	# Set the start of startChild at the start of the edge
	# Lparent = parent.getLength()
	Lparent = parent.length
	# print(Lparent)
	parent.startChild.x = parent.start.x + (parent.end.x - parent.start.x)*parent.startChild.length/2.0/Lparent
	parent.startChild.y = parent.start.y + (parent.end.y - parent.start.y)*parent.startChild.length/2.0/Lparent
	# Set the end of endChild at the start of the edge
	parent.endChild.x = parent.end.x - (parent.end.x - parent.start.x)*parent.endChild.length/2.0/Lparent
	parent.endChild.y = parent.end.y - (parent.end.y - parent.start.y)*parent.endChild.length/2.0/Lparent

	# parent.startChild.getStartEnd()
	# parent.endChild.getStartEnd()

	parent.startChild.offset()
	parent.endChild.offset()