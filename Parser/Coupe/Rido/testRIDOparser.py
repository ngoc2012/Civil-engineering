from Parser.ridoFolder import ridoFolder
from Parser.ridoODS import rido2ods

folder = "Test"
#folder = "C://Users//mnnguyen//Desktop//Roland Garros//Modélisation RIDO"

RidoFolder = ridoFolder()
RidoFolder.readFiles(folder)

for fileRido in RidoFolder.fileList:
    print fileRido.name
    print fileRido.coupe.epaisseur
    #fileRido.displayButees()
"""

"""
nPhase = 3
print RidoFolder.fileList[0].name
print "Phase " + str(nPhase)
RidoFolder.fileList[0].displayPhase(nPhase)
"""


#Rido2ods = rido2ods()
#Rido2ods.writeRido2ods(RidoFolder, "RG.ods", "Coupes")

"""
from Parser.rido import ridoLST2RIO

# ridoLST2RIO("C://Users//mnnguyen//Desktop//Projets//ISLE ADAM//RIDO//AVAL_SPIE.RIO")
ridoLST2RIO("C://Users//mnnguyen//Desktop//Projets//ISLE ADAM//RIDO//AMONT_SPIE.RIO")
"""
"""
from Parser.rido import listLSTFolder, getCoupeName

li = listLSTFolder("C://Users//mnnguyen//Desktop//Projets//ISLE ADAM//RIDO")

for filename in li:
    print(getCoupeName(filename))

from Parser.rido import donneesLST
donneesLST(r"C://Users//mnnguyen//Desktop//Projets//ISLE ADAM//RIDO//18.3705_ISLE_ADAM_COUPE 1_CHENAL.LST")

from Parser.rido import resultsTable
resultsTable(r"C://Users//mnnguyen//Desktop//Projets//ISLE ADAM//RIDO//18.3705_ISLE_ADAM_COUPE 1_CHENAL.LST")


# from Parser.rido import donneesRIDO
# # d = donneesRIDO(r"C://Users//mnnguyen//Desktop//Projets//ISLE ADAM//RIDO//18.3705_ISLE_ADAM_COUPE 1_CHENAL.LST")

# d = donneesRIDO(r"C://Users//mnnguyen//Desktop//Projets//ISLE ADAM//RIDO//AVAL_VANTAIL_PROFOND.LST")

# print d.unite