# -*- coding: utf-8 -*-

def replaceValue(filename, element, val):
    
    # filename = "C:/Users/mnnguyen/Desktop/Etudes/GENTILLY/RIDO/S1_PM_62_TD_Lateral_.K4P"
    # element = ['Project', 'DonneesProjet1', 'ProprietesEcran', 'Sections', 'SectionEcran', 'ProduitInertieSection', 'Value']
    # val = 397212
    
    eleOpen = []
    eleClose = []
    for ele in element:
        eleOpen.append('<' + ele)
        eleClose.append('</' + ele + '>')

    level = 0

    txt = ""
    txtStart = ""
    txtEnd = ""
    txtRepl = ""
    lineRepl = ""

    with open(filename) as f:
    # with fileinput.FileInput(filename, inplace=True, backup='.bak') as file:
        for line in f:
            
            for i, ele in enumerate(eleOpen):
                if ele in line:
                    # print(i, level, line)
                    if i == level:
                        level += 1
            
            if level == len(element):
                txtStart = txt
                txt = ""

                lineRepl = line
                # print(line, end='')
                # text = re.sub(eleOpen[len(element)-1] + '>' + r"(\d+)\.?(\d+)?" + eleClose[len(element)-1], )
                # line.replace(line, eleOpen[len(element)-1] + '>' + str(val) + eleClose[len(element)-1])
                # print(line, end='')
                # <Value>397213</Value>
            else:
                txt += line
                        
            for i, ele in enumerate(eleClose):
                if ele in line:
                    # print(i, level, line)
                    if i == (level-1):
                        level -= 1

    txtEnd = txt

    import re

    with open(filename, "w") as f:
        txt = re.sub(r"\>(\d+)\.?(\d+)?\<", lineRepl, '>' + str(val) + '<') 
        f.write(txtStart + txt + txtEnd)
        
                
    # Project
    #     ProjectFilePath
    #     ProgramVersion
    #     LastCalculation
    #     ProjectOptions
    #         MethodeCalculKranz
    #         MethodeTalusRisberme
    #         MethodeAncrage
    #         ModeDeDefinitionGradient
    #         TypeProjet
    #         TitreProjet
    #         NumeroAffaire
    #         UnitSystem
    #         PoidsVolumiqueEau
    #     SelectedPhaseIndex
    #     DonneesProjet1
    #         ProprietesEcran
    #             CotePiedEcran
    #             CoteTeteEcran
    #             EnceinteCylindrique
    #             Sections
    #                 SectionEcran
    #                     CoteSection
    #                     ProduitInertieSection
    #                     RigiditeCylindriqueSection
    #                     RayonSection
    #                     PoidsSurfaciqueSection
    #                     AssistantParoi
    #                         AssistantParoiContinue
    #                             ValeurModuleYoungPredefini
    #             AppliquerModificationFacteurBetaD
    #             BetaD
    #         CouchesSol
    #             Soil
    #                 Identifiant
    #                 Numero
    #                 Nom
    #                 RgbCouleur
    #                 NiveauToitCouche
    #                 PoidsVolumiqueHumide
    #                 PoidsVolumiqueDejauge
    #                 AngleFrottement
    #                 Cohesion
    #                 IncrementCohesion
    #                 ObliquiteContraintePoussee
    #                 ObliquiteContrainteButee
    #                 CoefficientPousseeTerreRepos
    #                 CoefficientPousseeActiveHorizontale
    #                 CoefficientPousseePassiveHorizontale
    #                 CoefficientDecompression
    #                 CoefficientRecompression
    #                 CoefficientPousseeAppliqueCohesion
    #                 CoefficientButeeAppliqueCohesion
    #         Phasage
    #             Phases
    #                 Phase
    #                     Identifiant
    #                     NaturePhase
    #                     EcranConsole
    #                     EstDynamique
    #                     Enveloppe
    #     DateDernierCalcul
    #     DrawingSettings
        
    #     
    # print(json.dumps(fileKrea, indent=4))
	
def get_start_end_files(filename):
	lineNumber = 0
	fn = filename + '.K4P'
	print("Reading file: " + fn)
	txt = ""
	CouchesSol = False
	with open(fn) as f:
		for line in f:
			# print(line)
			lineNumber += 1

			if "</CouchesSol>" in line:
				CouchesSol = False
			
			if "</Phases>" in line:
				f1 = open(filename + '\\txtStartPhase.xml', "w")
				f1.write(txt)
				f1.close()
				txt = ""

			if CouchesSol == False:
				txt += line

			if "<CouchesSol>" in line:
				CouchesSol = True
				f1 = open(filename + '\\txtStart.xml', "w")
				f1.write(txt)
				f1.close()
				txt = ""
			
	# print(txt)
	f1 = open(filename + '\\txtEnd.xml', "w")
	f1.write(txt)
	f1.close()
	print("Done")

