# -*- coding: utf-8 -*-

def python2win(fileName):
    import re
    return re.sub(r'\\',r"//",fileName)

def win2python(fileName):
    import re
    return re.sub(r"//",r'\\',fileName)

def path_leaf(path):
    import ntpath
    head, tail = ntpath.split(path)
    return tail or ntpath.basename(head)

def filenameExt(filename):
    import re
    # Get filename without extension
    txt = re.split(r"\.", filename)
    if len(txt) > 1:
        return ''.join(txt[0:(len(txt)-1)])
    else:
        return filename

# Get directory 
# os.path.dirname(self.filename) + "//" + self.name + "_M.pdf"    

# Exemple
# python Parser/filename.py C:\Users\mnnguyen\Desktop\Projets\MORLAND\RIDO\Execution\09-2018
# C://Users//mnnguyen//Desktop//Projets//MORLAND//RIDO//Execution//09-2018
# import sys
# if len(sys.argv) > 1:
#     fileName = sys.argv[1]
#     print(python2win(fileName))