# -*- coding: utf-8 -*-

from panneau import panneau

import math

class forage(panneau):
	position = 0
	def update(self, pan, pel):
		endx = pan.x + pan.length/2*math.cos(math.radians(pan.rotZ))
		endy = pan.y + pan.length/2*math.sin(math.radians(pan.rotZ))
		startx = pan.x + pan.length/2*math.cos(math.radians(pan.rotZ+180))
		starty = pan.y + pan.length/2*math.sin(math.radians(pan.rotZ+180))
		self.x = pan.start.x + (pan.end.x-pan.start.x)*min(max(self.position, pel.LP/pan.getLength()), 1-pel.LP/pan.getLength())
			