def termesKrea(soilParam, CurrentLine, couche):
	import re
	for col in range(len(soilParam['couchesParam'][0])):
		if soilParam['couchesParam'][0][col] in ['numero', 'couleur']:
			CurrentLine = re.sub("\[\[" + soilParam['couchesParam'][0][col] + "\]\]", str(int(soilParam['couchesValue'][couche][col])), CurrentLine)
		else:
			CurrentLine = re.sub("\[\[" + soilParam['couchesParam'][0][col] + "\]\]", str(soilParam['couchesValue'][couche][col]), CurrentLine)

	for row in range(len(soilParam['projetParam'])):
		CurrentLine = re.sub("\[\[" + soilParam['projetParam'][row][0] + "\]\]", str(soilParam['projetValue'][row][0]), CurrentLine)

	return CurrentLine


import uno

localContext = uno.getComponentContext()
resolver = localContext.ServiceManager.createInstanceWithContext(
				"com.sun.star.bridge.UnoUrlResolver", localContext )
ctx = resolver.resolve( "uno:socket,host=localhost,port=2002;urp;StarOffice.ComponentContext" )

smgr = ctx.ServiceManager  
oDesktop = smgr.createInstanceWithContext( 'com.sun.star.frame.Desktop',ctx)

from com.sun.star.beans import PropertyValue
PropVal = PropertyValue()
PropVal.Name = 'Hidden'
PropVal.Value = True

oDoc = oDesktop.loadComponentFromURL("file:///C:/Users/mnnguyen/Desktop/Etudes/GENTILLY/sols4.ods", '_blank', 0, (PropVal,))

DataSheets = oDoc.getSheets()
MySheet = DataSheets.getByName("S5_2")

folder = MySheet.getCellRangeByName("B20").String
fileOrg = MySheet.getCellRangeByName("B21").String
fileDes = MySheet.getCellRangeByName("B22").String

nCouches = int(MySheet.getCellRangeByName("B3").Value) 
soilParam = dict()
soilParam['projetParam'] = MySheet.getCellRangeByName(MySheet.getCellRangeByName("B13").String).DataArray
soilParam['projetValue'] = MySheet.getCellRangeByName(MySheet.getCellRangeByName("C13").String).DataArray
soilParam['couchesParam'] = MySheet.getCellRangeByName(MySheet.getCellRangeByName("B14").String).DataArray
soilParam['couchesValue'] = MySheet.getCellRangeByName(MySheet.getCellRangeByName("C14").String).DataArray



oDoc.close(True)

print("Creating file :{}".format("txtSoil.xml"))
txt = ""
for i in range(nCouches):
    with open("C:\\Users\\mnnguyen\\Documents\\Luclak\\Excel\\Soil.xml") as f:
        for line in f:
            txt += termesKrea(soilParam, line, i)

with open(folder + "\\txtSoil.xml", "w") as f:
	f.write(txt) 

print("Creating file :{}".format("txtModifSoil.xml"))
txt = ""
for i in range(nCouches):
    with open("C:\\Users\\mnnguyen\\Documents\\Luclak\\Excel\\ActionRedefinitionCouchesSols.xml") as f:
        for line in f:
            txt += termesKrea(soilParam, line, i)

with open(folder + "\\txtModifSoil.xml", "w") as f:
	f.write(txt) 

print("Creating file :{}".format("txtModifRaid.xml"))
txt = ""
with open("C:\\Users\\mnnguyen\\Documents\\Luclak\\Excel\\ActionModificationRaideurEcran.xml") as f:
    for line in f:
        txt += termesKrea(soilParam, line, i)

with open(folder + "\\txtModifRaid.xml", "w") as f:
	f.write(txt) 

print("Creating file start end")
get_start_end_files(folder + '\\' + fileOrg)

print("Merging files...")
with open(folder + '\\' + fileDes + ".K4P", "w") as f:
	with open(folder + '\\' + fileOrg + "\\txtStart.xml") as f1:
		for line in f1:
			f.write(line) 
	with open(folder + "\\txtSoil.xml") as f1:
		for line in f1:
			f.write(line) 
	with open(folder + '\\' + fileOrg + "\\txtStartPhase.xml") as f1:
		for line in f1:
			f.write(line) 
	
	with open("C:\\Users\\mnnguyen\\Documents\\Luclak\\Excel\\PhaseStart.xml") as f1:
		for line in f1:
			f.write(line) 
	
	with open(folder + "\\txtModifRaid.xml") as f1:
		for line in f1:
			f.write(line) 
	with open(folder + "\\txtModifSoil.xml") as f1:
		for line in f1:
			f.write(line) 
	f.write("          </Actions>") 
	f.write("        </Phase>") 
	
	with open(folder + '\\' + fileOrg + "\\txtEnd.xml") as f1:
		for line in f1:
			f.write(line) 