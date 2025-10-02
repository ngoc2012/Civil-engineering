# -*- coding: utf-8 -*-

def getStyle(param):
	i = 0
	txt = ""
	for s in param.keys():
		str0 = ""
		if s != "style":
			str0 = s + "="

		if i==0:
			txt += str0 + param[s]
		else:
			txt += "," + str0 + param[s]
		i += 1
	return txt
