# -*- coding: utf-8 -*-

def getLegend(varName, limite):
    try:
        return limite['Legend'][varName]
    except KeyError:
        return ""