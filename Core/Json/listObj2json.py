# -*- coding: utf-8 -*-

from Core.Json.obj2json import obj2json

def listObj2json(objList, objName = "", classListing = []):
	# listingTxt = ""
	
	# if objName == "":
	# 	objName = objList[0].__class__.__name__

	# print(objName)

	# listingTxt += '\"' + objName + '\": [\n'
	listingTxt = "[\n"
	for i, obj in enumerate(objList):
		listingTxt += obj2json(obj, classListing)
		if i < (len(objList) - 1):
			listingTxt += ','
		listingTxt += '\n'
	listingTxt += ']'
	return listingTxt