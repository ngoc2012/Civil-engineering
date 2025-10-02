# -*- coding: utf-8 -*-

def dict2json(d):
    txt = "{"
    for i, key in enumerate(list(d)):
        value = d[key]
        if isinstance(value, dict):
            valueTxt = dict2json(d[key])
        elif type(value) is str:
            valueTxt = '"' + value + '"'
        elif value == True:
            valueTxt = 'true'
        elif value == False:
            valueTxt = 'false'
        elif value == None:
            valueTxt = 'null'
        else:
            valueTxt = str(value)
        txt += '\"' + key + '\": ' + valueTxt
        if i < (len(list(d)) - 1):
            txt += ', '
    txt += "}"
    return txt