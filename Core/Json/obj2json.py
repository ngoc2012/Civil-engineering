# -*- coding: utf-8 -*-

def val2json(value, classListing):
    from Core.Json.dict2json import dict2json
    valueTxt = ""
    if isinstance(value, dict):
        valueTxt = '\n{\n'
        for i, key in enumerate(list(value)):
            val = value[key]
            valueTxt += '\"' + key + '\": ' + val2json(val, classListing)
            if i < (len(list(value)) - 1):
                valueTxt += ', '
            valueTxt += '\n'
        valueTxt += '}'
    
    elif type(value) is list:
        valueTxt = '['
        for i, val in enumerate(value):
            valueTxt += val2json(val, classListing)
            if i < (len(value) - 1):
                valueTxt += ', '

        valueTxt += ']'
    elif type(value) is int:
        valueTxt = str(value)
    elif type(value) is float:
        valueTxt = str(round(value,3))
    elif type(value) is str:
        valueTxt = '"' + value + '"'
    elif value == True:
        valueTxt = 'true'
    elif value == False:
        valueTxt = 'false'
    elif value == None:
        valueTxt = 'null'
    elif value.__class__.__name__ in classListing:
        attrs = list(value.__dict__)
        valueTxt = "\n{\n"
        for i, a in enumerate(attrs):
            val = getattr(value, a)
            valueTxt += '\"' + a + '\": ' + val2json(val, classListing)
            if i < (len(attrs) - 1):
                valueTxt += ', '
            valueTxt += '\n'
        valueTxt += "}"
    else:
        # print(type(value), value)
        valueTxt = 'null'
    return valueTxt

def obj2json(obj, classListing = []):
    attrs = list(obj.__dict__)
    txt = "{"
    for i, a in enumerate(attrs):
        value = getattr(obj, a)
        valueTxt = val2json(value, classListing)
        txt += '\"' + a + '\": ' + valueTxt
        if i < (len(attrs) - 1):
            txt += ', '
        txt += '\n'
    txt += "}"
    return txt