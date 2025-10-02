# -*- coding: utf-8 -*-

def getVal(objList, varList):

    if varList == None:
        return True
    if not isinstance(objList, list):
        objList = [objList]
    
    for obj in objList:
        # * =======================================
        # TODO: if obj is type of dict, get every key
        if type(obj) is dict:
            for key in varList.keys():
                obj[key] = varList[key]
        # * =======================================
        # TODO: if obj is a class, get every key
        else:
            from Core.unite import getUnite, hasUnite
            from Core.limite import valLimite
            for var in varList:
                # var: name of the attribute
                # if var in dir(obj):
                # varVal: value of the attribute
                varVal = varList[var]
                # if varVal is a dicionnary
                if isinstance(varVal, dict):
                    # * =======================================
                    # ! Attention
                    # ? https://docs.python.org/3/faq/programming.html#how-do-i-write-a-function-with-output-parameters-call-by-reference
                    # the parameter passed in is actually a reference to an object (but the reference is passed by value)
                    # some data types are mutable, but others aren't
                    # getattr(obj, var) = varVal doesn't work
                    if hasattr(obj, var):
                        if getattr(obj, var) == None:
                            setattr(obj, var, varVal)
                        else:
                            getVal(getattr(obj, var), varVal)
                # if varVal is an array
                elif isinstance(varVal, list):
                    setattr(obj, var, varVal)
                    # for varV in varVal:
                    #     getattr(obj, var).append(varV)
                else:
                    # If the object has limite attribute
                    # if hasattr(obj, "limite"):
                    #     # Check if the value is a number
                    #     if hasUnite(getUnite(var, obj.limite)):
                    #         if (type(varVal) is not int) & (type(varVal) is not float):
                    #             print ("Error : La valeur du " + var + " avec unité " + getUnite(var, obj.limite) + " must be a number.")
                    #             raise SystemExit(0)
                    #         valLimite(var, varVal, obj.limite)
                    setattr(obj, var, varVal)
                # else:
                #     print ("Warning : l'attribute " + var + " n'existe pas pour objet : " +  obj.__class__.__name__).decode('utf-8')
