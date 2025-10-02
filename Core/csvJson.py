# -*- coding: utf-8 -*-

def csvJson(fileName):
    import pandas as pd
    param = []
    df = pd.read_csv(fileName, encoding = "ISO-8859-1")
    for index, row in df.iterrows():
        # print(keyId)
        row0 = dict()
        for col in df.columns:
            row0[col] = row[col]
        param.append(row0)
    
    return param