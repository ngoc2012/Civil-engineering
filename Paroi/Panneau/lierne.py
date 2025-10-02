
class lierne():
	def __init__(self):
		self.niveau = 0
		self.listAppui = []
	
	def getLiernes(self):
		if len(self.listButton) > 0:
			#print self.n
			#print self.listButton
			# Effort maximal dans la lierne
			listNiveau = []
			listNiveau[:] = []
			for appui in self.listButton:
				for reactMax in paroi.coupeList[self.coupe-1].reactionMaxList:
					if appui[2] == reactMax.niveau:
						if appui[2] not in listNiveau:
							pass
							#print str(reactMax.niveau) + " | " + str(reactMax.forceMax) + " | " + str(reactMax.forceMaxPhase) + " | " + str(reactMax.forceMin) + " | " + str(reactMax.forceMinPhase)
						listNiveau.append(appui[2])