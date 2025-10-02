# -*- coding: utf-8 -*-

# =============================================================================================
# CLASS DEFINITION : panneau
# =============================================================================================
import math

from Core.getVal import getVal
from Paroi.Box.box import box
from Geotech.portance import portance

class panneau(box):
	def __init__(self, values = None):
		self.recepage = 0
		self.lettre = 0
		self.planning = ""
		self.WS = "start"		# start, end
		self.typePan = "cons"	# Défaut: consécutif
		self.enrobage = 0.0
		self.litAppuiButons = []	# Liste des lits des appuis dans le RIDO des butons
		self.lierneList = []

		# * Portance
		self.portance = []
		self.portable = True
		self.Leff = 0.0		# Longueur effective
		self.Oeff = 0.0		# Offset centre effective
		self.nButons = []	# Nombre de butons

		self.portance = []
		self.fondation = None
		
		box.__init__(self, values)

	def getEffective(self, portanceEffective):
		for effList in portanceEffective:
			if self.id in effList['idList']:
				self.fondation.effective = effList['effective']