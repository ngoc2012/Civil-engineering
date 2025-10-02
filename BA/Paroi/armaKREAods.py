
filename = "file:///C:/Users/mnnguyen/Documents/Luclak/Excel/paroi_116.ods"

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

oDoc = oDesktop.loadComponentFromURL(filename, '_blank', 0, (PropVal,))

Coupes = oDoc.Sheets.getByName("Coupes")
Paroi = oDoc.Sheets.getByName("Paroi")
Solli = oDoc.Sheets.getByName("Solli")
Arma = oDoc.Sheets.getByName("Arma")

status1 = Paroi.getCellRangeByName("BU1")
# 'DONNEES
b = 1
h = Paroi.getCellRangeByName(Paroi.getCellRangeByName("C8").String).Value
d = Paroi.getCellRangeByName(Paroi.getCellRangeByName("C9").String).Value
palier = Paroi.getCellRangeByName("C29").Value

fcd = Paroi.getCellRangeByName(Paroi.getCellRangeByName("C16").String).Value
fcda = Paroi.getCellRangeByName(Paroi.getCellRangeByName("C17").String).Value
fyd = Paroi.getCellRangeByName(Paroi.getCellRangeByName("C18").String).Value
fyda = Paroi.getCellRangeByName(Paroi.getCellRangeByName("C19").String).Value
nombredesniveaux = Paroi.getCellRangeByName(Paroi.getCellRangeByName("C14").String).Value

ii = 11
jj = 11
import sys
sys.path.insert(1, "C:\\Users\\mnnguyen\\OneDrive\\Luclak")

# from test import folder
from BA.Section.Rectangle.rectangle import rectangle
from BA.Section.Rectangle.formulaire import muys, zbl, muybu, zelu
from BA.materiaux import BA

materiaux = BA({
	"norme": "EC",
	"arma" : {
		"classe": "B",
		"palier" : "horizontal",    
		"Ea" :  200.0,              
		"fyd":   {
            "ACC": fyda,
            "FOND": fyd,
			"CARA": 300.0          
		}
	},
	"beton" : {
		"diagramme": "parabole-rectangle",
		"Eb" :  {
			"CARA" : 20.0,
			"FOND" : 20.0,
			"ACC" : 30.0
			},
		"fck" : 1.5*fcd,
        "fcd":   {
            "FOND": fcd
		},
		"enrobage": 7.5
	},
	"recouvrement": [[12.0,	14.0,	16.0,	20.0,	25.0,	32.0,	40.0], 
					[34.0,	34.0,	34.0,	34.0,	34.0,	39.0,	46.0]]
})

sect1 = rectangle({
       'boucle': 200,
       'materiaux' : materiaux,
       'errExit': False,
	"largeur" : 100.0,
	"hauteur" : h*100.0,
	"maille": [6, 60]
})
from Charges.charge import charge
from BA.Section.verif import verif


