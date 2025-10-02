# -*- coding: utf-8 -*-

import re

# ===========================================================================
# Convert LST file to a RIO file by:
# 1. Removing compiled lines:
#   Ex:  11 ... 25.3 0.2
# 2. Removing "         : " at the beginning of command lines
def ridoLST2RIO(filename):
    endEntrees = False
    # print filename
    txt = ""
    with open(filename) as f:
        for line in f:
            if not endEntrees:
                if re.match(r"\s*: ", line):
                    #         : AIpm EIpmc
                    #         : but(1) AppS1 EspS1 InclS1 PrechS1 RaidS1B
                    p = re.compile(r"(\s*: )|(\n)") # Enlever newline à la fin
                    txt += p.sub("",line)
                    txt += '\n'
                    # print(txt)
                elif not re.match(r"\s*\d+ ...", line):
                    #  11 ... 25.3 0.2
                    #  71 ... xls
                    p = re.compile(r"\n")   # Enlever newline à la fin
                    txt += p.sub("",line)
                    txt += '\n'
                    # print(txt).decode('utf-8')
                    # print(txt)
            if re.match(r"\s*: stop", line):
                endEntrees = True
    # print(txt).decode('utf-8')
    return txt

# ===========================================================================
# List all the file with extension .lst in a folder
def listLSTFolder(folder):
    from os import listdir
    from os.path import isfile, join, splitext
    fileList = []
    for f in listdir(folder.decode('utf-8')):
        if isfile(join(folder.decode('utf-8'), f)):
            extension = splitext(f)[1]
            # List all .lst file in folder
            if extension.lower() == ".lst":
                fileList.append(f)
    return fileList

if __name__ == "__main__":
        
    import os
    import sys

    if len(sys.argv) < 2:
    	print("Paramètres insuffisantes")
    	raise SystemExit(0)

    filename = sys.argv[1]
    print(filename)

    txt = ridoLST2RIO(filename)
    print(txt)

    
    filename1 = filename.split('\\')

    folder = '/'.join(filename1[:-1]) + '/'

    filename2 = filename1[-1].split('.')
    
    print(folder + filename2[0] + '_.' + filename2[1])

    with open(folder + filename2[0] + '_.' + filename2[1], "w") as f:
    	f.write(txt)
    
    print("File ", folder + filename2[0] + '_.' + filename2[1], " created")

    # py -3 codes/Parser/Coupe/Rido/lst.py "C:\Users\mnnguyen\Documents\Gcpm\users\ngoc2012\Puteaux\RIDO\COUPE1_ROC.RIO"