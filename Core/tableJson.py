# -*- coding: utf-8 -*-

def tableJson(param, keyCol="Id"):
    if 'table' not in param.keys():
        return param
    # Get paramètre from csv table
    import pandas as pd
    if type(param['table']) is dict:
        for key in param['table'].keys():
            if key not in param.keys():
                param[key] = dict()
            
            for fileName in param['table'][key]:
                # print(fileName)
                df = pd.read_csv(fileName, encoding = "ISO-8859-1")
                for index, row in df.iterrows():
                    keyId0 = row[key]
                    i = 1
                    keyId = keyId0
                    while keyId in param[key]:
                        keyId = keyId0 + str(i)
                        i += 1
                    
                    param[key][keyId] = dict()
                    # print(keyId)
                    for col in df.columns:
                        if col != key:
                            param[key][keyId][col] = row[col]
                    # print(row['paroi'], row['FF'])
                

                # print(df.columns)
    elif type(param['table']) is list:
        # for fileName in param['table']:
        #     # print(fileName)
        #     df = pd.read_csv(fileName, encoding = "ISO-8859-1")
        #     for index, row in df.iterrows():
        #         keyName = ""
        #         # for col in df.columns:
        #         #     if col == keyCol:
        #         #         keyName = "col"
        #         param[col] = dict()

        #         for col in df.columns:
        #             if col != keyCol:
        #                 keyId0 = row[keyCol]
        #                 i = 1
        #                 keyId = keyId0
        #                 while keyId in param[key]:
        #                     keyId = keyId0 + str(i)
        #                     i += 1
                        
        #                 param[key][keyId] = dict()
    
    return param