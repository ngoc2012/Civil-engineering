# -*- coding: utf-8 -*-

def uniformTxtLen(txt, length):
    while len(txt) < length:
        txt = '%s ' % txt
    return txt