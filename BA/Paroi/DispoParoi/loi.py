# -*- coding: utf-8 -*-

from Core.getVal import getVal

class loi(object):
	def __init__(self, values=None):
		self.lengthMaxBar = 12.0	# m
		self.espacementMax = 25.0	# cm
		self.espacementMin = 17.0	# cm
		self.recouvrement =	50.0	# phi, HA20 => 1.0m
		self.Amin = 10.98
		# Get values
		getVal(self, values)