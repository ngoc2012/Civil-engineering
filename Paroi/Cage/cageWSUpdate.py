

# def cageWSUpdate(self):
# 	WS = "start"
# 	if (self.panneauList[0].Id in self.primaire):
# 		WS = "end"
# 	elif (self.panneauList[0].Id in self.fermeture):
# 		WS = "start"
# 	else:
# 		i = 1
# 		while (self.panneauList[i].Id not in self.primaire) & (self.panneauList[i].Id not in self.fermeture):
# 			i += 1
# 			if i > (len(self.panneauList)-2):
# 				break
# 		if (self.panneauList[i].Id in self.primaire):
# 			WS = "start"
# 		else:
# 			WS = "end"	
# 	for i in range(1,len(self.panneauList)):
# 		#print str(pan.Id) + "|" + WS
# 		if (self.panneauList[i].Id in self.primaire) | (self.panneauList[i].Id in self.fermeture):
# 			if WS == "start":
# 				WS = "end"
# 			else:
# 				WS = "start"
# 		self.panneauList[i].WS = WS