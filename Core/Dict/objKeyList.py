# -*- coding: utf-8 -*-

def objKeyList(obj, KeyList):
    import re
    
    oKeyList = KeyList.split('/')
    # print(oKeyList)
    output = obj
    for key in oKeyList:
        # print(key)
        if re.match(r'\d+', key):
            output = output[int(key)]
        else:
            output = output[key]
    return output