# -*- coding: utf-8 -*-

def getDict(d, dOutput):
	for key in d.keys():
		if isinstance(d[key], dict):
			if key not in dOutput.keys:
				dOutput[key] = dict()
			getDict(d[key], dOutput[key])
		else:
			dOutput[key] = d[key]
