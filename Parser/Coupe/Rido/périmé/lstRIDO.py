# -*- coding: utf-8 -*-

# from defaults import *
# from init import *
import re
from Core.getVal import getVal

class phase():
	def __init__(self, Id = 0):
		self.Id = Id
		self.reactionList = []
		
		
class reaction():
	def __init__(self, niveau = 0, force = 0, side = 1):
		self.niveau = niveau
		self.force = force
		self.side = side
		
class lstRIDO():
	def __init__(self, values):
		self.phaseList = []
		self.filename = ""

		getVal(self, values)
		# Methods
		import os.path
		if os.path.isfile(self.filename):
			self.readLST()
		else:
			print ("Error : File " + self.filename.replace("//", "\\") + " doesn't exist.").decode('utf-8')
			raise SystemExit(0)

	def effortButton(self, niveau, extreme = "MAX"):
		# Effort maximal (MAX) ou minimal (MIN) par niveau
		# Phases de calcul
		effort = 0
		for pha in self.phaseList:
			# Les reactions dans une phase
			for react in pha.reactionList:
				if react.niveau == niveau:
					if extreme == "MAX":
						effort = max(effort, react.force)
					if extreme == "MIN":
						effort = min(effort, react.force)
		return effort

	def readLST(self):
		lineNumber = 0
		startTable = False
		endTable = False
		currentPhase = 0
		with open(self.filename) as f:
			for line in f:
				#print line
				lineNumber += 1
				#	print re.findall(r"[-+]?\d*\.\d+|\d+",line)
				if re.match(r"(PHASE )(\d*)", line[0:6]):
					phaseTable = lineNumber+8
					print line
					str1 = re.findall(r"\d+",line)
					if int(str1[0]) != currentPhase:
						self.phaseList.append(phase(int(str1[0])))
						print("Phase", int(str1[0]))
					# pha = coup.phaseList[len(coup.phaseList)-1]
				if line == "|  NIVEAU | DEPLAC.  ROTAT.  MOMENT  EF.TR. EF.VERT CH.REP. | ETAT PRES.  SURCH.  ELAST. | ETAT PRES.  SURCH.  ELAST. | NO  CHARGE |":
					startTable = True
					print line
				if line == "------------------------------------------------------------------------------------------------------------------------------":

				# if lineNumber == phaseTable:
				# 	inTable = True
				# if (lineNumber > phaseTable) & ("------------------------------------------------------------------------------------------------------------------------------------"in line):
				# 	inTable = False
				# if inTable:
				# 	str1 = re.findall(r"[-+]?\d*\.\d+|\d+",line[120:134])
				# 	str2 = re.findall(r"[-+]?\d*\.\d+|\d+",linePreced)
				# 	if len(str1)>0:
				# 		next
				# 		# pha.reactionList.append(reaction(float(str2[0]), float(str1[1]), int(str1[0])))
				# linePreced = line