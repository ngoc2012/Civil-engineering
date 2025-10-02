# -*- coding: utf-8 -*-

import math

def getCourantsChildren(box, current):
	# Make a list of children out of start and end element personalized
	L0 = ((box.startChild.x-box.endChild.x)**2+(box.startChild.y-box.endChild.y)**2)**(0.5) - box.startChild.length/2 - box.endChild.length/2
	L = L0 - current['start'] - current['end']
	childrenList = []
	n1 = 0
	n2 = 0
	
	if box.startChild.length > 0:
		L -= current['esp']
		n1 = 1
	if box.endChild.length > 0:
		L -= current['esp']
		n2 = 1
	if current['start'] > 0:
		childrenList.append({'L': current['start'], 'off': current['start']/2 + n1*current['esp']})
		L -= current['esp']
		n1 += 1
	
	if current['end'] > 0:
		L -= current['esp']
	Nchild = math.floor(L/current['Ln'])
	
	if Nchild > 0:
		Lchild = (L-(Nchild-1)*current['esp'])/Nchild
		# Round Lchild
		if (current['esp'] > 0) & (Nchild > 1):
			if current['lengthRound'] > 0:
				Lchild = round(Lchild/current['lengthRound'],0)*current['lengthRound']
			else:
				Lchild = round(Lchild,2)
			espacement = (L - Lchild*Nchild)/(Nchild-1)
		else:
			espacement = current['esp']
		
		for n in range(0, int(Nchild)):
			childrenList.append({'L': Lchild, 'off': current['start'] + (n+0.5)*Lchild + (n+n1)*espacement})
	
	if current['end'] > 0:
		childrenList.append({'L': current['end'], 'off': L0 - current['end']/2 - n2*current['esp']})
	
	return childrenList