# -*- coding: utf-8 -*-

def evalObj(obj, paroi0, ignoreList = ""):
    if type(obj) is list:
        for o in obj:
            evalObj(o, paroi0, ignoreList)
    elif type(obj) is dict:
        for key in list(obj):
            if key not in ignoreList.split('.'):
                value = obj[key]
                if isinstance(value, dict):
                    evalObj(value, paroi0)
                elif type(value) is str:
                    if ('.' in value) | ('+' in value) | ('-' in value) | ('*' in value) | ('/' in value):
                        obj[key] = eval(value)
    else:
        return True