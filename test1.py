# -*- coding: utf-8 -*-

# # Files list
# from os import listdir
# folder = "C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/Gentilly/Ind0/notes/NoteCoupe1"
# for f in listdir(folder):
#     if f.split('.')[-1] == "tex":
#         print(f)

#         # ========================== PDF ==============================
#         import subprocess
#         import os
#         pdfFile = folder + '//' + f.split('.')[0] + '.pdf'
#         # print(pdfFile)
#         # from Core.filename import python2win, win2python
#         # # r'C:\Users\mnnguyen\Desktop'
#         # cmd = ['pdflatex', '-interaction', 'batchmode', '-output-directory', dirName, texFile]
#         # print(mode)
#         # cmd = ['pdflatex'] + ["-interaction", "batchmode"] + ['-output-directory', folder, f]
#         cmd = ['pdflatex'] + ['-output-directory', folder, f]
#         # cmd = ['pdflatex', pdfFile]
#         # print(cmd)
#         proc = subprocess.Popen(cmd)
#         proc.communicate()
#         retcode = proc.returncode
#         if not retcode == 0:
#             if os.path.isfile(pdfFile):
#                 os.unlink(pdfFile)
            
#             raise ValueError('Error {} executing command: {}'.format(retcode, ' '.join(cmd)))
#         else:
#             print(pdfFile + " is created.")

# folder = "C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/Puteaux/"
# indice = "Ind5"
# from readCsv import readCsvList
# noteList = readCsvList(folder + indice + "/coupes.csv", startLine=2, keyLine=1, delimiter=",")
# from PyPDF2 import PdfFileMerger

# pdfs = []
# for note in noteList:
#     if note['coupes'] not in []:
#         if note['calcul'] == 1:
#             pdfs.append(folder + "RIDO/" + note['coupes'] + "_Paroi_2_RECAP.pdf")
#             pdfs.append(folder + "RIDO/" + note['coupes'] + "_Paroi_5_AFOUILLE.pdf")
#             pdfs.append(folder + "RIDO/" + note['coupes'] + "_Paroi_6_ATERRE.pdf")

# merger = PdfFileMerger(strict=False)
# for pdf in pdfs:
#     merger.append(pdf)

# merger.write(folder + "RIDO/arma.pdf")
# merger.close()

# from readCsv import readCsvList
# noteList = readCsvList("C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/Gentilly/Ind0/notes/NoteCoupe1/series.csv", startLine=2, keyLine=1, delimiter=",")

# # ======================= CARTOUCHE ==============================
# from PyPDF2 import PdfFileWriter, PdfFileReader
# import io
# from reportlab.pdfgen import canvas
# from reportlab.lib.pagesizes import letter

# from reportlab.pdfbase import pdfmetrics
# from reportlab.pdfbase.ttfonts import TTFont

# pdfmetrics.registerFont(TTFont('Arial', 'C:/Windows/Fonts/Arial.ttf'))
# pdfmetrics.registerFont(TTFont('RomanC', 'C:/Windows/Fonts/romanc__.ttf'))

# for note in noteList:
#     packet = io.BytesIO()
#     # create a new PDF with Reportlab
#     from reportlab.lib.units import inch, cm
#     can = canvas.Canvas(packet, pagesize=letter)

#     can.setFont("Arial", 22)
#     can.drawString(100, 16*cm, note['cartouche'])

#     can.setFont("RomanC", 11)
#     can.drawString(14.9*cm, 6.3*cm, note['numeroNote'])

#     can.save()

#     # move to the beginning of the StringIO buffer
#     packet.seek(0)
#     new_pdf = PdfFileReader(packet)
#     # read your existing PDF
#     existing_pdf = PdfFileReader(open("C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/Gentilly/Ind0/cartouche.pdf", "rb"))
#     output = PdfFileWriter()
#     # add the "watermark" (which is the new pdf) on the existing page
#     page = existing_pdf.getPage(0)
#     page2 = new_pdf.getPage(0)
#     page.mergePage(page2)
#     output.addPage(page)
#     # finally, write "output" to a real file
#     outputStream = open("C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/Gentilly/Plans/cartouche_" + note['nom'] + ".pdf", "wb")
#     output.write(outputStream)
#     outputStream.close()


# from PyPDF2 import PdfFileMerger

