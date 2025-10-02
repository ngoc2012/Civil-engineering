# -*- coding: utf-8 -*-

import math

def rotate(x, y, phi):
	phi = math.radians(phi)
	if type(x) in [list,tuple]:
		for i in range(0,len(x)):
			x0 = x[i]
			y0 = y[i]
			x[i] = x0*math.cos(phi) - y0*math.sin(phi)
			y[i] = x0*math.sin(phi) + y0*math.cos(phi)
	else:
		x0 = x
		y0 = y
		x = x0*math.cos(phi) - y0*math.sin(phi)
		y = x0*math.sin(phi) + y0*math.cos(phi)
	return x, y

def translate(x, y, x0, y0):
	if type(x) in [list,tuple]:
		for i in range(0,len(x)):
			x[i] = x[i] + x0
			y[i] = y[i] + y0
	else:
		x += x0
		y += y0
	return x, y
# def rotatePoint()