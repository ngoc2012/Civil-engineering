

# def drawForage(self):
# 	return 0
# def drawWaterStop(self):
# 	"""
# 	for par in proj.edgeList:
# 		par.startChild.drawWaterStop()
# 	"""
# 	return 0
# def planning(self, startChild, endChild, machine):
# 	increment = 1
# 	if (startChild > endChild):
# 		increment = -1
# 		endChild -= 2
# 	for n in range(startChild, endChild+1, increment):
# 		for pan in self.panneauList:
# 			if (pan.Id == n):
# 				break
# 		machine.day += 1
# 		pan.planning = "M" + str(machine.Id) + " | D=" + str(machine.day)