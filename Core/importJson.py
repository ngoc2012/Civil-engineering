# -*- coding: utf-8 -*-

def importJson(filename):
    import json
    with open(filename, encoding='utf-8') as data_file:
        return json.load(data_file)
    return False