# for note in noteList:
#     if note['nom'] not in []:
#         pdfs = ["C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/Gentilly/Plans/cartouche_" + note['nom'] + ".pdf", "C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/Gentilly/Ind0/notes/NoteCoupe1/" + note['nom'] + ".pdf"]

#         merger = PdfFileMerger(strict=False)
#         for pdf in pdfs:
#             merger.append(pdf)

#         merger.write("C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/Gentilly/Notes/" + note['numeroNote'] + "_" + note['nom'] + ".pdf")
#         merger.close()

# from Geotech.pousseButee import Coulomb4

# # param = {'id': 1, 'nom': ' Remblais', 'sup': 54.0, 'PVh': 1.9, 'PVd': 1.0, 'Ka': 0.282, 'K0': 0.5, 'Kp': 4.95, 'C': 0.0, 'phi': 30.0, 'Da': 0.667, 'Dp': -0.667}
# # param = {'id': 2, 'nom': ' Calcaire grossier', 'sup': 50.0, 'PVh': 2.0, 'PVd': 1.0, 'Ka': 0.227, 'K0': 0.426, 'Kp': 7.157, 'C': 0.0, 'phi': 35.0, 'Da': 0.667, 'Dp': -0.667}
# # param = {'id': 3, 'nom': ' Argile Plastique', 'sup': 38.0, 'PVh': 1.9, 'PVd': 1.0, 'Ka': 0.53, 'K0': 0.741, 'Kp': 2.034, 'C': 1.0, 'phi': 15.0, 'Da': 0.667, 'Dp': -0.667}
# # param = {'id': 4, 'nom': ' Marnes Meudon', 'sup': 30.0, 'PVh': 2.0, 'PVd': 1.0, 'Ka': 0.282, 'K0': 0.5, 'Kp': 4.95, 'C': 1.5, 'phi': 30.0, 'Da': 0.667, 'Dp': -0.667}
# # param = {'id': 5, 'nom': ' Craie', 'sup': 21.5, 'PVh': 2.0, 'PVd': 1.0, 'Ka': 0.282, 'K0': 0.5, 'Kp': 4.95, 'C': 2.0, 'phi': 30.0, 'Da': 0.667, 'Dp': -0.667}


# param = {'id': 3, 'nom': ' Argile Plastique', 'sup': 38.0, 'PVh': 1.9, 'PVd': 1.0, 'Ka': 0.53, 'K0': 0.741, 'Kp': 2.034, 'C': 0.2, 'phi': 15.0, 'Da': 0.667, 'Dp': -0.667}

# param['gammaSol'] = param['PVh']
# param['deltaA'] = param['Da']*param['phi']
# param['deltaP'] = param['Dp']*param['phi']
# param['beta'] = 90.0
# param['i'] = 5.71
# param['H'] = 12.9
# param['maille'] = 2000

# from Geotech.pousseButee import Jaky1, Jaky2, Jaky3, Rankine1, Rankine2, Rankine3, Coulomb1, Coulomb2, Coulomb3, Coulomb4
# print({
#     # "Jaky1": Jaky1(param),
#     # "Jaky2": Jaky2(param),
#     # "Jaky3": Jaky3(param),
#     # "Rankine1": Rankine1(param),
#     # "Rankine2": Rankine2(param),
#     # "Rankine3": Rankine3(param),
#     # "Coulomb1": Coulomb1(param),
#     # "Coulomb2": Coulomb2(param),
#     "Coulomb3": Coulomb3(param),
# })

# print(Coulomb4(param))

# import math

# beta = math.radians(111.854)
# theta = math.radians(55.644)
# i = math.radians(22.087)
# H = 10.0
# h = H*(1.0/math.tan(theta) + math.tan(beta - math.pi/2.0))*math.tan(theta)*math.tan(i)/(math.tan(theta) - math.tan(i))
# print(h)
# AF = (h+H)/math.sin(theta)
# print(AF)
# L = (h+H)/math.tan(theta)
# print(L)
# S = (H+h/2.0)*(L + H*math.tan(beta - math.pi/2.0)) - L*(H+h)/2.0 - H*H*math.tan(beta - math.pi/2.0)/2.0
# print(S)
# phi = math.radians(30.0)
# delta = math.radians(20.0)
# def degree(r):
#     return 180.0*r/math.pi
# print(degree(theta-phi))
# print(degree(math.pi - beta - delta))
# print(degree(beta - math.pi/2.0 + delta))
# W = 29.899
# C = 10.76
# Fa = (W - C*(math.sin(theta) + math.cos(theta)/math.tan(theta - phi)))
# Fa /= math.cos(beta - math.pi/2.0 + delta)/math.tan(theta - phi) + math.sin(beta - math.pi/2.0 + delta)
# Ra = ( C*math.cos(theta) + Fa*math.cos(beta - math.pi/2.0 + delta) )/math.sin(theta - phi)
# print(Fa)
# print(Ra)
# C = 24.628
# Fp = (W - C*(math.sin(theta) + math.cos(theta)/math.tan(theta + phi)))
# Fp /= math.cos(beta - math.pi/2.0 + delta)/math.tan(theta + phi) + math.sin(beta - math.pi/2.0 + delta)
# print(Fp)
# Rp = ( C*math.cos(theta) + Fp*math.cos(beta - math.pi/2.0 + delta) )/math.sin(theta + phi)
# print(Rp)

