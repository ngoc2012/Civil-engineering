# -*- coding: utf-8 -*-

def valWarning(varName, value, limite):
    try:
        if value > limite['MaxWarning'][varName]:
            print("Warning : La valeur du " + varName + " (" + str(value) + limite['Unite'][varName] + ") dépasse " + str(limite['MaxWarning'][varName]) +  " " + limite['Unite'][varName])
    except KeyError:
        pass
    try:
        if value < limite['MinWarning'][varName]:
            print("Warning : La valeur du " + varName + " (" + str(value) +  " " + limite['Unite'][varName] + ") est inférieure à " + str(limite['MinWarning'][varName]) +  " " + limite['Unite'][varName])
    except KeyError:
        pass

def valLimite(varName, value, limite):
    valWarning(varName, value, limite)
    # If the limite object has Max attribute
    if hasattr(limite, "Max"):
        if varName in limite['Max']:
            if value > limite['Max'][varName]:
                print ("Error : La valeur du " + varName + " (" + str(value) +  " " + limite['Unite'][varName] + ") dépasse la valeur limite: " + str(limite['Max'][varName]) +  " " + limite['Unite'][varName])
                raise SystemExit(0) # https://stackoverflow.com/questions/543309/programmatically-stop-execution-of-python-script
    if hasattr(limite, "Min"):
        if varName in limite['Min']:
            if value < limite['Min'][varName]:
                print("Error : La valeur du " + varName + " (" + str(value) +  " " + limite['Unite'][varName] + ") est inférieure à la valeur limite: " + str(limite['Min'][varName]) +  " " + limite['Unite'][varName])
                raise SystemExit(0)

# Vérifier toutes les valeurs d'un objet
def checkVal(obj, checkArray):
    # if checkArray == True => vérifier les array dans l'objet
    try:
        for varName in dir(obj):
            if varName[0:2] != '__':    # Not a built-in attribute
                attrVal = getattr(obj, varName)

                if hasattr(attrVal, 'limite'):
                    checkVal(attrVal, checkArray)
                
                valLimite(varName, attrVal, obj.limite)

                if isinstance(attrVal, list) & checkArray:    # check is a array
                    if len(attrVal) == 0:
                        print("Warning : pas de doonées pour " + varName)
                        pass
    except KeyError:
        pass