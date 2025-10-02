# -*- coding: utf-8 -*-

# Problem:
# [i].attr1['key1'].attr2[2]
# attr1['key1'].attr2[2][i].attr3

#def splitAttr(attr):
#    attrList = []
#
#    inKEY = False
#    for i, l in enumerate(attr):
#        if l == "[":
#            inKEY = True
#            if attr[i+1] == "'":
#                attrList.append({'type': 'key', 'value': ""})
#            else:
#                attrList.append({'type': 'index', 'value': ""})
#        elif l == "]":
#            inKEY = False
#        elif (l == ".") & (not inKEY):
#            attrList.append({'type': 'attr', 'value': ""})
#        else:
#            if i == 0:
#                attrList.append({'type': 'attr', 'value': l})
#            else:
#                if l not in ["'", "]"]:
#                    attrList[-1]['value'] += l
#    
#    print(attrList)
#    return attrList

def splitAttr(attr):
    attrList = []

    inKEY = False
    for i, l in enumerate(attr):
        if l == "[":
            inKEY = True
            if attr[i+1] == "'":
                attrList.append({'type': 'key', 'value': ""})
            else:
                attrList.append({'type': 'index', 'value': ""})
        elif l == "]":
            inKEY = False
        elif (l == ".") & (not inKEY):
            attrList.append({'type': 'attr', 'value': ""})
        else:
            if i == 0:
                attrList.append({'type': 'attr', 'value': l})
            else:
                if l not in ["'", "]"]:
                    attrList[-1]['value'] += l
                if (i>0) & (i<(len(attr)-1)):
                    if (l == "'") & (attr[i-1] != "[") & (attr[i+1] != "]"):
                        attrList[-1]['value'] += l
    
    #print(attrList)
    return attrList

def getAttrKeyLevel0(obj, attrList):
    if len(attrList) == 0:
        return obj
    typ = attrList[0]['type']
    val = attrList[0]['value']

    import re
    fl = re.compile(r"k\d+")
    
    if typ == 'index':
        if val == 'i':
            return [getAttrKeyLevel0(o, attrList[1:]) for o in obj]
        
        
        elif fl.fullmatch(val):
            keys = list(obj.keys())
            return getAttrKeyLevel0(obj[keys[int(val[1:])]], attrList[1:])
        elif val == 'k':
            # print(obj.keys())
            return [getAttrKeyLevel0(obj[k], attrList[1:]) for k in obj.keys()]
        # elif val == 'k0':
        #     # print(obj.keys())
        #     keys = list(obj.keys())
        #     return getAttrKeyLevel0(obj[keys[0]], attrList[1:])
        else:
            #print(obj)
            #print(int(val))
            #if i == 0:
            #    attrList.append({'type': 'attr', 'value': l})
            return getAttrKeyLevel0(obj[int(val)], attrList[1:])
    
    if typ == 'key':
        if val not in obj.keys():
            return None
        return getAttrKeyLevel0(obj[val], attrList[1:])

    if typ == 'attr':
        return getAttrKeyLevel0(getattr(obj, val), attrList[1:])

def getAttrKeyLevel(obj, attr):
    def checkUnique(attr0):
        b = []
        for a in ["['", "']", "[", "]"]:
            b.append(attr0.count(a))
        if (b[0] != b[1]) | (b[2] != b[3]):
            print ("Attribute text not correct %s (Core.attr)" % attr)
            raise SystemExit(0)
    
    # Check if attribute is correct
    # print(attr)
    checkUnique(attr)
    # Split attr
    # print(splitAttr(attr))
    return getAttrKeyLevel0(obj, splitAttr(attr))


def convertAttr(attr):
	#"['COUPE1_F']['recap']['GENERAL']"
	if "']['" in attr:
		attr = attr.replace("']['", ".")
		attr = attr.replace("['", "")
		attr = attr.replace("']", "")
	return attr.split(".")