for i in range(1,int(nombredesniveaux) + 100):
    if i > nombredesniveaux:
        # eb ELU Mmin (fouille)
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("E67").String + str(ii - 1 + i)).String = ""
        Arma.getCellRangeByName("L" + str(ii - 1 + i)).String = ""
        # eb ELU Mmax (terre)
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("E68").String + str(ii - 1 + i)).String = ""
        Arma.getCellRangeByName("Y" + str(ii - 1 + i)).String = ""
        # eb ELA Mmin
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("E69").String + str(ii - 1 + i)).String = ""
        Arma.getCellRangeByName("M" + str(ii - 1 + i)).String = ""
        # eb ELA Mmax
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("E70").String + str(ii - 1 + i)).String = ""
        Arma.getCellRangeByName("Z" + str(ii - 1 + i)).String = ""
        # z ELU (calcul effort tranchant)
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("C100").String + str(ii - 1 + i)).String = ""
        Arma.getCellRangeByName("AK" + str(ii - 1 + i)).String = ""
        # Acc ELU: Section comprimée du béton (calcul effort tranchant)
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("C101").String + str(ii - 1 + i)).String = ""
        Arma.getCellRangeByName("AL" + str(ii - 1 + i)).String = ""
        # z ELA (calcul effort tranchant)
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("C104").String + str(ii - 1 + i)).String = ""
        Arma.getCellRangeByName("AY" + str(ii - 1 + i)).String = ""
        # Acc ELA: Section comprimée du béton (calcul effort tranchant)
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("C105").String + str(ii - 1 + i)).String = ""
        Arma.getCellRangeByName("AZ" + str(ii - 1 + i)).String = ""
        # s béton ELS (Mmin, côté fouille)
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("E78").String + str(ii - 1 + i)).String = ""
        Arma.getCellRangeByName("N" + str(ii - 1 + i)).String = ""
        # s acier ELS (Mmin, côté fouille)
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("F78").String + str(ii - 1 + i)).String = ""
        Arma.getCellRangeByName("O" + str(ii - 1 + i)).String = ""
        # s béton ELS (Mmax, côté terre)
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("E79").String + str(ii - 1 + i)).String = ""
        Arma.getCellRangeByName("AA" + str(ii - 1 + i)).String = ""
        # s acier ELS (Mmax, côté terre)
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("F79").String + str(ii - 1 + i)).String = ""
        Arma.getCellRangeByName("AB" + str(ii - 1 + i)).String = ""
    else:
        # Aciers disposé:
        # (Mmin, côté fouille)
        # Af = Paroi.getCellRangeByName(Paroi.getCellRangeByName("D64").String + str(ii - 1 + i)).Value # cm²
        # print("K" + str(ii - 1 + i))
        Af = Arma.getCellRangeByName("K" + str(ii - 1 + i)).Value
        # (Mmax, côté terre)
        # At = Paroi.getCellRangeByName(Paroi.getCellRangeByName("D65").String + str(jj - 1 + i)).Value # cm²
        At = Arma.getCellRangeByName("X" + str(ii - 1 + i)).Value
    
    # '=========================================================================================================
    # ' ELU - cote FOUILLE
    # '=========================================================================================================
    # ' Dimensionnement à l'ELU
    z_fouille = 0.9 * h
    Acc_fouille = b * h
    ea_min_fouille = 0
    
    dispoArma = {
        'Xa': [0.0,         0.0],           # m
        'Ya': [d-h/2,       h/2-d],         # m
        'Sa': [Af/10000.0,  At/10000.0],    # m2
    }

    print(str(i) + " - " + str(round(Paroi.getCellRangeByName("EP" + str(ii - 1 + i)).Value, 2)) + " Dimensionnement à l'ELU")
    
    # Mmin ELU (décalé)
    # Mx = Paroi.getCellRangeByName(Paroi.getCellRangeByName("D67").String + str(ii - 1 + i)).Value / 100 # MNm
    Mx = Solli.getCellRangeByName("AM" + str(ii - 1 + i)).Value / 100 # MNm
    # Nmin ELU
    # fn = Paroi.getCellRangeByName(Paroi.getCellRangeByName("D74").String + str(ii - 1 + i)).Value / 100 # MN
    fn = Solli.getCellRangeByName("G" + str(ii - 1 + i)).Value / 100 # MN
    if (abs(Mx) > 0.01) & (Af > 0):
        # Armatures ELU (fouille)
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("G67").String + str(ii - 1 + i)).Value = (abs(Mx)/zelu((abs(Mx)-fn*d)*100, b, d, fcd) - fn)/fyd*10000 + 0.001
        Arma.getCellRangeByName("F" + str(ii - 1 + i)).Value = (abs(Mx)/zelu((abs(Mx)-fn*d)*100, b, d, fcd) - fn)/fyd*10000 + 0.001
    else:
        Arma.getCellRangeByName("F" + str(ii - 1 + i)).Value = 0.001
    
    # '=========================================================================================================
    # ' Vérification à l'ELU (eb_ELU)
    
    if (abs(Mx) > 0.01) & (Af > 0):
        
        out = verif(sect1, charge({
            "etat": "FOND",
            "approche": "COMP",
            "Mx" : Mx*1000,     # kN
        }), False, dispoArma)
        # eb ELU Mmin (fouille)
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("E67").String + str(ii - 1 + i)).String = ""
        Arma.getCellRangeByName("L" + str(ii - 1 + i)).Value = out.ebMax
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("E67").String + str(ii - 1 + i)).Value = out.ebMax
    else:
        Arma.getCellRangeByName("L" + str(ii - 1 + i)).Value = 0.001
    
    # '=========================================================================================================
    # ' ELU - cote TERRE
    # '=========================================================================================================
    # ' Dimensionnement à l'ELU
    # Mmax ELU (décalé)
    # Mx = Paroi.getCellRangeByName(Paroi.getCellRangeByName("D68").String + str(ii - 1 + i)).Value / 100 # MNm
    Mx = Solli.getCellRangeByName("AN" + str(ii - 1 + i)).Value / 100 # MNm
    # Nmin ELU
    # fn = Paroi.getCellRangeByName(Paroi.getCellRangeByName("D74").String + str(ii - 1 + i)).Value / 100 # MN
    fn = Solli.getCellRangeByName("G" + str(ii - 1 + i)).Value / 100 # MN
    # fn = Paroi.getCellRangeByName(Paroi.getCellRangeByName("D74").String + str(ii - 1 + i)).Value / 100 # MN
    
    z_terre = 0.9 * h
    Acc_terre = b * h
    ea_min_terre = 0
    
    if (abs(Mx) > 0.01) & (Af > 0):
        # Armatures ELU (fouille)
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("G67").String + str(ii - 1 + i)).Value = (abs(Mx)/zelu((abs(Mx)-fn*d)*100, b, d, fcd) - fn)/fyd*10000 + 0.001
        Arma.getCellRangeByName("S" + str(ii - 1 + i)).Value = (abs(Mx)/zelu((abs(Mx)-fn*d)*100, b, d, fcd) - fn)/fyd*10000 + 0.001
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("G68").String + str(ii - 1 + i)).Value = (abs(Mx)/zelu((abs(Mx)-fn*d)*100, b, d, fcd) - fn)/fyd*10000 + 0.001
    else:
        Arma.getCellRangeByName("S" + str(ii - 1 + i)).Value = 0.001
    
    
    # '=========================================================================================================
    # ' Vérification à l'ELU (eb_ELU)
    if (abs(Mx) > 0.01) & (At > 0):
        out = verif(sect1, charge({
            "etat": "FOND",
            "approche": "COMP",
            "Mx" : Mx*1000,     # kN
        }), False, dispoArma)
        # eb ELU Mmin (fouille)
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("E67").String + str(ii - 1 + i)).String = ""
        Arma.getCellRangeByName("L" + str(ii - 1 + i)).Value = out.ebMax
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("E68").String + str(ii - 1 + i)).Value = out.ebMax
    else:
        Arma.getCellRangeByName("L" + str(ii - 1 + i)).Value = 0.001
    
    # # z ELU (calcul effort tranchant)
    # # Paroi.getCellRangeByName(Paroi.getCellRangeByName("C100").String + str(ii - 1 + i)).String = ""
    # Arma.getCellRangeByName("AK" + str(ii - 1 + i)).String = ""
    # # Acc ELU: Section comprimée du béton (calcul effort tranchant)
    # # Paroi.getCellRangeByName(Paroi.getCellRangeByName("C101").String + str(ii - 1 + i)).String = ""
    # Arma.getCellRangeByName("AL" + str(ii - 1 + i)).String = ""
    

    # 'z minimal
    if z_terre < z_fouille:
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("C100").String + str(ii - 1 + i)).Value = z_terre
        Arma.getCellRangeByName("AK" + str(ii - 1 + i)).String = z_terre
    else:
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("C100").String + str(ii - 1 + i)).Value = z_fouille
        Arma.getCellRangeByName("AK" + str(ii - 1 + i)).String = z_fouille

    # 'Acc minimal
    if Acc_terre < Acc_fouille:
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("C101").String + str(ii - 1 + i)).Value = Acc_terre
        Arma.getCellRangeByName("AL" + str(ii - 1 + i)).String = Acc_terre
    else:
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("C101").String + str(ii - 1 + i)).Value = Acc_fouille
        Arma.getCellRangeByName("AL" + str(ii - 1 + i)).String = Acc_fouille
    
    
    # '=========================================================================================================
    # ' ELA - cote FOUILLE
    # '=========================================================================================================
    # ' Dimensionnement à l'ELA

    # print(str(i) + " - " + str(round(Paroi.getCellRangeByName("EP" + str(ii - 1 + i)).Value, 2)) + " Dimensionnement à l'ELA")
    # Mmin ELA (décalé)
    # Mx = Paroi.getCellRangeByName(Paroi.getCellRangeByName("D69").String + str(ii - 1 + i)).Value / 100 # MNm
    Mx = Solli.getCellRangeByName("AK" + str(ii - 1 + i)).Value / 100 # MNm
    # Nmin ELA
    # fn = Paroi.getCellRangeByName(Paroi.getCellRangeByName("D76").String + str(ii - 1 + i)).Value / 100 # MN
    fn = Solli.getCellRangeByName("E" + str(ii - 1 + i)).Value / 100 # MN

    z_fouille = 0.8 * h
    Acc_fouille = b * h
    ea_min_fouille = 0
    
    if (abs(Mx) > 0.01) & (Af > 0):
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("G69").String + str(ii - 1 + i)).Value = (abs(Mx)/zelu((abs(Mx)-fn*d)*100, b, d, fcd) - fn)/fyd*10000 + 0.001
        Arma.getCellRangeByName("G" + str(ii - 1 + i)).Value = (abs(Mx)/zelu((abs(Mx)-fn*d)*100, b, d, fcd) - fn)/fyd*10000 + 0.001
    else:
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("G69").String + str(ii - 1 + i)).Value = 0.001
        Arma.getCellRangeByName("G" + str(ii - 1 + i)).Value = 0.001
    
    # '=========================================================================================================
    # ' Vérification à l'ELA (eb_ELA)
    
    
    if (abs(Mx) > 0.01) & (Af > 0):
        out = verif(sect1, charge({
            "etat": "ACC",
            "approche": "COMP",
            "Mx" : Mx*1000,     # kN
        }), False, dispoArma)
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("E69").String + str(ii - 1 + i)).Value = out.ebMax
        Arma.getCellRangeByName("M" + str(ii - 1 + i)).Value = out.ebMax
    else:
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("E69").String + str(ii - 1 + i)).Value = 0.001
        Arma.getCellRangeByName("M" + str(ii - 1 + i)).Value = 0.001
    
    
    # '=========================================================================================================
    # ' ELA - cote TERRE
    # '=========================================================================================================
    # ' Dimensionnement à l'ELA
    # Mmin ELA (décalé)
    # Mx = Paroi.getCellRangeByName(Paroi.getCellRangeByName("D69").String + str(ii - 1 + i)).Value / 100 # MNm
    Mx = Solli.getCellRangeByName("AL" + str(ii - 1 + i)).Value / 100 # MNm
    # Nmin ELA
    # fn = Paroi.getCellRangeByName(Paroi.getCellRangeByName("D76").String + str(ii - 1 + i)).Value / 100 # MN
    fn = Solli.getCellRangeByName("E" + str(ii - 1 + i)).Value / 100 # MN

    # Mx = Paroi.getCellRangeByName(Paroi.getCellRangeByName("D70").String + str(ii - 1 + i)).Value / 100 # MNm
    # fn = Paroi.getCellRangeByName(Paroi.getCellRangeByName("D76").String + str(ii - 1 + i)).Value / 100 # MN
    
    z_terre = 0.8 * h
    Acc_terre = b * h
    ea_min_terre = 0
    
    if (abs(Mx) > 0.01) & (Af > 0):
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("G70").String + str(ii - 1 + i)).Value = (abs(Mx)/zelu((abs(Mx)-fn*d)*100, b, d, fcd) - fn)/fyd*10000 + 0.001
        Arma.getCellRangeByName("T" + str(ii - 1 + i)).Value = (abs(Mx)/zelu((abs(Mx)-fn*d)*100, b, d, fcd) - fn)/fyd*10000 + 0.001
    else:
        Arma.getCellRangeByName("T" + str(ii - 1 + i)).Value = 0.001
    
    # '=========================================================================================================
    # ' Vérification à l'ELA (eb_ELA)
    if (abs(Mx) > 0.01) & (At > 0):
        out = verif(sect1, charge({
            "etat": "FOND",
            "approche": "COMP",
            "Mx" : Mx*1000,     # kN
        }), False, dispoArma)
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("E70").String + str(ii - 1 + i)).Value = out.ebMax
        Arma.getCellRangeByName("Z" + str(ii - 1 + i)).Value = out.ebMax
    else:
        Arma.getCellRangeByName("Z" + str(ii - 1 + i)).Value = 0.001
    
    # 'z minimal
    if z_terre < z_fouille:
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("C104").String + str(ii - 1 + i)).Value = z_terre
        Arma.getCellRangeByName("AY" + str(ii - 1 + i)).Value = z_terre
    else:
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("C104").String + str(ii - 1 + i)).Value = z_fouille
        Arma.getCellRangeByName("AY" + str(ii - 1 + i)).Value = z_fouille
    
    # # z ELA (calcul effort tranchant)
    # # Paroi.getCellRangeByName(Paroi.getCellRangeByName("C104").String + str(ii - 1 + i)).String = ""
    # Arma.getCellRangeByName("AY" + str(ii - 1 + i)).String = ""
    # # Acc ELA: Section comprimée du béton (calcul effort tranchant)
    # # Paroi.getCellRangeByName(Paroi.getCellRangeByName("C105").String + str(ii - 1 + i)).String = ""
    # Arma.getCellRangeByName("AZ" + str(ii - 1 + i)).String = ""
    
    # 'Acc minimal
    if Acc_terre < Acc_fouille:
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("C105").String + str(ii - 1 + i)).Value = Acc_terre
        Arma.getCellRangeByName("AZ" + str(ii - 1 + i)).Value = Acc_terre
    else:
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("C105").String + str(ii - 1 + i)).Value = Acc_fouille
        Arma.getCellRangeByName("AZ" + str(ii - 1 + i)).Value = Acc_fouille

    # '=========================================================================================================
    # ' ELS - cote FOUILLE
    # '=========================================================================================================
    # print(str(i) + " - " + str(round(Paroi.getCellRangeByName("EP" + str(ii - 1 + i)).Value, 2)) + " Dimensionnement à l'ELS")
    
    Mx = Solli.getCellRangeByName("AI" + str(ii - 1 + i)).Value / 100 # MNm
    fn = Solli.getCellRangeByName("C" + str(ii - 1 + i)).Value / 100 # MNm
    ss = Arma.getCellRangeByName("H" + str(ii - 1 + i)).Value # MPa

    # Mx = Paroi.getCellRangeByName(Paroi.getCellRangeByName("D78").String + str(ii - 1 + i)).Value / 100 # MNm
    # fn = Paroi.getCellRangeByName(Paroi.getCellRangeByName("D75").String + str(ii - 1 + i)).Value / 100 # MN
    # ss = Paroi.getCellRangeByName(Paroi.getCellRangeByName("C78").String + str(ii - 1 + i)).Value
	
    # '=========================================================================================================
    # ' Dimensionnement à l'ELS
    if (abs(Mx) > 0.01) & (Af > 0):
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("H78").String + str(ii - 1 + i)).Value = (abs(Mx) / zbl(d, muys(abs(Mx)*100, b, d, ss)) - fn)/ss*10000 + 0.001
        Arma.getCellRangeByName("I" + str(ii - 1 + i)).Value = (abs(Mx) / zbl(d, muys(abs(Mx)*100, b, d, ss)) - fn)/ss*10000 + 0.001
    else:
        Arma.getCellRangeByName("I" + str(ii - 1 + i)).Value = 0.001
    
    
    # '=========================================================================================================
    # ' Vérification à l'ELS
    # ' sb_ELS et sa_ELS cote FOUILLE
    
    if (abs(Mx) > 0.01) & (Af > 0):
        out = verif(sect1, charge({
            "etat": "CARA",
            "approche": "COMP",
            "Mx" : Mx*1000,     # kN
        }), False, dispoArma)
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("E78").String + str(ii - 1 + i)).Value = out.fbMax
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("F78").String + str(ii - 1 + i)).Value = -out.faMin
        Arma.getCellRangeByName("N" + str(ii - 1 + i)).Value = out.fbMax
        Arma.getCellRangeByName("O" + str(ii - 1 + i)).Value = -out.faMin
        
        # 'sb_ELS
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("E78").String + str(ii - 1 + i)).Value = SECTION_RECTANGLE_ELS(b, h, d, fcda, fyda, Af, At, Mx, fn, palier, True)
        # 'sa_ELS
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("F78").String + str(ii - 1 + i)).Value = -SECTION_RECTANGLE_ELS(b, h, d, fcda, fyda, Af, At, Mx, fn, palier, False)
    else:
        # # 'sb_ELS
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("E78").String + str(ii - 1 + i)).Value = 0.001
        # # 'sa_ELS
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("F78").String + str(ii - 1 + i)).Value = 0.001
        Arma.getCellRangeByName("N" + str(ii - 1 + i)).Value = 0.001
        Arma.getCellRangeByName("O" + str(ii - 1 + i)).Value = 0.001
    
    
    # '=========================================================================================================
    # ' ELS - cote TERRE
    # '=========================================================================================================
    # ' sb_ELS et sa_ELS cote TERRE

    Mx = Solli.getCellRangeByName("AJ" + str(ii - 1 + i)).Value / 100 # MNm
    fn = Solli.getCellRangeByName("C" + str(ii - 1 + i)).Value / 100 # MNm
    ss = Arma.getCellRangeByName("U" + str(ii - 1 + i)).Value # MPa

    # Mx = Paroi.getCellRangeByName(Paroi.getCellRangeByName("D79").String + str(ii - 1 + i)).Value / 100 # MNm
    # fn = Paroi.getCellRangeByName(Paroi.getCellRangeByName("D75").String + str(ii - 1 + i)).Value / 100 # MN
    # ss = Paroi.getCellRangeByName(Paroi.getCellRangeByName("C79").String + str(ii - 1 + i)).Value
    
    # '=========================================================================================================
    # ' Dimensionnement à l'ELS
    # Arma.getCellRangeByName("I" + str(ii - 1 + i)).Value = (abs(Mx) / zbl(d, muys(abs(Mx)*100, b, d, ss)) - fn)/ss*10000 + 0.001
    # else:
    #     Arma.getCellRangeByName("I" + str(ii - 1 + i)).Value = 0.001

    if (abs(Mx) > 0.01) & (Af > 0):
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("H79").String + str(ii - 1 + i)).Value = (abs(Mx) / zbl(d, muys(abs(Mx)*100, b, d, ss)) - fn)/ss*10000 + 0.001
        Arma.getCellRangeByName("V" + str(ii - 1 + i)).Value = (abs(Mx) / zbl(d, muys(abs(Mx)*100, b, d, ss)) - fn)/ss*10000 + 0.001
        # '(abs(Mx)/ZBL(d,MUYS(abs(Mx)*100,b,d,ss))-fn)*10000 + 0.001
    else:
        Arma.getCellRangeByName("V" + str(ii - 1 + i)).Value = 0.001
    
    
    # '=========================================================================================================
    # ' Vérification à l'ELS
    # ' sb_ELS et sa_ELS cote FOUILLE
    if (abs(Mx) > 0.01) & (At > 0):
        out = verif(sect1, charge({
            "etat": "CARA",
            "approche": "COMP",
            "Mx" : Mx*1000,     # kN
        }), False, dispoArma)
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("E79").String + str(ii - 1 + i)).Value = out.fbMax
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("F79").String + str(ii - 1 + i)).Value = -out.faMin
        Arma.getCellRangeByName("AA" + str(ii - 1 + i)).Value = out.fbMax
        Arma.getCellRangeByName("AB" + str(ii - 1 + i)).Value = -out.faMin
        # 'sb_ELS
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("E79").String + str(ii - 1 + i)).Value = SECTION_RECTANGLE_ELS(b, h, d, fcda, fyda, At, Af, Mx, fn, palier, True)
        # 'sa_ELS
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("F79").String + str(ii - 1 + i)).Value = -SECTION_RECTANGLE_ELS(b, h, d, fcda, fyda, At, Af, Mx, fn, palier, False)
    else:
        # # 'sb_ELS
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("E79").String + str(ii - 1 + i)).Value = 0.001
        # # 'sa_ELS
        # Paroi.getCellRangeByName(Paroi.getCellRangeByName("F79").String + str(ii - 1 + i)).Value = 0.001
        Arma.getCellRangeByName("AA" + str(ii - 1 + i)).Value = 0.001
        Arma.getCellRangeByName("AB" + str(ii - 1 + i)).Value = 0.001

Args = PropertyValue()
# Args.Name = 'FilterName'
# Args.Value = "StarCalc 5.0"

print("store to {}".format(filename))
oDoc.storeAsURL(filename, (Args,))

oDoc.close(True)