# 6.091086922000037
# 19.49142158265411
# 10.99965622105499
# 87.2661503980623
# 25.644000000000005
# 48.145999999999994
# 41.85400000000001
# 3.7711224865715502
# 20.521220061265936
# 11.752850000316148
# 22.718102695237846

# from Core.attr import getAttrKeyLevel
# getAttrKeyLevel("smt", "attr1['key1'].attr2[2][i].attr3")
# getAttrKeyLevel("smt", "[i].attr1['key1'].attr2[2]")
# print("smt")

# try:
#     from PIL import Image
# except ImportError:
#     import Image
# import pytesseract

# def ocr_core(filename):
#     """
#     This function will handle the core OCR processing of images.
#     """
#     text = pytesseract.image_to_string(Image.open(filename))  # We'll use Pillow's Image class to open the image and pytesseract to detect the string in the image
#     return text

# print("OCR")
# print(ocr_core('Parser/OCR/01.png'))

# https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html#simplest-invocation-to-ocr-an-image
# https://stackoverflow.com/questions/57480469/how-to-extract-decimal-in-image-with-pytesseract
# https://stackoverflow.com/questions/44619077/pytesseract-ocr-multiple-config-options



# from readCsv import readCsvJson, readCsvList
# profils = readCsvList("C:/Users/mnnguyen/Documents/Gcpm/codes/Profiles.csv", startLine=3)

# txt = ','.join(list(profils.keys())) + '\n'
# for p in profils:
#     txt += ','.join([str(value) for k, value in p.items()]) + '\n'
# with open("C:/Users/mnnguyen/Documents/Gcpm/codes/Profiles1.csv", "w") as f:
# 	f.write(txt)

# print("File ", "C:/Users/mnnguyen/Documents/Gcpm/codes/Profiles1.csv", " created")

# folder = "C:/Users/mnnguyen/Documents/Luclak/"
# dataLength = 100

# import sqlite3
# cnx = sqlite3.connect(folder + 'clientpart.db')
# c = cnx.cursor()
# # c.execute('ATTACH DATABASE "' + folder + 'clientpart.db" AS clientpart')

# import pandas as pd
# df = pd.read_sql_query('SELECT * FROM CLIENTPART LIMIT 10', cnx)
# print(df)

# import win32com.client as wincl
# speak = wincl.Dispatch("SAPI.SpVoice")
# import time
# speak.Speak("Je sais que tu es là quelque part,menace rampante.")
# # time.sleep(1.0)
# speak.Speak("C'est le devoir de chaque New Yorkais de rapporter les actions")

# import pyttsx3 
# import time
# # initialise the pyttsx3 engine 
# engine = pyttsx3.init() 
# # convert text to speech 
# start = time.time()
# engine.say("Je sais que tu es là quelque part,menace rampante.") 
# engine.runAndWait() 
# engine.say("des ces scélérats masqués,alors écoutez !")
# engine.runAndWait() 
# end = time.time()


# print(end - start)

# import pyttsx3
# engine = pyttsx3.init() # object creation

# """ RATE"""
# rate = engine.getProperty('rate')   # getting details of current speaking rate
# print (rate)                        #printing current voice rate
# engine.setProperty('rate', 125)     # setting up new voice rate


# """VOLUME"""
# volume = engine.getProperty('volume')   #getting to know current volume level (min=0 and max=1)
# print (volume)                          #printing current volume level
# engine.setProperty('volume',1.0)    # setting up volume level  between 0 and 1

