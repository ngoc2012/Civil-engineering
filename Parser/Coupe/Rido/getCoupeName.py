# -*- coding: utf-8 -*-

from os.path import splitext

import re

# ===========================================================================
# Get the name of the coupe
def getCoupeName(filename):
    txt = re.split("COUPE", splitext(filename)[0].upper())
    txt1 = re.split("CARNEAU", splitext(filename)[0].upper())
    if len(txt)>1:
        name = "COUPE" + txt[1]
    elif len(txt1)>1:
        name = "CARNEAU" + txt1[1]
    else:
        name = splitext(filename)[0].upper()
    return name