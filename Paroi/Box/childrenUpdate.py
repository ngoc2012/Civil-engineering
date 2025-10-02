# -*- coding: utf-8 -*-

# ? values { 'idList':	[11, 12, 13],	'endChild': { 'length': 0, 'offsetValue': -(2.5-1.45)}},
def childrenUpdate(parent, values):
	from Core.Dict.getList import txt2List
	from Paroi.Box.updateStartEnd import updateStartEnd
	# * ===============================================
	# TODO: Get the children list: start + currents + end
	allChildrenList = []
	if parent.startChild != None:
		allChildrenList.append(parent.startChild)
	allChildrenList += parent.childrenList
	if parent.endChild != None:
		allChildrenList.append(parent.endChild)
	
	# print(values)
	# * ===============================================
	# TODO: Apply values
	for val in values:
		# * list of all elements with id in val['id']
		# print(val)
		children = [x for x in allChildrenList if x.id in txt2List(val['idList'])]
		for child in children:
			updateStartEnd(child, val)