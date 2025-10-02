# -*- coding: utf-8 -*-

# from __future__ import unicode_literals

import numpy as np

import re
from copy import deepcopy

from Core.getVal import getVal
from Core.display import display
from BA.bar import bar, diametre, sectionBar
from Geometre.point import point
from Geometre.line import line
from Geometre.core import intersectionLines, betweenPoints, touchLines

from loi import loi
from dispoArma import dispoArma

def displayBarList(barList):
	i = 0
	for bar in barList:
		i += 1
		print(str(i) + "	" + str(bar.diametre) + ", start: " + str(bar.start.z) + ", end: " + str(bar.end.z))

class dispoParoi(object):
	def __init__(self, values=None):
		self.filename = ""
		self.fileOutput = ""
		self.loi = loi()
		self.dispoTerre = []
		self.dispoFouille = []
		self.sup = 0.0
		self.inf = 0.0
		# self.espacement = 'min'
		self.LRmax = []
		self.poids = []
		self.At = []
		self.Af = []
		self.combiTerre = []
		self.combiFouille = []
		self.espacementList = []

		self.dispList = []
		self.action = ''
		self.metaTerre = None
		self.metaFouille = None
		self.AmaxT = 0.0
		self.AmaxF = 0.0
		self.AminT = 0.0
		self.AminF = 0.0
		self.maille = 0
		self.ecart = 1000
		# Get values
		getVal(self, values)
		if self.filename != "":
			from getFileData import getFileData
			self.fileOutput = self.filename[0:(len(self.filename)-4)]
			niveau, Afouille, Aterre = getFileData(self.filename)
			self.getDispoParoi(niveau, Afouille, Aterre)

	def loadClass(self):
		import pickle
		print('Ouvrir le fichier des données:' + self.fileOutput)
		data = pickle.load(open(self.fileOutput, "rb"))
		self.poids = data[0]
		self.LRmax = data[1]
		self.At = data[2]
		self.Af = data[3]
		self.combiTerre = data[4]
		self.combiFouille = data[5]
		self.espacementList = data[6]

	def saveClass(self):
		import pickle
		pickle.dump([self.poids, self.LRmax, self.At, self.Af, self.combiTerre, self.combiFouille, self.espacementList], open(self.fileOutput, "wb"))
		print('Les résultats ont été saugardés dans le fichier :' + self.fileOutput)

	def getRenfortLength(self):
		from raccord import raccordBars

		# Longueur minimale occupée par les renforts
		renfortBarList = []
		principBarList = []
		i = len(self.dispoTerre)-1
		# print len(self.dispoTerre)
		for bar in self.dispoTerre[i].barList:
			if bar.type == 'renfort':
				renfortBarList.append(bar)
			elif bar.type == 'principal':
				principBarList.append(bar)
		for bar in self.dispoFouille[i].barList:
			if bar.type == 'renfort':
				renfortBarList.append(bar)
			elif bar.type == 'principal':
				principBarList.append(bar)

		barList = raccordBars(renfortBarList, principBarList)
		LRmax = 0.0
		for bar in barList:
			LRmax = max(LRmax, bar.start.z-bar.end.z)
		displayBarList(barList)
		# print LRmax
		self.LRmax.append(LRmax)

	def getDispoParoi(self, niveau, Afouille, Aterre):
		from getLinesList import getLinesList
		
		self.sup = max(niveau)
		self.inf = min(niveau)
		self.AminT = max(min(Aterre), self.loi.Amin)
		self.AminF = max(min(Afouille), self.loi.Amin)
		self.AmaxT = max(Aterre)
		self.AmaxF = max(Afouille)

		self.metaTerre = {
			'Alines': getLinesList(Aterre, niveau),
			'sup': max(niveau),
			'inf': min(niveau),
			'loi': self.loi,
			'recouvrement': self.loi.recouvrement, 
			'dispList': 
				[
					# {
					# 	'intro':    "Armatures côté terre :",
					# 	'type':     'line',
					# 	'list': [
					# 		# {'attr': 'poids', 'round': None, 'scale': 1, 'unite': True, 'legend': True},
					# 		],
					# },
					{
						'intro':    	'',
						'type':     	'table',
						# level: 1: parentAttr.attr[i], 2: parentAttr[i].attr
						'list': [
							{'attr': 'barList.nBars', 'level': 2, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
							{'attr': 'barList.diametre', 'level': 2, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
							{'attr': 'barList.start.z', 'level': 3, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
							{'attr': 'barList.end.z', 'level': 3, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
							{'attr': 'barList.type', 'level': 2, 'round': None, 'width': 10, 'scale': 1, 'unite': False, 'legend': False},
						],
					},
				],
			}
		self.metaFouille = {
			'Alines': getLinesList(Afouille, niveau),
			'sup': max(niveau),
			'inf': min(niveau),
			'loi': self.loi,
			'recouvrement': self.loi.recouvrement, 
			'dispList': 
				[
					# {
					# 	'intro':    "Armatures côté fouille :",
					# 	'type':     'line',
					# 	'list': [
					# 		# {'attr': 'poids', 'round': None, 'scale': 1, 'unite': True, 'legend': True},
					# 		],
					# },
					{
						'intro':    	'',
						'type':     	'table',
						# level: 1: parentAttr.attr[i], 2: parentAttr[i].attr
						'list': [
							{'attr': 'barList.nBars', 'level': 2, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
							{'attr': 'barList.diametre', 'level': 2, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
							{'attr': 'barList.start.z', 'level': 3, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
							{'attr': 'barList.end.z', 'level': 3, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
							{'attr': 'barList.type', 'level': 2, 'round': None, 'width': 10, 'scale': 1, 'unite': False, 'legend': False},
						],
					},
				],
			}

		if self.action == 'save':	
			self.getCas('min')
			self.getCas('max')
			self.saveClass()
		
		elif self.action == 'load':
			self.loadClass()

	def getCas(self, espacement):
		from getCombi import getCombi
		for i in xrange(self.maille+2):
			for j in xrange(self.maille+2):
				# ============================================================
				# 1 - Disposition de base: Armatures + renforts
				# Côté terre    
				dispoTerre0 = dispoArma(self.metaTerre)	
				dispoTerre0.espacement = espacement  
				At = self.AminT + i*(self.AmaxT - self.AminT)/self.maille
				dispoTerre0.getArma(At, 0.1, 0.1, 'section', 0)
				# Côté fouille    
				dispoFouille0 = dispoArma(self.metaFouille)		
				dispoFouille0.espacement = espacement
				Af = self.AminF + j*(self.AmaxF - self.AminF)/self.maille
				dispoFouille0.getArma(Af, 0.1, 0.1, 'nBars', dispoTerre0.nBars)
				display(dispoTerre0)
				display(dispoFouille0)
				# print "end combi de base"
				dispoTerre0.coupeBarres(self.inf, 'end')
				dispoFouille0.coupeBarres(self.inf, 'end')
				self.dispoTerre.append(dispoTerre0)
				self.dispoFouille.append(dispoFouille0)
				self.getRenfortLength()
				self.poids.append(dispoTerre0.poids + dispoFouille0.poids)

				self.At.append(At)
				self.Af.append(Af)
				self.combiTerre.append([0])
				self.combiFouille.append([0])
				self.espacementList.append(espacement)

				# ============================================================
				# 2 - Remplacer les renforts par des barres avec diamètre unique
				# 2.1 - Liste des combinaisons possibles:
				combiTerre = getCombi(len(dispoTerre0.barList))
				# print combiTerre
				combiFouille = getCombi(len(dispoFouille0.barList))
				# print combiFouille
				# 2.2 - Liste des combinaisons possibles:
				# print(i,j)
				if not ((i==self.maille+1) & (j==self.maille+1)):
					for casT in combiTerre:
						for casF in combiFouille:
							self.getCombiArm(At, Af, casT, casF, espacement)
							# DTU
				
	def getCombiArm(self, At, Af, casT, casF, espacement):
		if not ((casT == (0,)) & (casF == (0,))):
			# Disposition de base:
			dispoTerre1 = dispoArma(self.metaTerre)
			dispoTerre1.espacement = espacement  
			dispoTerre1.getArma(At, 0.1, 0.1, 'section', 0)
			dispoFouille1 = dispoArma(self.metaFouille)	
			dispoFouille1.espacement = espacement  
			dispoFouille1.getArma(Af, 0.1, 0.1, 'nBars', dispoTerre1.nBars)
			terreDispo = []
			fouilleDispo = []
			for k in casT:
				if k!=0:
					terreDispo.append(k-1)
			for k in casF:
				if k!=0:
					fouilleDispo.append(k-1)
			# print terreDispo
			# print fouilleDispo
			if len(terreDispo) > 0:
				dispoTerre1.replaceRenfort(terreDispo, 0.1, 0.1)
			if len(fouilleDispo) > 0:
				dispoFouille1.replaceRenfort(fouilleDispo, 0.1, 0.1)
			display(dispoTerre1)
			display(dispoFouille1)
			# print "end combi"
			dispoTerre1.coupeBarres(self.inf, 'end')
			dispoFouille1.coupeBarres(self.inf, 'end')
			# rangeRecouvrement(dispoTerre1, dispoFouille1)
			self.dispoTerre.append(dispoTerre1)
			self.dispoFouille.append(dispoFouille1)
			self.getRenfortLength()
			self.poids.append(dispoTerre1.poids + dispoFouille1.poids)

			self.At.append(At)
			self.Af.append(Af)
			self.combiTerre.append(casT)
			self.combiFouille.append(casF)
			self.espacementList.append(espacement)

	def plotDispo(self, i, txt, show=False):

		import matplotlib.pyplot as plt
		# ============================================================
		f = plt.figure(1, figsize=(5, 9))

		# ============================================================
		# Plot A fouille
		self.dispoTerre[i].plotAlines(plt, self.dispoTerre[i].Alines, {'color': 'r', 'linewidth': 2.0})  
		self.dispoTerre[i].plotBars(plt, {'color': 'b', 'linewidth': 2.0}, 2.5, 0.5)       
		self.dispoTerre[i].plotAlines(plt, self.dispoTerre[i].arret, {'color': 'm', 'linewidth': 2.0})

		self.dispoFouille[i].plotAlines(plt, self.dispoFouille[i].Alines, {'color': 'c', 'linewidth': 2.0})  
		self.dispoFouille[i].plotBars(plt, {'color': 'k', 'linewidth': 2.0}, 3.5, 0.5)       
		self.dispoFouille[i].plotAlines(plt, self.dispoFouille[i].arret, {'color': 'y', 'linewidth': 2.0})

		# ============================================================
		# Plot A fouille
		Amax = 0.0
		for line in self.dispoTerre[i].Alines:
			Amax = max(Amax, line.start.x, line.end.x)
		for line in self.dispoFouille[i].Alines:
			Amax = max(Amax, line.start.x, line.end.x)

		plt.xlabel('A (cm2)')
		plt.ylabel('Niveau (NGF)')
		plt.title('Armatures')
		plt.axis([0, 5*np.ceil(Amax/5)+10, 0.5*np.floor(self.dispoTerre[i].inf/0.5)-1.0, 0.5*np.ceil(self.dispoTerre[i].sup/0.5)+1.0])
		plt.grid(True)

		f.savefig(self.fileOutput + "_" + txt + ".pdf", orientation='portrait', papertype='a4', format='pdf', bbox_inches='tight')
		
		if show:
			plt.show()
		plt.clf()