# """VOICE"""
# voices = engine.getProperty('voices')       #getting details of current voice
# engine.setProperty('voice', voices[0].id)  #changing index, changes voices. o for male
# # engine.setProperty('voice', voices[1].id)   #changing index, changes voices. 1 for female

# engine.say("des ces scélérats masqués,alors écoutez !")
# engine.runAndWait()
# engine.stop()


# def readCsv(filename, delimiter = ","):
#     output = []
#     with open(filename) as f:
#         for line in f:
#             output.append(line.split(delimiter))
#     return output

# output = readCsv("C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/Timbo/DDC.csv")
# print(output)


# # Coupe DXF
# from RIDOLSTdonnees import RIDOLSTdonnees
# param = RIDOLSTdonnees("C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/Mayanne/RIDO/COUPE1_TIRANT.LST")
# param['nom'] = "Coupe 1"
# param['folder'] = "C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/Mayanne/RIDO"

# from Parser.DXF.dxfCoupeType import dxfCoupeType
# dxfCoupeType(param, "RIDO")


# rapport CSV to RIDO
# filename = "C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/Lepere/Ind0/SP1.csv"
# from Parser.CSV.rapportCSV import readSolCSVRido
# readSolCSVRido(filename)

# Convert LST file to a RIO
# C:\Users\mnnguyen\Documents\Gcpm\users\ngoc2012\Kalifornia\RIDO
# filename = "C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/Kalifornia/RIDO/COUPE1_ARCADIS.RIO"
# from Parser.Coupe.Rido.lst import ridoLST2RIO
# print(ridoLST2RIO(filename))


# dPieu = 0.52
# nBars = nBarsMini(0.42, 10)
# diaBars = diaBarsPieuMini(dPieu, nBars)
# print(nBars, diaBars)
# import os
# import time


# https://docs.python.org/3.6/library/sqlite3.html
# filename = '/media/sf_Gcpm/users/english/Oxford_Advanced_Learners_Dictionary_.anki2'

# import sqlite3
# conn = sqlite3.connect(filename)

# c = conn.cursor()
# t = ('constitution',)
# c.execute('SELECT flds FROM notes WHERE sfld=?', t)
# x = c.fetchone()
# print(x[0]) # None
# # decode('latin')
# # array with all the results
# # print(c.fetchall()) # []

# conn.close()

"""
filename = '/media/sf_Gcpm/users/ngoc2012/Albert/Ind1/coupes.csv'
output = '/media/sf_Gcpm/users/ngoc2012/Albert/Ind1/coupes.coupe'

from Core.csvJson import csvJson

param = csvJson(filename)

import json

with open(output,'w') as f:
    f.write(json.dumps(param))
"""

'''
folder = '/media/sf_Gcpm/users/ngoc2012'
project = 'Coulommiers'
# for root,_,_ in os.walk(folder + '/' + project):
#     print(root.replace(folder,""))

from os import listdir, walk, stat

# root, dirs, files = walk(folder).next()
dirlist = [ item for item in os.listdir(folder) if os.path.isdir(os.path.join(folder, item)) ]
    
print([{
    'key': d,
    'modified': max(stat(r).st_mtime for r,_,_ in walk(folder + '/' + d)),
    'size': sum(stat(r).st_size for r,_,_ in walk(folder + '/' + d))
} for d in dirlist])

# stat('somefile.txt').st_size

fileFoldersList = []
for root, localFolders, localFiles in walk(folder + '/' + project):
    for f in localFolders:
        if len(listdir(root + '/' + f)) == 0:
            # print(root.replace(folder,"") + '/' + f)
            fileFoldersList.append({
                'key': root.replace(folder + "/","") + '/' + f,
                'modified': max(stat(r).st_mtime for r,_,_ in walk(root + '/' + f)),
                'size': sum(stat(r).st_size for r,_,_ in walk(root + '/' + f))
            })
    for f in localFiles:
        # print(root.replace(folder,"") + '/' + f)
        # fileFoldersList.append(root.replace(folder,"") + '/' + f)
        fileFoldersList.append({
            'key': root.replace(folder + "/","") + '/' + f,
            'modified': stat(root + '/' + f).st_mtime,
            'size': stat(root + '/' + f).st_size
        })

# print(fileFoldersList)
'''
'''
# Folders list
print([root.replace(folder,"") for root,_,_ in os.walk(folder + '/' + project)])

'''