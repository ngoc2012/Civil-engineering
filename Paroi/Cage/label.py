# -*- coding: utf-8 -*-

def	int2letter(n):
	# 
	# A => Z : 65 => 90
	# 
	if (n < 27):
		return chr(n+64)
	m = int((n-1)/26)
	n -= m*26
	return (chr(m+64)+chr(n+64))

def getLetters(label):
	# AB-12 or AB 12 => AB
	txt = ""
	for i in range(0,len(label)):
		if ord(label[i]) in range(65,91):
			txt += label[i]
	return txt

# class label():
# 	def __init__(self):
# 		self.type = ""
# 		self.number = 0
# 		self.lettre = 0
# 		self.Id = -1000
# 		self.LPanneau = -1000
# 		self.coupe = -1000
	
# 	def getLabel(self, paroi, j):
# 		panneau = paroi.panneauList[j]
# 		# Same Id => not change
# 		if (panneau.Id != self.Id):
# 			self.number += 1

# 		self.Id = panneau.Id

# 		if ((panneau.Id not in paroi.primaire) & (panneau.Id not in paroi.fermeture)):
# 			exist = False

# 			# Check if there is other panneau have the same caracteristics
# 			for pan in paroi.panneauList:
# 				if ((pan.lettre != 0) & (panneau.Id != pan.Id) & (panneau.paroi == pan.paroi) & (abs(panneau.length - pan.length) < 0.01) & (panneau.coupe == pan.coupe) & (panneau.type == pan.type) & (pan.Id not in paroi.primaire) & (pan.Id not in paroi.fermeture)):
# 					exist = True
# 					lettre = pan.lettre
# 					break
# 			#print str(panneau.length) + "|" + str(panneau.coupe) + "|" + panneau.type + "|" + str(panneau.Id) + "|" + str(self.lettre) + "|" + str(exist)
# 			if (not exist):
# 				self.lettre += 1
# 				lettre = self.lettre
# 		else:
# 			self.lettre += 1
# 			lettre = self.lettre

# 		self.LPanneau = panneau.length
# 		self.coupe = panneau.coupe
# 		self.type = panneau.type
# 		panneau.lettre = lettre
# 		panneau.label = getLettre(lettre) + str(self.number)