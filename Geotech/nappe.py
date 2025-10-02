# -*- coding: utf-8 -*-

def getNappe(param, niveau):
    if niveau <= param.EB:
        return "EB"
    if niveau <= param.EH:
        return "EH"
    if niveau <= param.EE:
        return "EH"