def getAttrWithKey(obj, attr):
    # attr = 'attr[ind]'
    import re
    if ('[\'' in attr) & ('\']' in attr):
        
        # text = re.split(r'\[\'|\'\]', attr)
        text = convertAttr(attr)
        # print(text)
        # Cas: attr == ['key']
        if text[0] == '':
            a = obj
        # Cas: attr == attr1['key']
        else:
            # a = getattr(obj, text[0])
            a = obj[text[0]]

        # if len(text) > 3:
        #     print attr, len(text), text[0], text[1], text[3]

        if len(text) == 3:
            return a[text[1]]
        else:
            return a[text[1]][text[3]]

    elif ('[' in attr) & (']' in attr):
        text = re.split(r'\[|\]', attr)
        a = getattr(obj, text[0])
        return a[int(text[1])]
    else:
        if hasattr(obj, attr):
            return getattr(obj, attr)
        else:
            print(obj.__class__.__name__ + " object has no attribute " + attr)
            return None

def getParentAttrTxt(attr):
    # attrLevel3.attrLevel2.attrLevel1 => attrLevel3.attrLevel2
    attrSplit = attr.split('.')
    if len(attrSplit) > 1:
        newAttr = ''
        for i in range(0,len(attrSplit)-1):
            newAttr += attrSplit[i] + '.'
        return newAttr[0:len(newAttr)-1]
    else:
        return attr

def getChildAttrTxt(attr):
    # attrLevel3.attrLevel2.attrLevel1 => attrLevel2.attrLevel1
    attrSplit = attr.split('.')
    if len(attrSplit) > 1:
        newAttr = ''
        for i in range(1,len(attrSplit)):
            newAttr += attrSplit[i] + '.'
        return newAttr[0:len(newAttr)-1]
    else:
        return attr

def getLastChildAttrTxt(attr):
    # attrLevel3.attrLevel2.attrLevel1 => attrLevel1
    attrSplit = attr.split('.')
    if len(attrSplit) > 1:
        return attrSplit[len(attrSplit)-1]
    else:
        return attr

def getAttrLevel(attr, level):
    # getAttrLevel(attrLevel3.attrLevel2.attrLevel1, 2) => attrLevel3.attrLevel2
    attrSplit = attr.split('.')
    if len(attrSplit) > 1:
        newAttr = ''
        for i in range(0,len(attrSplit)):
            newAttr += attrSplit[i] + '.'
            if i == (len(attrSplit)-level):
                return newAttr[0:(len(newAttr)-1)]
        return newAttr[0:(len(newAttr)-1)]
    else:
        return attr

def getEleListAttrLevel(attr, level, position):
    # getEleListAttrLevel(attrLevel2.attrLevel1, 2, 5) => attrLevel2[5].attrLevel1
    attrSplit = attr.split('.')
    newAttr = ''
    for i in range(0,len(attrSplit)):
        newAttr += attrSplit[i]
        if i == (len(attrSplit)-level):
            newAttr += "[" + str(position) + "]"
        newAttr += '.'
    return newAttr[0:len(newAttr)-1]

def getChildAttr(obj, attr):
    # Get attribute of a child, example: getChildAttr(obj,'attrChild[0].attr')
    
    # attrLevel3.attrLevel2.attrLevel1 => attrLevel2.attrLevel1
    childAttr = getChildAttrTxt(attr)
    # * ===========================================
    # Cas: attr = attr1 (level 1)
    # Cas: attr = ['key']
    if attr == childAttr:
        # print(attr)
        return getAttrWithKey(obj, attr)
    # * ===========================================
    # Cas: attr = ...attr2.attr1 (level > 1)
    else:
        attrSplit = attr.split('.')
        return getChildAttr(getAttrWithKey(obj, attrSplit[0]), childAttr)

# def getLastChildAttr(obj, attr):
#     # Get attribute of a child, example: getChildAttr(obj,'attrChild[0].attr')
    
#     childAttr = getLastChildAttrTxt(attr)

#     # * ===========================================
#     # Cas: attr = attr1 (level 1)
#     # Cas: attr = ['key']
#     if attr == childAttr:
#         return getAttrWithKey(obj, attr)
#     # * ===========================================
#     # Cas: attr = ...attr2.attr1 (level > 1)
#     else:
#         attrSplit = attr.split('.')
#         return getLastChildAttr(getAttrWithKey(obj, attrSplit[0]), childAttr)
