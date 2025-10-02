# -*- coding: utf-8 -*-

import math

# * ===================================================================
# TODO: Make a list (dict type) of current children and "start and end" elements personalized
# * ===================================================================
def getChildCourantRepartitionList(box, edgeList):	
    repartition = edgeList["repartition"]
    childrenList = []

    # * Longueur totale L0
    L0 = ((box.startChild.x-box.endChild.x)**2+(box.startChild.y-box.endChild.y)**2)**(0.5) - box.startChild.length/2 - box.endChild.length/2
        
    # * Longueur (sans start et end) prise en compte pour répartition des "children current"
    L = L0
    
    n = math.floor(L/repartition)

    # print("n: ", n, ", L:", L)
    # { "idList":	"1", "startChild": { "length": 0.0, "offsetValue": 4.7}, "endChild": {"length": 0.0, "offsetValue": 0.0}},
    
    # if edgeList["startChild"]["length"] > 0.0:
    #     childrenList.append({'L': edgeList["startChild"]["length"], 'off': edgeList["startChild"]["offsetValue"] + edgeList["startChild"]["length"]/2.0})

    for i in range(n):
        childrenList.append({'L': repartition, 'off': repartition*(i+0.5)})
    
    Lp = L - n*repartition
    if (Lp > 0.01):
        
        childrenList.append({'L': Lp, 'off': repartition*n + Lp/2})

    # if edgeList["endChild"]["length"] > 0.0:
    #     childrenList.append({'L': edgeList["endChild"]["length"], 'off': L0 + edgeList["endChild"]["offsetValue"] - edgeList["endChild"]["length"]/2.0})

    return childrenList
