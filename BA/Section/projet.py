# -*- coding: utf-8 -*-

from BA.Materiaux.beton import beton

# ======================= DISPOSITION DES ARMATURES =====================
# Sections d'armatures
# from BA.bar import bar
#from BA.bar import encombrBar

from BA.Section.section import section
from BA.Section.Rectangle.rectangle import rectangle
from BA.Section.rectRepArma import rectRepArma

# * ========================== LISTE DES PROJETS ===========================
def projetSection(projetName, filename):
	import os, inspect
	currentdir = os.path.dirname(os.path.abspath(inspect.getfile(inspect.currentframe())))
	from Core.importJson import importJson
	projetList = importJson(currentdir + '\\projet.json')

	if projetName in projetList.keys():
		projetDir = projetList[projetName] + '\\'
	else:
		print ("Error : projet %s n'existe pas" % projetName )
		return False
	import sys
	sys.path.append(projetDir)

	# * ========================== DATA ===========================
	# TODO: Import data
	sectionnParam = importJson(projetDir + filename + '.json')
	
	from BA.materiaux import BA
	materiaux = BA(sectionnParam['materiaux']['BA'])

	sectionList = []
	for sect in sectionnParam['dispo']['composition']:
		for sect0 in sectionnParam['sectionList']:
			if sect0["name"] == sect["name"]:
				if sect0['type'] == "rectangle":
					print(sect0['name'])
					sect1 = rectangle(sect0['beton'])
					sect1.dispo.barList, sect1.dispo.barTList = rectRepArma(sect0['beton'], sect0['arma'], materiaux)

					for key in sect.keys():
						if key == "translate":
							sect1.translate(sect['translate']['x'], sect['translate']['y'])
						if key == "rotate":
							sect1.rotate(sect['rotate'])
					
					sectionList.append(sect1)
	

	sectionFinal = rectangle({
		'boucle': 200,
		'materiaux' : materiaux,
		'errExit': False,
	})
	sectionFinal.rassemblerSections(sectionList)

	for action in sectionnParam['dispo']['action']:
		for key in action.keys():
			if key == "translate":
				sectionFinal.translate(action['translate']['x'], action['translate']['y'])
			if key == "rotate":
				sectionFinal.rotate(action['rotate'])
	
	from BA.Section.Rectangle.dxfSection import dxfSection
	if sectionnParam['output']['DXF']:
		dxfSection(sectionFinal, projetDir + "plans\\" + filename + ".dxf", textOn = True, displayOn = False)
	
	from Charges.charge import charge
	from BA.Section.verif import verif
	from Core.Display.displayCLI import displayCLI

	for char in sectionnParam['charge']:
		out = verif(sectionFinal, charge(char))
		displayCLI(sectionFinal, sectionnParam['displaySection'])
		displayCLI(out, sectionnParam['displayOutput'])

