# -*- coding: utf-8 -*-

def groupeJson(termes):
    if 'groupe' not in termes.keys():
        return termes
    # Get termes group from csv table
    import pandas as pd
    for terme in termes['groupe']:
        df = pd.read_csv(terme['listing'], encoding = "ISO-8859-1")
        for index, row in df.iterrows():
            termes[row['key']] = dict()
            
            for key in terme:
                termes[row['key']][key] = terme[key]
                if type(terme[key]) is str:
                    for col in df.columns:
                        termes[row['key']][key] = termes[row['key']][key].replace(terme['delimiters'][0] + col + terme['delimiters'][1], row[col])
                
            for attr in termes[row['key']]['list']:
                for col in df.columns:
                    attr['attr'] = attr['attr'].replace(terme['delimiters'][0] + col + terme['delimiters'][1], row[col])
                
    
    return termes